# 流水并行工具的回归场景

这里验证 Megatron 流水分段相关逻辑，阅读时先标记 stage 与 rank，再看测试假设的模型划分。

**阅读入口：** [`test_pipeline_parallel.py`](test_pipeline_parallel.py)

**自检：** 哪个结果依赖流水级顺序，而不仅是本地张量形状？

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
