# 沿一次优化迭代查控制流、奖励与公式（出题端快照）

Ray trainer 组织采样和更新，reward 模块决定如何拿分，core_algos 实现优势或损失计算，metric_utils 用于观测而不是更新。先追一条样本，再通读循环。

**本地阅读入口：** [`ray_trainer.py`](ray_trainer.py) → [`reward.py`](reward.py) → [`core_algos.py`](core_algos.py) → [`metric_utils.py`](metric_utils.py)

**本实验差异：** 本地 [reward.py](reward.py) 将数据传给 reward manager；结合[实验的批量回调](../../../../curriculum_reward.py) 阅读实际难度、工具次数与重复惩罚，不要把同名解题端的投票逻辑移植到这里。

[上一级](../README.md) · [共用讲解与自检](../../../../../../code-r1/verl/trainer/ppo/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../../README.md)
