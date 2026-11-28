# 用规则奖励训练数学回答

[deepseek-r1解读.md](deepseek-r1解读.md) 是背景笔记；[deepseek_r1_train.py](deepseek_r1_train.py) 是较小的 TRL `GRPOTrainer` 实验，并非完整 R1 训练流程。先读 `process_data` 如何从中文 GSM8K 取题和答案，再读 `extract_answer` 和传给 trainer 的五项奖励：标记、软/硬格式、数字、正确性。

**练习。** 造两份回答：一份标签完整但数字错，另一份数字对却漏掉闭合标签。沿每个函数手工打分，并对照[奖励记录](deepseek_reward.png)。这能解释格式分上升为何不代表数学正确率上升。

**运行边界。** `python deepseek_r1_train.py` 前先配置 Qwen2.5、中文 GSM8K、CUDA、Transformers 与 TRL；默认同题采样 16 次，先检查显存与批大小。若想弄清 TRL 隐藏的步骤，读[手写 GRPO](../../grpo_from_scratch/README.md)。

[返回仓库学习地图](../../README.md)
