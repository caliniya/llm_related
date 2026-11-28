# 训练、评估与生成的默认配置（GDPO快照）

先查通用 PPO 配置与算法数据类，再看 Megatron 或监督微调变体；命令行覆盖会改变实际值，不能只看默认 YAML。

**本地阅读入口：** [`ppo_trainer.yaml`](ppo_trainer.yaml) → [`algorithm.py`](algorithm.py) → [`ppo_megatron_trainer.yaml`](ppo_megatron_trainer.yaml) → [`sft_trainer.yaml`](sft_trainer.yaml)

**本实验差异：** [上级启动脚本](../../../../train_gdpo.sh) 覆盖的是 `ppo_trainer.yaml`，并同时选择 `adv_estimator=gdpo`、`reward_manager=gdpo`；此处没有 Code-R1 的 `grpo_trainer.yaml`。

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/verl/trainer/config/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../README.md)
