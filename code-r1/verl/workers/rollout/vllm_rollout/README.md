# vLLM 同步分布式与异步采样路径

SPMD 和异步服务文件处理不同调用路径；重点是把同一策略的权重及采样参数交给引擎，再向训练器返回序列。

**阅读入口：** [`vllm_rollout_spmd.py`](vllm_rollout_spmd.py) → [`vllm_async_server.py`](vllm_async_server.py)

**自检：** 哪些差异只关乎调度方式，哪些会真正改变采样出的 token？

[上一级](../README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../README.md)
