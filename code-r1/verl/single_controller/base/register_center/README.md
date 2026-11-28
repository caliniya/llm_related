# Ray 注册中心记录 worker 的位置

注册中心保存 rank-zero 信息以及 rank 到节点标识的对应，以便同一组 worker 互相发现；它不负责计算梯度。

**阅读入口：** [`ray.py`](ray.py)

**自检：** 在 `set_worker_info` 和 `get_worker_info` 中分别找出键与值，哪一个表示逻辑身份？

[上一级](../README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../README.md)
