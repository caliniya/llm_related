# Qwen2 的 Megatron 模型组装

从整体模型到解码层，再到权重装载；并行实现必须保持与原模型相符的因果掩码、参数排列和输出含义。

**阅读入口：** [`modeling_qwen2_megatron.py`](modeling_qwen2_megatron.py) → [`layers/`](layers/README.md) → [`checkpoint_utils/`](checkpoint_utils/README.md)

**自检：** 同一组逻辑网络层如何对应不同并行 rank 上的本地层？

[上一级](../README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../README.md)
