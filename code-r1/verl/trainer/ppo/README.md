# 沿一次优化迭代查控制流、奖励与公式

Ray trainer 组织采样和更新，reward 模块决定如何拿分，core_algos 实现优势或损失计算，metric_utils 用于观测而不是更新。先追一条样本，再通读循环。

**阅读入口：** [`ray_trainer.py`](ray_trainer.py) → [`reward.py`](reward.py) → [`core_algos.py`](core_algos.py) → [`metric_utils.py`](metric_utils.py)

**自检：** 记录旧策略 log-prob、参照 log-prob、回答掩码和优势的来源；哪一个只在特定算法中需要？

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
