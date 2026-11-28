# 工具交互数据的 SFT 与训练配方

从单轮和多轮 SFT 的预处理读起，区分模型产生的片段与工具返回的观察；这里还包含外部工具设置，学习格式不需要执行生成的代码。

**阅读入口：** [`retool_sft_preprocess.py`](retool_sft_preprocess.py) → [`retool_multi_turn_sft_preprocess.py`](retool_multi_turn_sft_preprocess.py) → [`retool.py`](retool.py)

**自检：** 在一段多轮轨迹里，哪些位置应作为模型的监督目标，哪些只是来自环境的上下文？

[上一级](../README.md) · [本实验入口](../../README.md) · [仓库学习地图](../../../README.md)
