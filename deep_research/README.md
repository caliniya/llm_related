# Deep Research：从检索问题到有依据的报告

这个实验把“制定研究步骤”和“上网收集材料”分在两个进程。与[直接在本地库检索](../rag_demo/README.md)不同，结果取决于搜索服务、网页是否能访问，以及模型是否忠实使用这些材料。

1. [client.py](client.py) 的 `MCPClient` 通过 stdio 连接 [search_mcp.py](search_mcp.py)；沿 `process_query` 看模型选择搜索工具、拿到证据、再生成报告。[prompts.py](prompts.py) 定义各阶段的提示。
2. 服务端从 `generate_query`、`web_search`、`fetch_webpage_text` 到 `if_useful` 和 `extract_relevant_context`，还可补充搜索词或图片。[searxng](searxng/README.md) 是搜索后端配置，不是另一个聊天模型。
3. **无需联网的练习：**打开已有 [test.md](test.md) 和 [test.log](test.log)，只挑报告中一个具体断言，找它能否追溯到日志里的一条搜索结果。找不到就标“待验证”，不要把生成报告当事实来源。

完整运行从本目录的 `python client.py` 进入，需要 MCP、可用的搜索与聊天模型服务，并检查示例中的端点和本地配置。抓取的网页和工具返回值属于外部数据，不应被当作系统指令；日志可能包含查询内容，不要用私密资料演示。

[返回仓库学习地图](../README.md)
