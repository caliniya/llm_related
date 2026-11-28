# SGLang 并行状态的兼容代码

这里提供模型并行组及 rank 的查询/初始化接口。读一个 tensor-parallel group 的读取过程就能看到它与生成模型本身的分界。

**阅读入口：** [`parallel_state.py`](parallel_state.py)

**自检：** 从全局 rank 获取局部并行 rank 时，为什么先需要一个初始化好的通信组？

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
