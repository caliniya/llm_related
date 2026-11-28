# PPO：一次采样如何变成两种更新？

[ppo_train.py](ppo_train.py) 将一次训练拆给四个角色：actor 生成回答，reference 提供固定的参照分布，reward model 给回答打分，critic 估计每个位置的价值。注意：裁剪策略比值中的 *old log-prob* 来自采样时的 actor，不是 reference 的 log-prob。

**按一次 rollout 来读：**

1. `PromptDataset` → `generate_samples`：从文件末尾内置的提示出发，区分完整序列、回答区间与 `action_mask`。
2. `generate_experiences` → `compute_rewards` → `get_advantages_and_returns`：把最终得分和 KL 惩罚放到序列上，再从后往前计算优势和回报。
3. `ExperienceBuffer` → `train_step`：`compute_policy_loss` 比较新旧策略，`compute_value_loss` 拟合回报；找出两次 `optimizer.step` 分别使用哪一个损失。配合[流程图](ppo.png)阅读。

**动手。** 给一条有两个有效回答 token、一个 padding 的样本画出掩码，在 `compute_rewards` 找到外部奖励落在哪个位置。读完可转到[不需要学习 critic 的 GRPO](../grpo_from_scratch/README.md)。

运行入口是 `python ppo_train.py`（本目录）。真实训练要准备脚本引用的 Qwen2.5 策略/分词器、DeBERTa 奖励模型及相应设备；仓库里的提示列表不是这些权重。四个角色也不等于四套独立权重：示例以 `Critic(actor_model.base_model)` 包装 actor 的骨干，两套优化器覆盖的参数有交集。读代码时可以先标出这个共享关系。

[返回仓库学习地图](../README.md)
