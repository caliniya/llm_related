# 手写 GRPO：用同题回答的相对表现训练

同一道题采样多个回答，把各奖励函数加权求和，再在**同一题的组内**减均值、除标准差。组内表现给出优势，不需要像 [PPO](../ppo_from_scratch/README.md) 那样另训 critic。

1. [reward_func.py](reward_func.py)：从 `extract_answer`、`correctness_reward` 看到数字和格式奖励。检查一个“格式正确但答案错误”的回答会拿到哪些分。
2. [train.py](train.py)：顺着 `GSM8KDataset` → `generate_samples` → `generate_experiences` → `compute_loss`。区分整条回答共享的优势和每个回答 token 的概率比；当前损失先按单条回答的有效 token 数取平均，再对回答取平均。
3. [test.py](test.py) 是向已有聊天服务发请求的例子，不是训练单元测试；[grpo_loss.png](grpo_loss.png) 是已有曲线，不是准确率基准。

**快速自检。** 假设一组四个回答的最终奖励是 `[0, 0, 1, 1]`，不用模型也能判断前两个优势为负、后两个为正。若四个都为 `1`，组内没有区分信号；去 [DAPO](../dapo_from_scratch/README.md) 看它如何处理这种组。

准备好本地 Qwen2.5、中文 GSM8K 数据、PyTorch/Transformers 后，入口为 `python train.py`；先改模型及数据路径、可见 GPU 编号和 `num_generations`。脚本把模型及分词器保存到 `output`。

### 用同一组数辨认几种基线

同一题的四个回答最终奖励为 `[0, 1, 1, 2]`，只关心最后一个回答，暂不考虑 KL 等额外项：

| 方法 | 对照物 | 最后一个回答发出的信号 |
| --- | --- | --- |
| 本目录的 GRPO | 四个回答的均值 `1` 与组内标准差 | 优势为正，大小为 `(2 - 1) / (组内标准差 + ε)` |
| [RLOO](../rloo/README.md) | **其余三个**回答的均值 `2/3` | 留一优势为 `4/3`，还未做可选的后续标准化 |
| [ReMax](../remax/README.md) | 同题的贪心回答，而非这组样本的平均 | 若贪心回答得 `1`，相对奖励为 `1`；仅靠这四个数不能知道贪心得分 |
| [GDPO](../gdpo/README.md) | 格式和正确性各自的同题候选 | 只保留这四个总分已不足以重建各分项优势 |

[返回仓库学习地图](../README.md)
