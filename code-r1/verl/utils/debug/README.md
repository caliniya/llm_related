# 观察性能与记录中间轨迹

这里提供调试期的性能辅助与 trajectory 跟踪。记录 rollout 有助定位数据流，但可能含有原始提示和输出，不要保存私密样本。

**阅读入口：** [`trajectory_tracker.py`](trajectory_tracker.py) → [`performance.py`](performance.py)

**自检：** 若一批回答在评分前就丢失，在哪一阶段记录哪个字段最有帮助？

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
