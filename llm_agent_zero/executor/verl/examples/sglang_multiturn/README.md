# SGLang 的多轮采样示例（解题端快照）

先对照普通 GSM8K 和带 interaction 的命令，再查 config 目录。理解一条消息如何回到下一轮，比同时开启多个工具更重要。

**本地阅读入口：** [`run_qwen2.5-3b_gsm8k_multiturn.sh`](run_qwen2.5-3b_gsm8k_multiturn.sh) → [`config/`](config/README.md) → [`geo3k/`](geo3k/README.md) → [`search_r1_like/`](search_r1_like/README.md)

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/examples/sglang_multiturn/README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../../README.md)

---

# Multi-Turn Rollout Example (GSM8K)

This example demonstrates how to perform **multi-turn rollout** using SGLang with a tool-calling capable model (e.g., Qwen2.5-3B) on the GSM8K dataset.

## Usage

### Step 1: Download GSM8K Dataset

```bash
cd examples/data_preprocess
python3 gsm8k_multiturn_w_tool.py
```

This will download and preprocess the GSM8K dataset into ~/data/gsm8k/.

### Step 2: Run Multi-Turn Rollout

If you have 8 GPUs
Use the standard 8-GPU script:

```bash
cd your_verl_root_dir
bash examples/sglang_multiturn/run_qwen2.5-3b_gsm8k_multiturn.sh
```

If you have only 4 GPUs
Use the fallback 4-GPU script:

```bash
cd your_verl_root_dir
bash examples/sglang_multiturn/run_qwen2.5-3b_gsm8k_multiturn_4xgpu.sh 
```

## Notes

- The rollout supports multi-turn conversations with tool-calling capabilities.
- Current tools are used for GSM8K answer evaluation.
- Future versions may extend to search and code interpreter tools.
