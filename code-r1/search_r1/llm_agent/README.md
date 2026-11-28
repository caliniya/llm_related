# 把搜索观察拼回生成批次

`LLMGenerationManager` 协调多轮生成与观察，`TensorHelper` 整理位置和掩码。先读输入输出的批维，再看哪些样本在后续轮次仍然活跃。

**阅读入口：** [`generation.py`](generation.py) → [`tensor_helper.py`](tensor_helper.py)

**自检：** 同一批中有些回答已结束、有些还要检索时，如何维持各样本与其观察的对应？

[上一级](../README.md) · [本实验入口](../../README.md) · [仓库学习地图](../../../README.md)
