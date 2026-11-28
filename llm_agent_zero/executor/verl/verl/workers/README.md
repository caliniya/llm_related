# 策略、价值、奖励与采样由谁执行（解题端快照）

先看 actor 和 rollout 怎样消费同一策略的不同状态，再看 critic 与奖励管理器。外层 FSDP/Megatron worker 把这些角色接到具体分布式后端。

**本地阅读入口：** [`actor/`](actor/README.md) → [`rollout/`](rollout/README.md) → [`critic/`](critic/README.md) → [`reward_manager/`](reward_manager/README.md)

与共用导读所据快照相比，本目录下内容不同的文件：[`fsdp_workers.py`](fsdp_workers.py)。需要复现实验时以这些本地文件为准。

**其他子目录：**

- [`reward_model/`](reward_model/README.md)：模型型奖励的 worker 接口
- [`sharding_manager/`](sharding_manager/README.md)：在训练与推理后端之间交接分片

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/verl/workers/README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../../README.md)
