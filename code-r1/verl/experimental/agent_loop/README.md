# 一次会话如何成为 rollout 结果

`AgentLoopBase` 与 `AgentLoopOutput` 约定接口；单轮例子仅生成一次，工具版还要容纳中间观察。读一笔请求而非同时追所有异步 worker。

**阅读入口：** [`single_turn_agent_loop.py`](single_turn_agent_loop.py) → [`agent_loop.py`](agent_loop.py) → [`tool_agent_loop.py`](tool_agent_loop.py)

**自检：** 在 prompt、模型生成和外部观察之间画边界；哪些 token 应纳入回答掩码？

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
