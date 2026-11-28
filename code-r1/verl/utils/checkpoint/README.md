# 不同分布式后端怎样保存与恢复训练

基类描述共同约定，两种管理器分别服务 FSDP 与 Megatron。存盘不仅涉及模型参数，还可能涉及优化器等训练状态。

**阅读入口：** [`checkpoint_manager.py`](checkpoint_manager.py) → [`fsdp_checkpoint_manager.py`](fsdp_checkpoint_manager.py) → [`megatron_checkpoint_manager.py`](megatron_checkpoint_manager.py)

**自检：** 先判断目的是恢复原训练还是用于推理，再列出必须保留的状态；两份清单有何不同？

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
