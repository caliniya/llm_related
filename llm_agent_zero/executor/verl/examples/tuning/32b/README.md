# 32B 规模的 GRPO 资源配置（解题端快照）

两份命令同时涉及训练后端、LoRA 与 GPU 类型；先画出并行分工再谈快慢。

**本地阅读入口：** [`qwen2-32b_grpo-lora_4_h100_fsdp_vllm.sh`](qwen2-32b_grpo-lora_4_h100_fsdp_vllm.sh) → [`qwen2_32B_grpo_8_h20_megatron_vllm.sh`](qwen2_32B_grpo_8_h20_megatron_vllm.sh)

[上一级](../README.md) · [共用讲解与自检](../../../../../../code-r1/examples/tuning/32b/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../../README.md)
