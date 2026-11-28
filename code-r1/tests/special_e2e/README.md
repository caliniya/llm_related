# 端到端作业与结果检查

此处连起数据、训练或生成与结果断言。先看检查结果的代码，再选择最小场景；多数脚本要求特定设备和外部资源。

**阅读入口：** [`check_results.py`](check_results.py) → [`envs/`](envs/README.md) → [`ppo_trainer/`](ppo_trainer/README.md) → [`sft/`](sft/README.md)

**自检：** 作业运行结束与通过质量断言是两层不同条件，哪个文件完成后者？

**其他子目录：**

- [`generation/`](generation/README.md)：独立验证生成入口

[上一级](../README.md) · [本实验入口](../../README.md) · [仓库学习地图](../../../README.md)

---

This folder is reserved for end-to-end tests that typically require multiple GPUs.
