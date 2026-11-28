# 交互反馈不同于工具执行

`BaseInteraction` 定义多轮交互的生命周期，GSM8K 例子给出与任务相关的反馈。不要把交互对本轮的反馈混同于 PPO 的最终优势。

**阅读入口：** [`base.py`](base.py) → [`gsm8k_interaction.py`](gsm8k_interaction.py) → [`utils/`](utils/README.md)

**自检：** 对同一个回答，下一轮的提示和训练使用的最终得分是否必须相同？

[上一级](../README.md) · [本实验入口](../../README.md) · [仓库学习地图](../../../README.md)
