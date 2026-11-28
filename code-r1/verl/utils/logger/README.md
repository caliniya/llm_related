# 带 rank 的输出与聚合日志

`LocalLogger` 和装饰器帮助在分布式执行中组织打印，部分接口只由 rank 0 输出。它们与 optimizer 是否更新没有直接关系。

**阅读入口：** [`aggregate_logger.py`](aggregate_logger.py)

**自检：** 日志只有一行时，如何区分“只有一个 worker 运行”和“只让一个 rank 打印”？

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
