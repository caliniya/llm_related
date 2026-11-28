# Megatron worker 的角色与分组（出题端快照）

这里把基础 worker 抽象加上 Megatron 的并行 rank 信息，使控制器能按模型并行拓扑进行分派。

**本地阅读入口：** [`worker.py`](worker.py) → [`worker_group.py`](worker_group.py)

[上一级](../README.md) · [共用讲解与自检](../../../../../../../code-r1/verl/single_controller/base/megatron/README.md) · [本实验入口](../../../../../README.md) · [仓库学习地图](../../../../../../../README.md)
