# 单控制器如何组织多个 worker

先看抽象层如何描述 worker、worker group 与分派方式，再看 Ray 把这些抽象落到远程对象上。这里管执行位置，不定义奖励或损失。

**阅读入口：** [`base/`](base/README.md) → [`ray/`](ray/README.md)

**自检：** 同一批数据要向所有 rank 广播或按维度分片，应由控制器还是模型 forward 决定？

[上一级](../README.md) · [本实验入口](../../README.md) · [仓库学习地图](../../../README.md)
