# 模型兼容与序列并行测试

常规 Transformer 路径与 Ulysses 并行路径分开覆盖，比较输出前须确认输入分片、设备和模型配置。

**阅读入口：** [`test_transformer.py`](test_transformer.py) → [`test_transformers_ulysses.py`](test_transformers_ulysses.py)

**自检：** 并行版本要用什么参照来判断改动没有改变模型的数值行为？

[上一级](../README.md) · [本实验入口](../../README.md) · [仓库学习地图](../../../README.md)
