# 7B 规模的 GRPO 资源配置

目录同时给出单卡 LoRA 和多卡 FSDP 场景，参数更新方式与设备数是两个变量。

**阅读入口：** [`qwen2-7b_grpo-lora_1_h100_fsdp_vllm.sh`](qwen2-7b_grpo-lora_1_h100_fsdp_vllm.sh) → [`qwen2-7b_grpo_2_h800_fsdp_vllm.sh`](qwen2-7b_grpo_2_h800_fsdp_vllm.sh)

**自检：** 从该脚本记录每节点 GPU 数、rollout 并行度与每卡微批；这些是给定硬件的样例，不是机器最低要求。

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
