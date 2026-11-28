# 按训练管线而不是工具文件名查找（出题端快照）

这里汇集张量操作、设备工具、数据读取、任务评分与存档。最适合沿调用方进来：缺字段查数据集，回报异常查评分，恢复失败查 checkpoint。

**本地阅读入口：** [`dataset/`](dataset/README.md) → [`reward_score/`](reward_score/README.md) → [`torch_functional.py`](torch_functional.py) → [`checkpoint/`](checkpoint/README.md)

**其他子目录：**

- [`debug/`](debug/README.md)：观察性能与记录中间轨迹
- [`experimental/`](experimental/README.md)：PPO 融合张量操作的实验实现
- [`kernel/`](kernel/README.md)：线性投影与熵计算的底层内核
- [`logger/`](logger/README.md)：带 rank 的输出与聚合日志
- [`megatron/`](megatron/README.md)：Megatron 并行、优化器与存档辅助
- [`metric/`](metric/README.md)：将多条观测归约成可记录的指标
- [`profiler/`](profiler/README.md)：只在目标阶段、目标 rank 打开性能测量
- [`rendezvous/`](rendezvous/README.md)：Ray worker 如何会合并建立通信

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/verl/utils/README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../../README.md)
