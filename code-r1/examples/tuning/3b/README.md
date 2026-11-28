# 3B 规模的 GRPO 资源配置

把这份单卡 LoRA 配置与 1.5b 的脚本对照，分清模型规模和每卡微批的作用。

**阅读入口：** [`qwen2-3b_grpo-lora_1_h100_fsdp_vllm.sh`](qwen2-3b_grpo-lora_1_h100_fsdp_vllm.sh)

**自检：** 从该脚本记录每节点 GPU 数、rollout 并行度与每卡微批；这些是给定硬件的样例，不是机器最低要求。

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
