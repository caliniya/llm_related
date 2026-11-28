# Rollout：从 prompt 到可训练的回答批（出题端快照）

基类与 schemas 描述输入输出，HF、SGLang 和 vLLM 提供不同执行路径。调度和生成 token 是两层，先读最简单路径再看异步服务。

**本地阅读入口：** [`base.py`](base.py) → [`hf_rollout.py`](hf_rollout.py) → [`schemas.py`](schemas.py) → [`chat_scheduler.py`](chat_scheduler.py)

**其他子目录：**

- [`naive/`](naive/README.md)：便于跟踪的逐步生成实现
- [`sglang_rollout/`](sglang_rollout/README.md)：SGLang 的 rollout 与异步服务
- [`vllm_rollout/`](vllm_rollout/README.md)：vLLM 同步分布式与异步采样路径

[上一级](../README.md) · [共用讲解与自检](../../../../../../code-r1/verl/workers/rollout/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../../README.md)
