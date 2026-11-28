# 模型型奖励的 worker 接口

基类约定从 DataProto 计算奖励的接口；这条路径通过一个模型的前向打分，和自定义 Python 规则判定并不相同。

**阅读入口：** [`base.py`](base.py) → [`megatron/`](megatron/README.md)

**自检：** 两种奖励若要进入同一训练器，输出须对齐哪些序列位置或批次字段？

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
