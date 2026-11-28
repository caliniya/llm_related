# Megatron 并行、优化器与存档辅助（解题端快照）

按数据被切分的维度选择 tensor、sequence 或 pipeline 模块，再看相应优化器、内存和分布式 checkpoint 接口。

**本地阅读入口：** [`tensor_parallel.py`](tensor_parallel.py) → [`sequence_parallel.py`](sequence_parallel.py) → [`pipeline_parallel.py`](pipeline_parallel.py) → [`dist_checkpointing.py`](dist_checkpointing.py)

[上一级](../README.md) · [共用讲解与自检](../../../../../../code-r1/verl/utils/megatron/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../../README.md)
