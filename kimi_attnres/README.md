# AttnRes：让模型学习从哪些旧层取回信息

普通残差连接把当前计算与残差相加；这里的 `attn_res` 为同一 token 在**不同层/子层**留下的状态分配权重。注意它和“一个 token 关注序列里的哪些其他 token”是两条不同的轴。

**阅读路线**

1. 打开 [train.py](train.py) 的 `DecoderLayer.attn_res`：历史状态堆成 `[batch, seq, layer, dim]`，归一化后的 key 和可学习 query 产生分数，在 `layer` 轴做 softmax 后加权求和。
2. 紧接着读 `DecoderLayer.forward`：注意力前和前馈前各聚合一次，使用不同 query；再看 `past_layer_states` 在哪两处追加状态。对照[普通 MoE 解码层](../train_moe_from_scratch/moe_train.py)。
3. [dataset.py](dataset.py) 和[词表](tokenizer/README.md)负责输入；`python train.py` 预训练，[sft_train.py](sft_train.py) 做 SFT，[test.py](test.py) 读取 checkpoint 生成文本。

**先做的小练习。** 给同一位置写出两个旧状态，假设注意力权重分别为 `0.25`、`0.75`，手算混合向量。然后在源码找到权重和为 1 的那一维。

**实际运行前**准备 `pretrain.jsonl`、`sft_1024.jsonl`、PyTorch 与 Transformers；微调和测试脚本默认指向特定步数的 checkpoint，并未附带。只研究残差机制不用先跑训练。

[返回仓库学习地图](../README.md)
