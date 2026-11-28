# 比较不同奖励来源的 PPO 端到端场景（解题端快照）

先并排读函数奖励和模型奖励的配置，再看单卡或专家并行用例；目的是隔离各类集成问题。

**本地阅读入口：** [`run_function_reward.sh`](run_function_reward.sh) → [`run_model_reward.sh`](run_model_reward.sh) → [`run_single_gpu.sh`](run_single_gpu.sh)

**其他子目录：**

- [`expert_parallel/`](expert_parallel/README.md)：专家并行场景的微型模型配置

[上一级](../README.md) · [共用讲解与自检](../../../../../../code-r1/tests/special_e2e/ppo_trainer/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../../README.md)
