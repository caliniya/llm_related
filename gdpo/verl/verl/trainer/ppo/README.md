# 沿一次优化迭代查控制流、奖励与公式（GDPO快照）

Ray trainer 组织采样和更新，reward 模块决定如何拿分，core_algos 实现优势或损失计算，metric_utils 用于观测而不是更新。先追一条样本，再通读循环。

**本地阅读入口：** [`ray_trainer.py`](ray_trainer.py) → [`reward.py`](reward.py) → [`core_algos.py`](core_algos.py) → [`metric_utils.py`](metric_utils.py)

**本实验差异：** 重点看 [ray_trainer.py](ray_trainer.py) 的 `compute_advantage`：格式、正确性分别调用 GRPO 优势函数，合计后按回答掩码 whitening。[reward.py](reward.py) 负责把奖励带入该链路。

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/verl/trainer/ppo/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../README.md)
