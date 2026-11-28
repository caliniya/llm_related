# 工具层的数值和工程边界（解题端快照）

工具测试覆盖配置、文件系统、张量运算、序列长度平衡等。优先找与症状匹配的小用例，再启用带设备要求的测试。

**本地阅读入口：** [`test_torch_functional.py`](test_torch_functional.py) → [`test_seqlen_balancing.py`](test_seqlen_balancing.py) → [`dataset/`](dataset/README.md)

**其他子目录：**

- [`ckpt/`](ckpt/README.md)：到期前是否该提前存档
- [`megatron/`](megatron/README.md)：流水并行工具的回归场景
- [`reward_score/`](reward_score/README.md)：任务裁判与隔离执行的测试边界

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/tests/utils/README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../../README.md)
