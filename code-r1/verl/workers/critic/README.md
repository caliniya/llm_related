# 价值函数训练与策略训练分开

Critic 用位置上的回报目标拟合价值估计；并行后端可以不同，但目标不是预测下一个 token 或判断答案格式。

**阅读入口：** [`base.py`](base.py) → [`dp_critic.py`](dp_critic.py) → [`megatron_critic.py`](megatron_critic.py)

**自检：** 对照 actor，critic 多消费哪种训练目标，又返回什么供优势估计使用？

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
