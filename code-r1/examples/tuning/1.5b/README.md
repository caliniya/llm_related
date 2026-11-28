# 1.5B 规模的 GRPO 资源配置

与 0.5b 在相近的单卡 LoRA 设置下比较，优先观察 prompt、response 和 batch 的约束。

**阅读入口：** [`qwen2-1.5b_grpo-lora_1_h100_fsdp_vllm.sh`](qwen2-1.5b_grpo-lora_1_h100_fsdp_vllm.sh)

**自检：** 从该脚本记录每节点 GPU 数、rollout 并行度与每卡微批；这些是给定硬件的样例，不是机器最低要求。

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
