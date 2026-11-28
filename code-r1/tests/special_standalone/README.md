# 独立运行的内存缓冲区测试

此处的测试聚焦内存缓冲逻辑，运行与硬件前提见随附原说明；不需要用完整 RL 流程解释断言。

**阅读入口：** [`test_memory_buffers.py`](test_memory_buffers.py)

**自检：** 找一条关于缓冲区复用或尺寸的断言，并说明不满足它会影响何种张量操作。

[上一级](../README.md) · [本实验入口](../../README.md) · [仓库学习地图](../../../README.md)

---

The standalone test folder is reserved for tests that require dedicated environment (e.g. memory stress tests)
