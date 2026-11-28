# 将格式分和正确性分保持到训练器

[math.py](math.py) 中 `format_reward` 通过标签匹配给格式分，`correctness_reward` 抽取答案后还会询问裁判服务。`compute_score` 返回 `(总分, 格式分, 正确性分)`，调用方是 [GDPORewardManager](../verl/workers/reward_manager/gdpo.py)。普通只收一个标量的回调不能直接替代它。

**无服务练习。** 固定假裁判结论为“正确”，写出“标签齐全”与“标签缺失”两种情况的三元组；再看[训练器](../verl/trainer/ppo/ray_trainer.py)为何还需要分别保留后两列。注意当前正确性函数仅检查回复是否含“否”，其他文本也可能被当成“正确”；评测时要检查裁判原始输出。实际运行需配置自己的裁判服务，不要照搬脚本里的连接信息。

[返回仓库学习地图](../../../README.md)
