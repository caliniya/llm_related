# Transformers 后端的模型适配

共用前向、按模型定义的注意力以及运行时补丁分开放置。先查共用输出，再看一个具体模型哪些部分被调整。

**阅读入口：** [`dense_common.py`](dense_common.py) → [`llama.py`](llama.py) → [`qwen2_5_vl.py`](qwen2_5_vl.py) → [`monkey_patch.py`](monkey_patch.py)

**自检：** 框架需要的 PPO 输出和普通语言模型输出有何不同？哪处补丁只影响某类模型？

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
