# Ray 注册中心记录 worker 的位置（出题端快照）

注册中心保存 rank-zero 信息以及 rank 到节点标识的对应，以便同一组 worker 互相发现；它不负责计算梯度。

**本地阅读入口：** [`ray.py`](ray.py)

[上一级](../README.md) · [共用讲解与自检](../../../../../../../code-r1/verl/single_controller/base/register_center/README.md) · [本实验入口](../../../../../README.md) · [仓库学习地图](../../../../../../../README.md)
