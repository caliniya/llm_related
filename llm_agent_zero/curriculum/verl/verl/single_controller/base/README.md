# Worker、WorkerGroup 与调用分派（出题端快照）

worker 表示训练角色的执行单元；worker group、资源池和装饰器决定方法怎样被调用、数据如何分发和收集。

**本地阅读入口：** [`worker.py`](worker.py) → [`worker_group.py`](worker_group.py) → [`decorator.py`](decorator.py)

**其他子目录：**

- [`megatron/`](megatron/README.md)：Megatron worker 的角色与分组
- [`register_center/`](register_center/README.md)：Ray 注册中心记录 worker 的位置

[上一级](../README.md) · [共用讲解与自检](../../../../../../code-r1/verl/single_controller/base/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../../README.md)
