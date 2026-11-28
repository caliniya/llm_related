# Megatron 奖励模型的并行前向

这一实现将奖励模型计算放入 Megatron worker。先看 `compute_reward` 一类接口的输出，再与不需模型的规则奖励区分。

**阅读入口：** [`reward_model.py`](reward_model.py)

**自检：** 给同一批回答换掉奖励后端时，下游训练器希望收到怎样的结构？

[上一级](../README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../README.md)
