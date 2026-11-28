# 比较不同奖励来源的 PPO 端到端场景

先并排读函数奖励和模型奖励的配置，再看单卡或专家并行用例；目的是隔离各类集成问题。

**阅读入口：** [`run_function_reward.sh`](run_function_reward.sh) → [`run_model_reward.sh`](run_model_reward.sh) → [`run_single_gpu.sh`](run_single_gpu.sh)

**自检：** 训练入口相似时，如何从配置判断得分来自 Python 函数还是已加载的奖励模型？

**其他子目录：**

- [`expert_parallel/`](expert_parallel/README.md)：专家并行场景的微型模型配置

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
