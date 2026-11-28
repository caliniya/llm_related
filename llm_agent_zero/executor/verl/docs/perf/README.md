---
orphan: true
---

# 弄清性能瓶颈而不是只改 batch size（解题端快照）

调优说明、设备设置和 Nsight 分析分开记录。先判断时间花在采样、训练还是阶段切换，再选择测量方式。

**本地阅读入口：** [`perf_tuning.rst`](perf_tuning.rst) → [`device_tuning.rst`](device_tuning.rst) → [`nsight_profiling.md`](nsight_profiling.md)

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/docs/perf/README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../../README.md)

Last updated: 2026-11-28（中文导读）
