# 解题数据：一条题目从 JSON 变成训练行

[generated_questions.json](generated_questions.json) 的对象含 `question`、`answer`、`score`；[executor_train_data.parquet](executor_train_data.parquet) 是供 verl 使用的表格。上一级的[转换脚本](../filter_questions.py)给问题套入对话模板，答案放进 `reward_model.ground_truth`，并增加 `agent_name`、`raw_prompt` 等字段。

**不用 GPU 的练习。** 在本目录运行 `python -c "import json; x=json.load(open('generated_questions.json', encoding='utf-8')); print(len(x), sorted(x[0]))"`，再在转换代码里找 `score` 有没有用来筛掉行。注意[训练时的投票](../verl/verl/trainer/ppo/reward.py)不是直接读取这个 JSON 分数。现有文件足以检查字段，不必重新生成覆盖。

[返回仓库学习地图](../../../README.md)
