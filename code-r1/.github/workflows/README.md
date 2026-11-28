# 从工作流看测试的层次

CPU 单测、GPU 单测、文档构建和端到端训练属于不同作业。先读触发条件和执行目录，别把它们当成本地一键安装脚本。

**阅读入口：** [`cpu_unit_tests.yml`](cpu_unit_tests.yml) → [`gpu_unit_tests.yml`](gpu_unit_tests.yml) → [`e2e_dapo.yml`](e2e_dapo.yml)

**自检：** 若只改了一个损失公式，哪个作业能先给出低成本反馈，哪个还要起训练进程？

**其他子目录：**

- [`disabled/`](disabled/README.md)：停用的 PRIME 端到端流程

[上一级](../README.md) · [本实验入口](../../README.md) · [仓库学习地图](../../../README.md)
