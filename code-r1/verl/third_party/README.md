# 对第三方推理后端的窄适配层

这里不是完整的 SGLang 或 vLLM 源码，只放当前框架与这些后端交接所需的兼容逻辑；实际生成 worker 另在 workers/rollout。

**阅读入口：** [`sglang/`](sglang/README.md) → [`vllm/`](vllm/README.md)

**自检：** 找一项与版本或进程组有关的逻辑；它和“根据 logits 生成 token”是同一职责吗？

[上一级](../README.md) · [本实验入口](../../README.md) · [仓库学习地图](../../../README.md)
