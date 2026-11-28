# ReMax：用自己的贪心回答当基线

对同一个提示，策略既采样回答，也用 `do_sample=False` 再生成一份回答。两者经同一套评分逻辑后，采样回答是否优于贪心回答，比一个孤立的绝对分数更易解释。

1. [data_process.ipynb](data_process.ipynb) 把中文 GSM8K 转成含 `prompt`、`answer` 的 Parquet。它写到 `data_gsm8k/`，但训练脚本读取 `data`，二者须指向同一份数据。
2. [train_remax.py](train_remax.py) 的 `ReMaxTrainer.train` 同时构造采样和贪心配置；找出 `scores - baseline_scores`、KL 项，以及 `compute_returns` 如何把奖励放回回答 token。
3. 入口为 `python train_remax.py`；先配置本地模型、数据、TRL/Transformers/Accelerate 和训练设备。多生成一份基线回答也会消耗推理资源。

**自检。** 贪心得 1 分，两个采样分别得 1、0 分：忽略 KL 和裁剪时，它们的相对奖励分别是 `0`、`-1`。与 [RLOO](../rloo/README.md) 对照，解释为何只采一份随机回答时，ReMax 仍能得到一个基线。

[返回仓库学习地图](../README.md)
