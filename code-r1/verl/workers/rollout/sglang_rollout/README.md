# SGLang 的 rollout 与异步服务

先看数据预处理和返回序列，再看异步 server 如何把调度请求送给推理引擎。多轮工具样例在 examples，不必为了读接口启动后端。

**阅读入口：** [`sglang_rollout.py`](sglang_rollout.py) → [`async_sglang_server.py`](async_sglang_server.py) → [`utils.py`](utils.py)

**自检：** 前端提交的请求与后端最终返回给 trainer 的批次分别使用什么表示？

[上一级](../README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../README.md)
