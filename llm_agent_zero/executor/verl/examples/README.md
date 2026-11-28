# 从示例参数反查框架（解题端快照）

先找数据准备，再选一个 GRPO 或 PPO 启动示例；脚本主要展示参数组合，算法本体不在这里。多轮、调度器和调优示例可以按需跳读。

**本地阅读入口：** [`data_preprocess/`](data_preprocess/README.md) → [`grpo_trainer/`](grpo_trainer/README.md) → [`ppo_trainer/`](ppo_trainer/README.md)

**其他子目录：**

- [`generation/`](generation/README.md)：只生成样本的启动示例
- [`gpg_trainer/`](gpg_trainer/README.md)：GPG 的参数与并行实现示例
- [`ray/`](ray/README.md)：把本地方法调用变成远程 worker 调用
- [`reinforce_plus_plus_trainer/`](reinforce_plus_plus_trainer/README.md)：REINFORCE++ 有无组内基线的脚本对照
- [`remax_trainer/`](remax_trainer/README.md)：ReMax 在不同模型规模下的配置
- [`rloo_trainer/`](rloo_trainer/README.md)：将留一基线落实为同题采样数
- [`sft/`](sft/README.md)：两类监督微调示例
- [`sglang_multiturn/`](sglang_multiturn/README.md)：SGLang 的多轮采样示例
- [`slurm/`](slurm/README.md)：在调度系统中组织 Ray 作业
- [`split_placement/`](split_placement/README.md)：拆开放置不同训练角色
- [`tuning/`](tuning/README.md)：按模型规模读性能配方

[上一级](../README.md) · [共用讲解与自检](../../../../code-r1/examples/README.md) · [仓库学习地图](../../../../README.md)
