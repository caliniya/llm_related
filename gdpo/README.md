# GDPO：分开奖励再算优势，而不是先把奖励加起来

在[基础 GRPO](../grpo_from_scratch/README.md)里，不同奖励通常先合成一个分数。本实验把**格式**和**正确性**保留到优势计算阶段，让两条信号分别在同题候选之间作比较，再合并。

1. [数据准备](verl/data/data_process.ipynb) 把中文 GSM8K 转成训练与验证 Parquet；[reward_func/math.py](verl/reward_func/math.py) 返回总分、格式分和正确性分。正确性判断会调用外部裁判模型，不完全是本地字符串匹配。
2. [GDPORewardManager](verl/verl/workers/reward_manager/gdpo.py) 把三个分数写到每条回答的最后一个有效 token；[ray_trainer.py](verl/verl/trainer/ppo/ray_trainer.py) 的 `compute_advantage` 分别计算两项优势，求和并基于回答 mask 做 whitening。
3. [train_gdpo.sh](train_gdpo.sh) 把 `adv_estimator` 和 `reward_manager` 都设为 `gdpo`。它依赖[本目录的 verl](verl/README.md)，不能用其他实验的同名包替代。运行前应配置模型、裁判服务、数据、GPU、Hydra 路径及 Bash 环境。

**纸笔实验。** 给 A、B 两个回答分别打 `(格式=0.5, 正确=0)` 和 `(格式=0, 正确=1)`。先按总分排一次，再按每种奖励分别排：两种排序保留了哪些信息？不用启动分布式训练就能读懂这个区别。

[返回仓库学习地图](../README.md)
