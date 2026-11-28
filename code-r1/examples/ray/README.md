# 把本地方法调用变成远程 worker 调用

notebook 从简单的远程计数器开始，随后引入资源池、worker group 与跨 rank 的数据分派。后半段有设备要求，不要默认整本可在 CPU 上运行。

**阅读入口：** [`tutorial.ipynb`](tutorial.ipynb)

**自检：** 同一个参数传给所有 worker 和将列表按 rank 分发，在返回值上有什么区别？

[上一级](../README.md) · [本实验入口](../../README.md) · [仓库学习地图](../../../README.md)
