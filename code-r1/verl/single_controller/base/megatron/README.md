# Megatron worker 的角色与分组

这里把基础 worker 抽象加上 Megatron 的并行 rank 信息，使控制器能按模型并行拓扑进行分派。

**阅读入口：** [`worker.py`](worker.py) → [`worker_group.py`](worker_group.py)

**自检：** 全局 rank 与张量、流水或数据并行 rank 为何不能直接互换？

[上一级](../README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../README.md)
