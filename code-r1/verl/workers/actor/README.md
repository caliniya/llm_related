# Actor 如何依据已收集的回答更新策略

抽象基类约定 log-prob 与更新接口，数据并行和 Megatron 的实现消费回答、优势和掩码。与生成下一批样本的 rollout 角色分开阅读。

**阅读入口：** [`base.py`](base.py) → [`dp_actor.py`](dp_actor.py) → [`megatron_actor.py`](megatron_actor.py)

**自检：** 一个回答的旧 log-prob 与当前重新计算的 log-prob 哪一个能带梯度？

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
