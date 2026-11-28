# RLOO：把自己排除在基线之外

`RLOO` 的参照物是同一个提示下**其余**回答的平均奖励，不是整批问题的均值。重点看 [train_rloo.py](train_rloo.py) 的 `MyRLOOTrainer.train`：先按 `rloo_k` 重复问题，计算带 KL 项的奖励，再 reshape 成组计算 `(组内总和 - 自己) / (k - 1)`。因此 `k` 必须大于 1。

- **输入：**[data_process.ipynb](data_process.ipynb) 将中文 GSM8K 的 `question_zh-cn` 和 `answer_only` 转为 `prompt`、`answer`，写出 `data_gsm8k/gsm8k_train.parquet`。训练入口默认却读 `./data`；要统一路径并提供原始数据。
- **运行：**准备脚本所用的 Qwen2.5、PyTorch、Transformers、TRL、Accelerate 及兼容设备后，在本目录执行 `python train_rloo.py`。先读 `DataCollator` 和 `correctness_reward`，再看批内归一化选项；它不是留一基线本身。
- **练习：**令同一题四个奖励为 `[0, 1, 1, 2]`。最高分回答的基线为 `2/3`，最低分回答的基线为 `4/3`。把这两数换进代码，再和 [GRPO](../grpo_from_scratch/README.md) 的均值、标准差比较。

[返回仓库学习地图](../README.md)
