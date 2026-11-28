# 出题端：奖励什么样的数学题？

[generate_curriculum_train_data.py](generate_curriculum_train_data.py) 重复写入**要求出题的提示**，并不是在产生已有标准题库。[prompts.py](prompts.py) 定义角色与输出约定；[data](data/README.md) 里有已整理的 Parquet，无需先跑训练。

`curriculum_reward.py` 的 [`compute_score`](curriculum_reward.py) 抽取问题和拟定答案，把它们交给[解题评估服务](generate_server_with_tool.py)。最后的分数包括 `min(p, 1-p)` 难度项、封顶的工具使用奖励以及相似题的重复惩罚。**练习：**令解题成功比例 `p` 分别为 `0`、`0.5`、`1`，另外两项相同，哪道题获奖最高？

[run.sh](run.sh) 指向[这份框架快照](verl/README.md)，并重新生成训练数据。模型、本地 Hydra 目录、评估服务地址和隔离环境均需自行准备；训练和验证默认指向同一份数据，不能据此判断泛化。结果供[解题端](../executor/README.md)作为出题模型使用。

[返回仓库学习地图](../../README.md)
