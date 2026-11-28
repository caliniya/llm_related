# 把检索结果插回下一轮生成（出题端快照）

启动例子将搜索作为多轮工具；本地检索服务另有实现。沿查询、返回文段和后续回答阅读，不要把检索器误认为生成模型。

**本地阅读入口：** [`run_qwen2.5-3b_instruct_search_multiturn.sh`](run_qwen2.5-3b_instruct_search_multiturn.sh) → [`local_dense_retriever/`](local_dense_retriever/README.md)

[上一级](../README.md) · [共用讲解与自检](../../../../../../code-r1/examples/sglang_multiturn/search_r1_like/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../../README.md)
