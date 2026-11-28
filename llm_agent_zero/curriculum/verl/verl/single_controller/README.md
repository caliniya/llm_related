# 单控制器如何组织多个 worker（出题端快照）

先看抽象层如何描述 worker、worker group 与分派方式，再看 Ray 把这些抽象落到远程对象上。这里管执行位置，不定义奖励或损失。

**本地阅读入口：** [`base/`](base/README.md) → [`ray/`](ray/README.md)

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/verl/single_controller/README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../../README.md)
