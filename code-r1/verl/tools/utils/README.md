# 工具的注册、实例化和检索辅助

这里将配置中的类名和 schema 转为工具实例；搜索辅助则处理请求和结果文段。MCP 客户端连接还有单独一层。

**阅读入口：** [`tool_registry.py`](tool_registry.py) → [`search_r1_like_utils.py`](search_r1_like_utils.py) → [`mcp_clients/`](mcp_clients/README.md)

**自检：** “工具未注册”和“工具已选到但没有返回文段”分别该从哪里排查？

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
