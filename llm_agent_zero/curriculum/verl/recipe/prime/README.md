# PRIME 的奖励与策略训练（出题端快照）

入口、专用 Ray trainer、算法函数以及数据并行的奖励模型分别实现不同环节。先画出策略更新和奖励模型更新的两条线。

**本地阅读入口：** [`main_prime.py`](main_prime.py) → [`prime_ray_trainer.py`](prime_ray_trainer.py) → [`prime_core_algos.py`](prime_core_algos.py) → [`prime_dp_rm.py`](prime_dp_rm.py)

**其他子目录：**

- [`config/`](config/README.md)：PRIME 的训练参数

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/recipe/prime/README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../../README.md)
