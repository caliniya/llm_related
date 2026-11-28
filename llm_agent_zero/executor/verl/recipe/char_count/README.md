# 用字符计数串起数据、SFT 和 GRPO（解题端快照）

这是奖励可核对的小任务：先读数据如何构造，再看评分函数，最后对照两个训练入口，适合用纸笔跟踪一条样本。

**本地阅读入口：** [`create_dataset.py`](create_dataset.py) → [`reward_function.py`](reward_function.py) → [`train_sft.sh`](train_sft.sh) → [`train_grpo.sh`](train_grpo.sh)

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/recipe/char_count/README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../../README.md)

---

# Char Count
## Introduction
Char count is a simple NLP task. We create it for beginners to grasp the idea of RLVR. The task can be trained using a tiny model (e.g., https://huggingface.co/HuggingFaceTB/SmolLM2-135M) on a consumer GPU with only 8GB.

## Problem formulation
The prompt is: "How many {char} are there in {word}?". In order for LLM to better answer this question, we create SFT dataset with intermediate steps. For example,

```text
Question: How many n are there in n-i-n-e?
Answer:
n = n
i != n
n = n
e != n
\boxed{2}
```

Note that
- We add a dash between each individual char to make the task easier because each individual char will be tokenized to the same token by most tokenizer.
- In the SFT dataset, we create a CoT by listing all the individual chars and whether it equals to the target. In the end, it outputs the final answer inside the box.
- The task can be verified.
- The word is not always meaningful. Each char is sampled uniformly from a to z. We make the total length and the answer uniformly distributed within a range.

## Scripts
To create the dataset, run
```bash
python3 create_dataset.py
```
We create a train set and a val set. Both of them are used of SFT and RL. You can specify the total number of data, min/max length and data path.

To run the SFT
```bash
bash train_sft.sh
```
We train SFT for 3 epochs. After 3 epochs, the validation score is around 0.12.

To run GRPO
```bash
bash train_grpo.sh
```
We train GRPO for 2 epochs. After 2 epochs, the validation score is around 0.36.
