# 从分布式权重分片恢复可用模型（解题端快照）

按 base 配置读命令的输入输出，再区分 FSDP 和 Megatron 各自如何还原分片。合并权重不是继续跑一次训练。

**本地阅读入口：** [`__main__.py`](__main__.py) → [`base_model_merger.py`](base_model_merger.py) → [`fsdp_model_merger.py`](fsdp_model_merger.py) → [`megatron_model_merger.py`](megatron_model_merger.py)

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/verl/model_merger/README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../../README.md)
