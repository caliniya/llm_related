# 一次会话如何成为 rollout 结果（出题端快照）

`AgentLoopBase` 与 `AgentLoopOutput` 约定接口；单轮例子仅生成一次，工具版还要容纳中间观察。读一笔请求而非同时追所有异步 worker。

**本地阅读入口：** [`single_turn_agent_loop.py`](single_turn_agent_loop.py) → [`agent_loop.py`](agent_loop.py) → [`tool_agent_loop.py`](tool_agent_loop.py)

与共用导读所据快照相比，本目录下内容不同的文件：[`agent_loop.py`](agent_loop.py)、[`tool_agent_loop.py`](tool_agent_loop.py)。需要复现实验时以这些本地文件为准。

[上一级](../README.md) · [共用讲解与自检](../../../../../../code-r1/verl/experimental/agent_loop/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../../README.md)
