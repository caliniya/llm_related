# 14B 规模的 GRPO 资源配置

这里可对照 LoRA 配置与不同硬件的多卡 GRPO 脚本，不是单一变量的速度实验。

**阅读入口：** [`qwen2-14b_grpo-lora_2_h100_fsdp_vllm.sh`](qwen2-14b_grpo-lora_2_h100_fsdp_vllm.sh) → [`qwen2_14b_grpo_4_h800_fsdp_vllm.sh`](qwen2_14b_grpo_4_h800_fsdp_vllm.sh)

**自检：** 从该脚本记录每节点 GPU 数、rollout 并行度与每卡微批；这些是给定硬件的样例，不是机器最低要求。

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
