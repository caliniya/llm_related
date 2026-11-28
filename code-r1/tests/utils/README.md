# 工具层的数值和工程边界

工具测试覆盖配置、文件系统、张量运算、序列长度平衡等。优先找与症状匹配的小用例，再启用带设备要求的测试。

**阅读入口：** [`test_torch_functional.py`](test_torch_functional.py) → [`test_seqlen_balancing.py`](test_seqlen_balancing.py) → [`dataset/`](dataset/README.md)

**自检：** 同样的序列长度总和，用不同分批方式会不会改变负载分布？找相关断言。

**其他子目录：**

- [`ckpt/`](ckpt/README.md)：到期前是否该提前存档
- [`megatron/`](megatron/README.md)：流水并行工具的回归场景
- [`reward_score/`](reward_score/README.md)：任务裁判与隔离执行的测试边界

[上一级](../README.md) · [本实验入口](../../README.md) · [仓库学习地图](../../../README.md)
