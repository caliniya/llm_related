# 线性投影与熵计算的底层内核

这里是实现数值计算的低层路径，包括线性交叉熵封装及 Triton 内核。读函数形状和 reduction 方式后，再看如何减少中间张量。

**阅读入口：** [`linear_cross_entropy.py`](linear_cross_entropy.py) → [`kernels.py`](kernels.py)

**自检：** 融合计算应保留哪些输出与梯度？对照未融合版本时应固定哪一种 reduction？

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
