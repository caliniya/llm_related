# 70B 规模的 GRPO 资源配置

此分组还含 72B 的 LoRA 示例；用实际模型路径区分 70B/72B，而不是只看文件夹名。

**阅读入口：** [`qwen2-70b_grpo_32_h20_fsdp_vllm.sh`](qwen2-70b_grpo_32_h20_fsdp_vllm.sh) → [`qwen2-70b_grpo_32_h800_fsdp_vllm.sh`](qwen2-70b_grpo_32_h800_fsdp_vllm.sh) → [`qwen2-72b_grpo-lora_8_h100_fsdp_vllm.sh`](qwen2-72b_grpo-lora_8_h100_fsdp_vllm.sh)

**自检：** 从该脚本记录每节点 GPU 数、rollout 并行度与每卡微批；这些是给定硬件的样例，不是机器最低要求。

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
