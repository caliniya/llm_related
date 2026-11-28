# 不同分布式后端怎样保存与恢复训练（出题端快照）

基类描述共同约定，两种管理器分别服务 FSDP 与 Megatron。存盘不仅涉及模型参数，还可能涉及优化器等训练状态。

**本地阅读入口：** [`checkpoint_manager.py`](checkpoint_manager.py) → [`fsdp_checkpoint_manager.py`](fsdp_checkpoint_manager.py) → [`megatron_checkpoint_manager.py`](megatron_checkpoint_manager.py)

[上一级](../README.md) · [共用讲解与自检](../../../../../../code-r1/verl/utils/checkpoint/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../../README.md)
