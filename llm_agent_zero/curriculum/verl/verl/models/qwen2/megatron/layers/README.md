# Qwen2 解码层的并行部件（出题端快照）

先读 parallel_decoder 的组合顺序，再看 attention、线性层与 MLP 的分片；这里改变计算分工，不是另一种预训练任务。

**本地阅读入口：** [`parallel_decoder.py`](parallel_decoder.py) → [`parallel_attention.py`](parallel_attention.py) → [`parallel_linear.py`](parallel_linear.py) → [`parallel_mlp.py`](parallel_mlp.py)

[上一级](../README.md) · [共用讲解与自检](../../../../../../../../code-r1/verl/models/qwen2/megatron/layers/README.md) · [本实验入口](../../../../../../README.md) · [仓库学习地图](../../../../../../../../README.md)
