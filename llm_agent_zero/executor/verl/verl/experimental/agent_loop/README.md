# 一次会话如何成为 rollout 结果（解题端快照）

`AgentLoopBase` 与 `AgentLoopOutput` 约定接口；单轮例子仅生成一次，工具版还要容纳中间观察。读一笔请求而非同时追所有异步 worker。

**本地阅读入口：** [`single_turn_agent_loop.py`](single_turn_agent_loop.py) → [`agent_loop.py`](agent_loop.py) → [`tool_agent_loop.py`](tool_agent_loop.py)

**本实验差异：** [tool_agent_loop.py](tool_agent_loop.py) 中除了普通 `ToolAgentLoop` 还有 `PythonAgentLoop`，与样本的 `agent_name` 和本份训练配置关联。学习时用固定的工具响应，不在宿主机执行生成代码。

[上一级](../README.md) · [共用讲解与自检](../../../../../../code-r1/verl/experimental/agent_loop/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../../README.md)
