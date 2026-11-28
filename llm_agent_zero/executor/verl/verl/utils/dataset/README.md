# RL、奖励模型和 SFT 是不同的数据契约（解题端快照）

RL 数据集准备 prompt 和任务元信息，SFT 还要给出目标标签，多轮处理尤其需区分不同说话者。采样器决定取哪些行，不等于编码一行数据。

**本地阅读入口：** [`rl_dataset.py`](rl_dataset.py) → [`sft_dataset.py`](sft_dataset.py) → [`multiturn_sft_dataset.py`](multiturn_sft_dataset.py) → [`sampler.py`](sampler.py)

[上一级](../README.md) · [共用讲解与自检](../../../../../../code-r1/verl/utils/dataset/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../../README.md)

---

# Dataset Format
## RLHF dataset
We combine all the data sources into a single parquet files. We directly organize the prompt into the chat format so that multi-turn chats can be easily incorporated. In the prompt, we may add instruction following texts to guide the model output the answers in a particular format so that we can extract the answers.

Math problems
```json
{
    "data_source": "openai/gsm8k",
    "prompt": [{"role": "user", "content": "Natalia sold clips to 48 of her friends in April, and then she sold half as many clips in May. How many clips did Natalia sell altogether in April and May? Let's think step by step and output the final answer after \"####\""}],
    "ability": "math",
    "reward_model": {
        "style": "rule",
        "ground_truth": ["72"]
    },
}
```
