# 从分布式权重分片恢复可用模型

按 base 配置读命令的输入输出，再区分 FSDP 和 Megatron 各自如何还原分片。合并权重不是继续跑一次训练。

**阅读入口：** [`__main__.py`](__main__.py) → [`base_model_merger.py`](base_model_merger.py) → [`fsdp_model_merger.py`](fsdp_model_merger.py) → [`megatron_model_merger.py`](megatron_model_merger.py)

**自检：** 为什么模型在训练时有多个 rank 的文件，而下游推理往往需要另一种组织方式？

[上一级](../README.md) · [本实验入口](../../README.md) · [仓库学习地图](../../../README.md)
