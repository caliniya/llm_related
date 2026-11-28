# DAPO：在 GRPO 上改了哪几行？

先看[手写 GRPO](../grpo_from_scratch/README.md)，再并排打开两个目录的 `train.py`。本目录沿用 `GRPOTrainer` 类名，重点在实现差异，不要只凭类名或论文名称推断它启用了哪些机制。

| 在 [train.py](train.py) 找哪里 | 本实现做什么 |
| --- | --- |
| `generate_experiences` 中的 `nonzero_num` | 全组优势都为零时跳过该组；它不会因为答对了很多次就产生策略差异 |
| `compute_loss` 中的 `clip_eps_low` / `clip_eps_high` | 分开控制概率比的下界和上界，而不是只用一个对称阈值 |
| 对 `action_mask` 的两次求和 | 先按同一题的全部有效回答 token 作分母，再对题取平均；不是先给每个回答同样的权重 |

[reward_func.py](reward_func.py) 定义数学答案和格式评分；[DAPO 曲线](dapo_loss.png)与 [GRPO 曲线](grpo_loss.png)是原实验的记录，不是控制变量实验。`python train.py` 需要本地 Qwen2.5、中文 GSM8K、合适的 GPU 编号和训练依赖；[test.py](test.py) 依赖另外部署的模型服务。

**练习。** 造一题，两个回答分别有 2 和 8 个有效 token。若两条回答的逐 token 损失分别恒为 1、0，GRPO 的“按回答平均”得到 `0.5`；本目录的组内 token 平均得到 `0.2`。用这组数核对损失的分母。

[返回仓库学习地图](../README.md)
