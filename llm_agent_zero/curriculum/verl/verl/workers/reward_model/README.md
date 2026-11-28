# 模型型奖励的 worker 接口（出题端快照）

基类约定从 DataProto 计算奖励的接口；这条路径通过一个模型的前向打分，和自定义 Python 规则判定并不相同。

**本地阅读入口：** [`base.py`](base.py) → [`megatron/`](megatron/README.md)

[上一级](../README.md) · [共用讲解与自检](../../../../../../code-r1/verl/workers/reward_model/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../../README.md)
