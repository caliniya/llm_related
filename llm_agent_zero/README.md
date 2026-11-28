# Agent Zero：把“学出题”和“学解题”拆成两个任务

这里的两个策略通过数据相连，而不是一个 `main.py` 训练到底。出题端尝试产生既不太容易也不太难的数学题；解题端从生成题目构造训练样本，在同题多次回答中产生反馈。

| 先看谁 | 输入 → 输出 | 本地入口 |
| --- | --- | --- |
| 出题策略 | 出题提示 → 题目和拟定答案 → 解题服务反馈 → 出题奖励 | [curriculum 导读](curriculum/README.md)、[curriculum_reward.py](curriculum/curriculum_reward.py) |
| 解题策略 | 生成题目 → 整理成 Parquet → 候选解答 → 组内投票 | [executor 导读](executor/README.md)、[实际投票实现](executor/verl/verl/trainer/ppo/reward.py) |

**离线入口。** 打开[已有题目 JSON](executor/data/generated_questions.json)，挑一题，在[转换脚本](executor/filter_questions.py)里找出问题如何进入 `prompt`、答案如何进入 `reward_model`。注意：有标准答案字段，不等于训练中的每个奖励都用它裁判；多数一致也不等于客观正确。

**复现边界。** 两端各带一份改过的 verl 和各自的 `run.sh`。不要在同一环境里交叉导入；脚本含绝对路径、批量生成与覆盖已有产物的步骤。真实训练还涉及 GPU 和工具服务。先读随附数据及奖励即可，不要在本机直接执行模型生成的代码。

[返回仓库学习地图](../README.md)
