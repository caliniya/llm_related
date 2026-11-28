# 训练、评估与生成的默认配置

先查通用 PPO 配置与算法数据类，再看 Megatron 或监督微调变体；命令行覆盖会改变实际值，不能只看默认 YAML。

**阅读入口：** [`ppo_trainer.yaml`](ppo_trainer.yaml) → [`algorithm.py`](algorithm.py) → [`ppo_megatron_trainer.yaml`](ppo_megatron_trainer.yaml) → [`sft_trainer.yaml`](sft_trainer.yaml)

**自检：** 模型路径、采样条数与优势估计分别属于哪组键？从配置追一个键到代码消费点。

本实验实际使用的 [grpo_trainer.yaml](grpo_trainer.yaml) 将代码任务 Parquet 和自定义评分器连接起来。绝对路径必须映射到自己的文件；不能把另一个实验同名的 YAML 当作替代。

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
