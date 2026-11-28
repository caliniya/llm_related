# SGLang 的 rollout 与异步服务（出题端快照）

先看数据预处理和返回序列，再看异步 server 如何把调度请求送给推理引擎。多轮工具样例在 examples，不必为了读接口启动后端。

**本地阅读入口：** [`sglang_rollout.py`](sglang_rollout.py) → [`async_sglang_server.py`](async_sglang_server.py) → [`utils.py`](utils.py)

[上一级](../README.md) · [共用讲解与自检](../../../../../../../code-r1/verl/workers/rollout/sglang_rollout/README.md) · [本实验入口](../../../../../README.md) · [仓库学习地图](../../../../../../../README.md)
