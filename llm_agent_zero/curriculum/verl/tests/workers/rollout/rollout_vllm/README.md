# vLLM 调度与并行 rollout 回归（出题端快照）

SPMD 路径和聊天调度器分别测试；另有结合 FSDP 的运行例子。读断言前先分清模型状态来自哪里。

**本地阅读入口：** [`test_vllm_spmd.py`](test_vllm_spmd.py) → [`test_vllm_chat_scheduler.py`](test_vllm_chat_scheduler.py) → [`run_fsdp_vllm.py`](run_fsdp_vllm.py)

[上一级](../README.md) · [共用讲解与自检](../../../../../../../code-r1/tests/workers/rollout/rollout_vllm/README.md) · [本实验入口](../../../../../README.md) · [仓库学习地图](../../../../../../../README.md)
