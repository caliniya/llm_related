# Megatron 奖励模型的并行前向（出题端快照）

这一实现将奖励模型计算放入 Megatron worker。先看 `compute_reward` 一类接口的输出，再与不需模型的规则奖励区分。

**本地阅读入口：** [`reward_model.py`](reward_model.py)

[上一级](../README.md) · [共用讲解与自检](../../../../../../../code-r1/verl/workers/reward_model/megatron/README.md) · [本实验入口](../../../../../README.md) · [仓库学习地图](../../../../../../../README.md)
