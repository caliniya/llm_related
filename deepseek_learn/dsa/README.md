# DSA：先教索引器选位置，再联合训练

1. [get_data.py](get_data.py) 用 tokenizer 筛较长的 SFT 样本，追加写入 `warmup_data.jsonl`；重复执行会追加，先检查文件与样本数。[dataset.py](dataset.py) 负责编码。
2. 在 [model.py](model.py) 对照 `Indexer` 与 `Qwen2Attention`：前者给候选历史位置打分，后者产生用来指导它的注意力信号。
3. [warmup_train.py](warmup_train.py) 冻结其他参数，让索引分布通过 KL 逼近注意力分布，保存 `step1_model`；[train.py](train.py) 读取它，在选中的 top-k 位置计算 KL，并与语言模型交叉熵相加。

**练习。** 在纸上画一行注意力分布，只保留最大的两个位置。去第二阶段的 `compute_loss` 找到 `gather` 和重新归一化：为什么保留部分位置后不能直接沿用整行的概率和？

准备本地 Qwen2.5、[原实验数据来源](https://www.modelscope.cn/datasets/deepctrl/deepctrl-sft-data)、PyTorch、Transformers 和训练设备。两阶段入口依次为 `python warmup_train.py`、`python train.py`；第二阶段默认恢复 checkpoint，首次运行要区分“载入第一阶段权重”和“恢复第二阶段优化器”。

[返回仓库学习地图](../../README.md)
