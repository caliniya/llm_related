# 在训练与推理后端之间交接分片（出题端快照）

根据训练并行方式和 rollout 后端选具体管理器。它负责阶段切换时的权重或数据布局，不是模型格式的永久离线导出。

**本地阅读入口：** [`base.py`](base.py) → [`fsdp_vllm.py`](fsdp_vllm.py) → [`fsdp_sglang.py`](fsdp_sglang.py) → [`megatron_vllm.py`](megatron_vllm.py)

[上一级](../README.md) · [共用讲解与自检](../../../../../../code-r1/verl/workers/sharding_manager/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../../README.md)
