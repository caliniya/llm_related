# Ray worker 如何会合并建立通信（出题端快照）

`NCCLIDStore` 和创建 communicator 的逻辑协调各参与者共享通信所需信息。这里解决的是建组，不是数据集 shuffle。

**本地阅读入口：** [`ray_backend.py`](ray_backend.py)

[上一级](../README.md) · [共用讲解与自检](../../../../../../code-r1/verl/utils/rendezvous/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../../README.md)
