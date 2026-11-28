# Code-R1 的样本转换

这里将指令数据加工为 verl 能消费的代码任务，和 GDPO 的数学数据不是同一套。notebook 读取外部 JSONL，写出 code_train 与 code_val 两份 Parquet。

**阅读入口：** [`data_process.ipynb`](data_process.ipynb)

**自检：** 挑一条记录，说明哪一列用于生成回答，哪一列会交给评分器；训练/验证切片从哪两段取？

[上一级](../README.md) · [仓库学习地图](../../README.md)
