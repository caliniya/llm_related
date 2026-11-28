# Ray worker 如何会合并建立通信

`NCCLIDStore` 和创建 communicator 的逻辑协调各参与者共享通信所需信息。这里解决的是建组，不是数据集 shuffle。

**阅读入口：** [`ray_backend.py`](ray_backend.py)

**自检：** 要让两个 worker 通信，只有相同模型权重是否足够？还要就哪些 rank 和通信信息达成一致？

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
