"""加载本项目保存的权重和分词器，做纯文本续写。"""

import argparse
import math
from pathlib import Path

import torch

from model import StudyLM
from settings import DEFAULT_CONFIG, encode_text, load_tokenizer, project_path, read_config


@torch.inference_mode()
def continue_ids(
    model: StudyLM, prompt_ids: list[int], budget: int, eos_id: int | None, temperature: float,
) -> list[int]:
    x = torch.tensor([prompt_ids], device=model.embed_tokens.weight.device, dtype=torch.long)
    new_ids = []
    for _ in range(budget):
        scores = model(input_ids=x).logits[:, -1, :].float()
        if temperature == 0:
            token = scores.argmax(dim=-1, keepdim=True)
        else:
            values, indices = scores.topk(min(20, scores.size(-1)), dim=-1)
            probabilities = ((values - values[:, :1]) / temperature).softmax(dim=-1)
            token = indices.gather(-1, torch.multinomial(probabilities, num_samples=1))
        token_id = int(token.item())
        if token_id == eos_id:
            break
        new_ids.append(token_id)
        x = torch.cat((x, token), dim=1)
    return new_ids


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG, help="寻找默认输出目录的配置文件")
    parser.add_argument("--model-dir", type=Path, help="指定训练产物的整个目录，而不是单个权重文件")
    parser.add_argument("--prompt", required=True, help="要续写的开头")
    parser.add_argument("--max-new-tokens", type=int, default=40, help="最多生成多少 token（默认 40）")
    parser.add_argument("--temperature", type=float, default=0.7, help="采样温度；0 表示每次选最高分")
    args = parser.parse_args()
    if not args.prompt.strip() or args.max_new_tokens < 1:
        parser.error("开头不能为空；--max-new-tokens 必须大于 0。")
    if not math.isfinite(args.temperature) or args.temperature < 0:
        parser.error("--temperature 必须是非负的有限数。")

    try:
        model_dir = args.model_dir or project_path(read_config(args.config)["paths"]["output_dir"])
        model_dir = model_dir.resolve()
        if not (model_dir / "config.json").is_file():
            raise FileNotFoundError(f"没有找到模型配置：{model_dir / 'config.json'}。请先训练，或传入 --model-dir。")
        tokenizer = load_tokenizer(model_dir)
        model = StudyLM.from_pretrained(str(model_dir), local_files_only=True)
        if len(tokenizer) != model.config.vocab_size:
            raise ValueError("分词器词表大小与权重不匹配，请用训练时保存的整套文件。")
    except (OSError, ValueError, KeyError) as exc:
        parser.error(str(exc))

    prompt_ids = encode_text(tokenizer, args.prompt, end=False)
    budget = min(args.max_new_tokens, model.config.max_seq_len - len(prompt_ids))
    if not prompt_ids or budget < 1:
        parser.error(f"开头分词后为空，或没有生成空间（模型上限 {model.config.max_seq_len} token）。")
    model.to("cuda" if torch.cuda.is_available() else "cpu").eval()
    generated = continue_ids(model, prompt_ids, budget, tokenizer.eos_token_id, args.temperature)
    text = tokenizer.decode(generated, skip_special_tokens=True)
    print(f"开头：{args.prompt}")
    print(f"续写：{text if text.strip() else '（没有生成可显示的正文）'}")


if __name__ == "__main__":
    main()
