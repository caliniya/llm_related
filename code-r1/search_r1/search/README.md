# 为搜索动作提供文档与重排

构建索引、接收检索请求、返回和重排文段是不同职责。阅读时可用固定的假文档理解响应，不必启动联网搜索或下载索引。

**阅读入口：** [`index_builder.py`](index_builder.py) → [`retrieval_server.py`](retrieval_server.py) → [`retrieval_request.py`](retrieval_request.py) → [`rerank_server.py`](rerank_server.py)

**自检：** 比较“召回更多候选”和“对已有候选重排”：两个操作在链条的哪个位置？

[上一级](../README.md) · [本实验入口](../../README.md) · [仓库学习地图](../../../README.md)
