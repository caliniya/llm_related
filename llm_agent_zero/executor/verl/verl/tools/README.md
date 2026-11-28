# 工具 schema 与实际实现的边界（解题端快照）

先从 `BaseTool` 和 schema 看模型能提出什么请求，再以 GSM8K 工具查看生命周期与返回数据。调用代码执行服务的工具应保持隔离，学习接口用固定返回结果即可。

**本地阅读入口：** [`schemas.py`](schemas.py) → [`base_tool.py`](base_tool.py) → [`gsm8k_tool.py`](gsm8k_tool.py) → [`utils/`](utils/README.md)

与共用导读所据快照相比，本目录下内容不同的文件：[`sandbox_fusion_tools.py`](sandbox_fusion_tools.py)。需要复现实验时以这些本地文件为准。

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/verl/tools/README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../../README.md)
