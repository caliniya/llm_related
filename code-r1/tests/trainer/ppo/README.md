# 用小张量检查策略算法和指标

核心算法和指标统计分成两个测试文件。先根据测试构造的张量手算，再对照断言；不必为理解这些公式下载模型。

**阅读入口：** [`test_core_algos_on_cpu.py`](test_core_algos_on_cpu.py) → [`test_metric_utils_on_cpu.py`](test_metric_utils_on_cpu.py)

**自检：** 改变掩码中的一个位置，预测它会影响损失还是只影响统计量，再在测试中确认。

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
