# 从工作流看测试的层次（解题端快照）

CPU 单测、GPU 单测、文档构建和端到端训练属于不同作业。先读触发条件和执行目录，别把它们当成本地一键安装脚本。

**本地阅读入口：** [`cpu_unit_tests.yml`](cpu_unit_tests.yml) → [`gpu_unit_tests.yml`](gpu_unit_tests.yml) → [`e2e_dapo.yml`](e2e_dapo.yml)

**其他子目录：**

- [`disabled/`](disabled/README.md)：停用的 PRIME 端到端流程

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/.github/workflows/README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../../README.md)
