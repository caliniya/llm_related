# 端到端作业与结果检查（出题端快照）

此处连起数据、训练或生成与结果断言。先看检查结果的代码，再选择最小场景；多数脚本要求特定设备和外部资源。

**本地阅读入口：** [`check_results.py`](check_results.py) → [`envs/`](envs/README.md) → [`ppo_trainer/`](ppo_trainer/README.md) → [`sft/`](sft/README.md)

**其他子目录：**

- [`generation/`](generation/README.md)：独立验证生成入口

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/tests/special_e2e/README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../../README.md)

---

This folder is reserved for end-to-end tests that typically require multiple GPUs.
