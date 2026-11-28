# 将任务分数装回回答张量（GDPO快照）

注册表按名称选择管理器。先读 naive 如何从一个样本抽取标准答案与回应并写入奖励，再比较 batch 接口；管理器不等于具体的数学判等函数。

**本地阅读入口：** [`registry.py`](registry.py) → [`naive.py`](naive.py) → [`batch.py`](batch.py)

**本实验差异：** [gdpo.py](gdpo.py) 是本份独有的管理器。它接收 `(总分, 格式分, 正确性分)`，每个分数都落在对应回答的最后一个有效 token。

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/verl/workers/reward_manager/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../README.md)
