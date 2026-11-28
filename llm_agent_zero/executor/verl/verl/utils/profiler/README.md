# 只在目标阶段、目标 rank 打开性能测量（解题端快照）

配置、性能记录与 NVTX 标记分开；无标记实现能让未启用 profiling 的路径继续工作。先限定采样窗口，再看测量结果。

**本地阅读入口：** [`config.py`](config.py) → [`profile.py`](profile.py) → [`nvtx_profile.py`](nvtx_profile.py) → [`performance.py`](performance.py)

[上一级](../README.md) · [共用讲解与自检](../../../../../../code-r1/verl/utils/profiler/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../../README.md)
