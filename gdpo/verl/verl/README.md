# verl 源码地图：沿一个训练批次读框架（GDPO快照）

不要按字母顺序读这个包。先认出 DataProto 携带的张量与非张量元数据，再跟训练器看它如何经过采样、评分和参数更新。

**本地阅读入口：** [`protocol.py`](protocol.py) → [`trainer/`](trainer/README.md) → [`workers/`](workers/README.md) → [`utils/dataset/`](utils/dataset/README.md)

**本实验差异：** 读[GDPORewardManager](workers/reward_manager/gdpo.py)与[训练器的分项优势](trainer/ppo/ray_trainer.py)，可看出为什么不能直接用另一个快照的标准 GRPO 入口。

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

[上一级](../README.md) · [共用讲解与自检](../../../code-r1/verl/README.md) · [仓库学习地图](../../../README.md)
