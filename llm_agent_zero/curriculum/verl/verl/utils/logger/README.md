# 带 rank 的输出与聚合日志（出题端快照）

`LocalLogger` 和装饰器帮助在分布式执行中组织打印，部分接口只由 rank 0 输出。它们与 optimizer 是否更新没有直接关系。

**本地阅读入口：** [`aggregate_logger.py`](aggregate_logger.py)

[上一级](../README.md) · [共用讲解与自检](../../../../../../code-r1/verl/utils/logger/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../../README.md)
