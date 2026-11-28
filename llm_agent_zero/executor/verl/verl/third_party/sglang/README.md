# SGLang 并行状态的兼容代码（解题端快照）

这里提供模型并行组及 rank 的查询/初始化接口。读一个 tensor-parallel group 的读取过程就能看到它与生成模型本身的分界。

**本地阅读入口：** [`parallel_state.py`](parallel_state.py)

[上一级](../README.md) · [共用讲解与自检](../../../../../../code-r1/verl/third_party/sglang/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../../README.md)
