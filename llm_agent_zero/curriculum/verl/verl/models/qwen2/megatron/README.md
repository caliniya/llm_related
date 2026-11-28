# Qwen2 的 Megatron 模型组装（出题端快照）

从整体模型到解码层，再到权重装载；并行实现必须保持与原模型相符的因果掩码、参数排列和输出含义。

**本地阅读入口：** [`modeling_qwen2_megatron.py`](modeling_qwen2_megatron.py) → [`layers/`](layers/README.md) → [`checkpoint_utils/`](checkpoint_utils/README.md)

[上一级](../README.md) · [共用讲解与自检](../../../../../../../code-r1/verl/models/qwen2/megatron/README.md) · [本实验入口](../../../../../README.md) · [仓库学习地图](../../../../../../../README.md)
