# 模型兼容与序列并行测试（解题端快照）

常规 Transformer 路径与 Ulysses 并行路径分开覆盖，比较输出前须确认输入分片、设备和模型配置。

**本地阅读入口：** [`test_transformer.py`](test_transformer.py) → [`test_transformers_ulysses.py`](test_transformers_ulysses.py)

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/tests/models/README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../../README.md)
