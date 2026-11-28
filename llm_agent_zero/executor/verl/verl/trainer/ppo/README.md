# 沿一次优化迭代查控制流、奖励与公式（解题端快照）

Ray trainer 组织采样和更新，reward 模块决定如何拿分，core_algos 实现优势或损失计算，metric_utils 用于观测而不是更新。先追一条样本，再通读循环。

**本地阅读入口：** [`ray_trainer.py`](ray_trainer.py) → [`reward.py`](reward.py) → [`core_algos.py`](core_algos.py) → [`metric_utils.py`](metric_utils.py)

**本实验差异：** 本地 [reward.py](reward.py) 的 `compute_reward` 按同题候选提取答案、做多数票并写入回答末端。[上一级占位评分器](../../../../executor_reward.py)并不实现此步骤。

[上一级](../README.md) · [共用讲解与自检](../../../../../../code-r1/verl/trainer/ppo/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../../README.md)
