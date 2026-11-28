---
orphan: true
---

# 训练控制器与后端 worker 的分工

先读 Ray trainer 的调度角色，再在 FSDP、Megatron 和 SGLang 文档中选当前分支。

**阅读入口：** [`ray_trainer.rst`](ray_trainer.rst) → [`fsdp_workers.rst`](fsdp_workers.rst) → [`megatron_workers.rst`](megatron_workers.rst) → [`sglang_worker.rst`](sglang_worker.rst)

**自检：** 谁决定何时采样，谁真正执行一次训练或推理计算？

[上一级](../README.md) · [本实验入口](../../README.md) · [仓库学习地图](../../../README.md)

Last updated: 2026-11-28（中文导读）
