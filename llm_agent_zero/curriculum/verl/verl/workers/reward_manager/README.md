# 将任务分数装回回答张量（出题端快照）

注册表按名称选择管理器。先读 naive 如何从一个样本抽取标准答案与回应并写入奖励，再比较 batch 接口；管理器不等于具体的数学判等函数。

**本地阅读入口：** [`registry.py`](registry.py) → [`naive.py`](naive.py) → [`batch.py`](batch.py)

**本实验差异：** 从 [registry.py](registry.py) 看名称怎样找到实现，再和[出题启动脚本](../../../../run.sh)里的 `reward_manager`、批量回调配对。

[上一级](../README.md) · [共用讲解与自检](../../../../../../code-r1/verl/workers/reward_manager/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../../README.md)
