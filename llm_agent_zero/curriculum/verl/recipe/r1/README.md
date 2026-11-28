# R1 风格模型的任务评估配方（出题端快照）

这里组合数据处理、任务特有的判分和评估入口；不要与顶层 `deepseek_learn` 的小型训练脚本混为一谈。

**本地阅读入口：** [`data_process.py`](data_process.py) → [`main_eval.py`](main_eval.py) → [`reward_score.py`](reward_score.py) → [`tasks/`](tasks/README.md)

**其他子目录：**

- [`config/`](config/README.md)：R1 评估的配置

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/recipe/r1/README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../../README.md)

---

# DeepSeek R1 Reproduction

This recipe is under development, if you are interested, checkout the TODO list and join this project! https://github.com/volcengine/verl/issues/708 

## Reproducing Evaluation

Eval Results of DS-R1-Distill-Qwen2.5-1.5B (k=8)

Dataset | Test Results | Reported
-- | -- | --
GPQA Diamond | 35.3 | 33.8
LiveCodeBench | 16.9 | 16.9
AIME 2024 | 30.4 | 28.9
CNMO 2024 (en) | 45.1 | -
CNMO 2024 (zh) | 41.0 | -

---

Eval Results (DS-R1)

Dataset | Test Results (k=1) | Test Results (k=4) | Reported
-- | -- | -- | --
GPQA Diamond | 67.7 | 69.6 | 71.5
LiveCodeBench | 64.7 | 63.1 | 65.9
AIME 2024 | 86.7 | 79.2 | 79.8
CNMO 2024 | 75.0 | 78.5 | 78.8
