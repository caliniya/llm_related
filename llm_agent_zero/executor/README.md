# 解题端：多数答案从哪里来？

1. [generate_questions.py](generate_questions.py) 使用出题模型采样，从文本提取题目和答案并写 JSON；[filter_questions.py](filter_questions.py) 实际上逐条组织 `prompt`、`reward_model`、`agent_name` 等字段，不要仅凭文件名假定它做了质量筛选。可以直接看[现有数据](data/README.md)。
2. [executor_reward.py](executor_reward.py) 的 `compute_score` 只是返回 `0.0` 的占位函数。真正的组内多数票在[本地 verl 的 compute_reward](verl/verl/trainer/ppo/reward.py)；在这里才能看清一次采样被给分的条件。
3. [run.sh](run.sh) 选择 [agent_python_trainer.yaml](verl/verl/trainer/config/agent_python_trainer.yaml)，使用[解题专用的 verl 快照](verl/README.md)，先写数据再训练，训练与验证默认使用同一份 Parquet。模型/GPU、工具隔离及参数路径均须另配，不要直接在宿主机执行候选代码。

**纸笔实验。** 同一题的答案为 `7, 7, 9`，且以多数票作为标签。找出得分的候选，再假设真实答案是 `9`，解释为什么需要独立评测。要看题目从哪儿来，返回[出题端](../curriculum/README.md)。

[返回仓库学习地图](../../README.md)
