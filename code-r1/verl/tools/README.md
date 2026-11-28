# 工具 schema 与实际实现的边界

先从 `BaseTool` 和 schema 看模型能提出什么请求，再以 GSM8K 工具查看生命周期与返回数据。调用代码执行服务的工具应保持隔离，学习接口用固定返回结果即可。

**阅读入口：** [`schemas.py`](schemas.py) → [`base_tool.py`](base_tool.py) → [`gsm8k_tool.py`](gsm8k_tool.py) → [`utils/`](utils/README.md)

**自检：** 模型生成的一组参数、实际工具输出以及写回会话的消息，是谁分别负责的？

[上一级](../README.md) · [本实验入口](../../README.md) · [仓库学习地图](../../../README.md)
