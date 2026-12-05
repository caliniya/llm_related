"""本项目的稠密 Transformer：沿用教学版的 GQA、RoPE、RMSNorm 和 SwiGLU。"""

import torch
import torch.nn.functional as F
from torch import nn
from transformers import PretrainedConfig, PreTrainedModel
from transformers.modeling_outputs import CausalLMOutputWithPast


class ModelConfig(PretrainedConfig):
    model_type = "study110"

    def __init__(
        self, vocab_size=6400, n_layers=12, hidden_size=768, intermediate_size=2304,
        num_attention_heads=12, num_key_value_heads=6, max_seq_len=768, **kwargs,
    ):
        if min(vocab_size, n_layers, hidden_size, intermediate_size, num_attention_heads, num_key_value_heads) < 1:
            raise ValueError("词表、层数、宽度和头数必须大于 0。")
        if max_seq_len < 8:
            raise ValueError("max_seq_len 至少为 8（含起止标记）。")
        if hidden_size % (2 * num_attention_heads) or num_attention_heads % num_key_value_heads:
            raise ValueError("隐藏宽度必须是查询头数的倍数且每头为偶数维；查询头数必须是 KV 头数的倍数。")
        self.vocab_size = vocab_size
        self.n_layers = n_layers
        self.hidden_size = hidden_size
        self.intermediate_size = intermediate_size
        self.num_attention_heads = num_attention_heads
        self.num_key_value_heads = num_key_value_heads
        self.max_seq_len = max_seq_len
        super().__init__(**kwargs)


class RMSNorm(nn.Module):
    def __init__(self, width: int):
        super().__init__()
        self.weight = nn.Parameter(torch.ones(width))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        normalized = x.float()
        normalized = normalized * torch.rsqrt(normalized.square().mean(dim=-1, keepdim=True) + 1e-6)
        return self.weight * normalized.to(x.dtype)


class RotaryEmbedding(nn.Module):
    cos: torch.Tensor
    sin: torch.Tensor

    def __init__(self, head_dim: int, max_seq_len: int):
        super().__init__()
        freq = 10000 ** (-torch.arange(0, head_dim, 2, dtype=torch.float32) / head_dim)
        angles = torch.outer(torch.arange(max_seq_len, dtype=torch.float32), freq)
        angles = torch.cat((angles, angles), dim=-1)
        self.register_buffer("cos", angles.cos(), persistent=False)
        self.register_buffer("sin", angles.sin(), persistent=False)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        cos = self.cos[None, :x.size(1), None, :].to(x.dtype)
        sin = self.sin[None, :x.size(1), None, :].to(x.dtype)
        first, second = x.chunk(2, dim=-1)
        return x * cos + torch.cat((-second, first), dim=-1) * sin


class Attention(nn.Module):
    def __init__(self, config: ModelConfig):
        super().__init__()
        width = config.hidden_size
        self.heads = config.num_attention_heads
        self.kv_heads = config.num_key_value_heads
        self.head_dim = width // self.heads
        self.groups = self.heads // self.kv_heads
        self.q_proj = nn.Linear(width, width, bias=False)
        self.k_proj = nn.Linear(width, self.kv_heads * self.head_dim, bias=False)
        self.v_proj = nn.Linear(width, self.kv_heads * self.head_dim, bias=False)
        self.o_proj = nn.Linear(width, width, bias=False)
        self.rope = RotaryEmbedding(self.head_dim, config.max_seq_len)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        batch, length, width = x.shape
        q = self.rope(self.q_proj(x).view(batch, length, self.heads, self.head_dim))
        k = self.rope(self.k_proj(x).view(batch, length, self.kv_heads, self.head_dim))
        v = self.v_proj(x).view(batch, length, self.kv_heads, self.head_dim)
        # GQA：一组 K/V 服务多个查询头。
        k = k.repeat_interleave(self.groups, dim=2)
        v = v.repeat_interleave(self.groups, dim=2)
        output = F.scaled_dot_product_attention(
            q.transpose(1, 2), k.transpose(1, 2), v.transpose(1, 2), is_causal=True,
        )
        return self.o_proj(output.transpose(1, 2).reshape(batch, length, width))


class MLP(nn.Module):
    def __init__(self, config: ModelConfig):
        super().__init__()
        width, inner = config.hidden_size, config.intermediate_size
        self.gate_proj = nn.Linear(width, inner, bias=False)
        self.up_proj = nn.Linear(width, inner, bias=False)
        self.down_proj = nn.Linear(inner, width, bias=False)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.down_proj(F.silu(self.gate_proj(x)) * self.up_proj(x))


class DecoderLayer(nn.Module):
    def __init__(self, config: ModelConfig):
        super().__init__()
        self.attention_norm = RMSNorm(config.hidden_size)
        self.attention = Attention(config)
        self.mlp_norm = RMSNorm(config.hidden_size)
        self.mlp = MLP(config)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = x + self.attention(self.attention_norm(x))
        return x + self.mlp(self.mlp_norm(x))


class StudyLM(PreTrainedModel):
    config_class = ModelConfig
    config: ModelConfig
    _tied_weights_keys = ["lm_head.weight"]

    def __init__(self, config: ModelConfig):
        super().__init__(config)
        self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_size)
        self.layers = nn.ModuleList([DecoderLayer(config) for _ in range(config.n_layers)])
        self.norm = RMSNorm(config.hidden_size)
        self.lm_head = nn.Linear(config.hidden_size, config.vocab_size, bias=False)
        self.post_init()

    def get_input_embeddings(self) -> nn.Embedding:
        return self.embed_tokens

    def get_output_embeddings(self) -> nn.Linear:
        return self.lm_head

    def _init_weights(self, module: nn.Module) -> None:
        if isinstance(module, (nn.Embedding, nn.Linear)):
            nn.init.normal_(module.weight, mean=0.0, std=0.02)

    def forward(self, input_ids: torch.Tensor, labels: torch.Tensor | None = None) -> CausalLMOutputWithPast:
        if input_ids.size(1) > self.config.max_seq_len:
            raise ValueError(f"输入超过模型的 {self.config.max_seq_len} token 上限。")
        x = self.embed_tokens(input_ids)
        for layer in self.layers:
            x = layer(x)
        if labels is None:
            logits = self.lm_head(self.norm(x[:, -1:]))
            return CausalLMOutputWithPast(logits=logits)
        logits = self.lm_head(self.norm(x))
        # dataset 已经把标签错开一位；-100 是补齐位置，不参与损失。
        loss = F.cross_entropy(logits.reshape(-1, self.config.vocab_size), labels.reshape(-1), ignore_index=-100)
        return CausalLMOutputWithPast(loss=loss, logits=logits)
