# MCP 工具发现与 schema 转换

`MCPClientManager` 管理外部工具连接，utils 中的 `mcp2openai` 将工具表示转成聊天模型可消费的格式。理解格式不需要连真实服务。

**阅读入口：** [`McpClientManager.py`](McpClientManager.py) → [`utils.py`](utils.py)

**自检：** 把一个只读工具的名称、说明与参数写成表格：哪些信息需要跨协议保留？

[上一级](../README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../README.md)
