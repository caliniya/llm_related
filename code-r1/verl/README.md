# verl 源码地图：沿一个训练批次读框架

不要按字母顺序读这个包。先认出 DataProto 携带的张量与非张量元数据，再跟训练器看它如何经过采样、评分和参数更新。

**阅读入口：** [`protocol.py`](protocol.py) → [`trainer/`](trainer/README.md) → [`workers/`](workers/README.md) → [`utils/dataset/`](utils/dataset/README.md)

**自检：** 给一条带标准答案的题目画出经过的四个组件；题目字符串、生成 token、奖励张量各在哪一段第一次出现？

### 建议只追这一条链

1. [主入口](trainer/main_ppo.py)把配置变成角色；[RLHFDataset](utils/dataset/rl_dataset.py) 把一行数据整理为 prompt 和任务元信息。
2. [Ray trainer](trainer/ppo/ray_trainer.py) 把批次交给 [rollout](workers/rollout/README.md) 采样，再经[奖励接入](trainer/ppo/reward.py)打分。
3. [core_algos](trainer/ppo/core_algos.py) 根据配置得到优势；[actor](workers/actor/README.md) 使用回答的 log-prob 和优势更新参数。想先用小张量核对公式，看[CPU 算法用例](../tests/trainer/ppo/test_core_algos_on_cpu.py)。

**其他子目录：**

- [`experimental/`](experimental/README.md)：实验性的 Agent 采样驱动
- [`interactions/`](interactions/README.md)：交互反馈不同于工具执行
- [`model_merger/`](model_merger/README.md)：从分布式权重分片恢复可用模型
- [`models/`](models/README.md)：模型、后端和权重加载器如何配对
- [`single_controller/`](single_controller/README.md)：单控制器如何组织多个 worker
- [`third_party/`](third_party/README.md)：对第三方推理后端的窄适配层
- [`tools/`](tools/README.md)：工具 schema 与实际实现的边界
- [`utils/`](utils/README.md)：按训练管线而不是工具文件名查找
- [`version/`](version/README.md)：此快照的软件版本标记

[上一级](../README.md) · [仓库学习地图](../../README.md)
