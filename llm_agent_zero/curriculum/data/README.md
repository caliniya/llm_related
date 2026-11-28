# 出题端的种子数据

[curriculum_train.parquet](curriculum_train.parquet) 来自[生成脚本](../generate_curriculum_train_data.py)。它保存的是让模型生成新题的对话和 verl 所需元数据；不是包含许多不同数学题及标准解的评测集。

有 pandas 和 Parquet 引擎时，可在本目录只读检查：`python -c "import pandas as pd; d=pd.read_parquet('curriculum_train.parquet'); print(d.columns.tolist()); print(d.iloc[0]['prompt'])"`。对照两行的 `prompt` 和 `extra_info`，解释重复提示为什么仍可采样出不同题目。不要为了阅读而重跑会覆盖它的 [run.sh](../run.sh)。

[返回仓库学习地图](../../../README.md)
