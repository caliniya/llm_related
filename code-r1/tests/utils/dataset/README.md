# 用样本检验 dataset 与 sampler

分别对 RL、单轮和多轮 SFT 数据及采样器查字段、掩码或选样约定，适合和实现一一对照。

**阅读入口：** [`test_rl_dataset_on_cpu.py`](test_rl_dataset_on_cpu.py) → [`test_sft_dataset_on_cpu.py`](test_sft_dataset_on_cpu.py) → [`test_multiturn_sft_dataset_on_cpu.py`](test_multiturn_sft_dataset_on_cpu.py)

**自检：** 多轮对话与单轮 SFT 使用相同一行文本时，监督位置是否还相同？

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
