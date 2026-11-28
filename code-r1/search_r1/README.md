# Search-R1 的生成循环与检索后端

这部分扩展将策略生成动作与搜索返回的文段串联。先分清谁生成查询、谁查索引，以及检索结果如何成为下一轮观察；它不是 Code-R1 的评分器。

**阅读入口：** [`llm_agent/`](llm_agent/README.md) → [`search/`](search/README.md)

**自检：** 画出一次“生成查询 → 取得文段 → 继续回答”的数据流，哪些 token 来自模型？

[上一级](../README.md) · [仓库学习地图](../../README.md)
