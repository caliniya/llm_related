# 只在目标阶段、目标 rank 打开性能测量

配置、性能记录与 NVTX 标记分开；无标记实现能让未启用 profiling 的路径继续工作。先限定采样窗口，再看测量结果。

**阅读入口：** [`config.py`](config.py) → [`profile.py`](profile.py) → [`nvtx_profile.py`](nvtx_profile.py) → [`performance.py`](performance.py)

**自检：** 只看一个 rank 的耗时能否排除其他 rank 的等待？该从哪些配置限制或扩大观测范围？

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
