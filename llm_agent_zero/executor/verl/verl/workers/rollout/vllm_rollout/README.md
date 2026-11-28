# vLLM 同步分布式与异步采样路径（解题端快照）

SPMD 和异步服务文件处理不同调用路径；重点是把同一策略的权重及采样参数交给引擎，再向训练器返回序列。

**本地阅读入口：** [`vllm_rollout_spmd.py`](vllm_rollout_spmd.py) → [`vllm_async_server.py`](vllm_async_server.py)

[上一级](../README.md) · [共用讲解与自检](../../../../../../../code-r1/verl/workers/rollout/vllm_rollout/README.md) · [本实验入口](../../../../../README.md) · [仓库学习地图](../../../../../../../README.md)
