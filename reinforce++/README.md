# REINFORCE++：分清组内基线和批次标准化

[train_reinforce++.py](train_reinforce++.py) 在 `ReinForcePlusPlusTrainer.train` 中从回答得分和 KL 项构造奖励。`use_baseline` 决定是否减去同题组均值；优势的批次标准化是另一个开关。不要把它们当作同一步，也不要把这个基线误作 [RLOO](../rloo/README.md) 的留一均值。

**阅读与运行。** 先看 [data_process.ipynb](data_process.ipynb) 生成 `prompt`、`answer`；再看 `correctness_reward`、`DataCollator`、`use_baseline` 的两个分支和最终代理损失。笔记本输出 `data_gsm8k/gsm8k_train.parquet`，脚本默认读取 `data`。对齐路径、准备模型、兼容的 TRL/Transformers/Accelerate 和设备后，入口是 `python train_reinforce++.py`，输出目录见 `output_reinforce++`。

**练习。** 令 A 题两次得分 `[0, 2]`，B 题 `[8, 10]`。组内减均值后两题都是 `[-1, 1]`；如果先把四个得分放在一起减均值，结果不同。用这个例子定位源码里先后处理的张量维度。

[返回仓库学习地图](../README.md)
