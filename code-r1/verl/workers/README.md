# 策略、价值、奖励与采样由谁执行

先看 actor 和 rollout 怎样消费同一策略的不同状态，再看 critic 与奖励管理器。外层 FSDP/Megatron worker 把这些角色接到具体分布式后端。

**阅读入口：** [`actor/`](actor/README.md) → [`rollout/`](rollout/README.md) → [`critic/`](critic/README.md) → [`reward_manager/`](reward_manager/README.md)

**自检：** 将“生成回答、给回答打分、估计价值、更新策略”逐一对应到角色；哪一步不是每种算法都需要？

**其他子目录：**

- [`reward_model/`](reward_model/README.md)：模型型奖励的 worker 接口
- [`sharding_manager/`](sharding_manager/README.md)：在训练与推理后端之间交接分片

[上一级](../README.md) · [本实验入口](../../README.md) · [仓库学习地图](../../../README.md)
