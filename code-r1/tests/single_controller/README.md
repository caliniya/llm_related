# 控制器如何分派数据和合并结果

从装饰器及自动补齐的 CPU 用例入手，再读涉及 Ray、共置 worker 和跨进程传输的测试。

**阅读入口：** [`test_decorator_on_cpu.py`](test_decorator_on_cpu.py) → [`test_auto_padding_on_cpu.py`](test_auto_padding_on_cpu.py) → [`test_data_transfer.py`](test_data_transfer.py)

**自检：** 批大小不能整除 worker 数时，如何让调用成功又不把填充当成真实结果？

**其他子目录：**

- [`base/`](base/README.md)：分派装饰器的基础用例
- [`check_worker_alive/`](check_worker_alive/README.md)：检测 worker 存活的独立场景
- [`detached_worker/`](detached_worker/README.md)：脱离最初客户端的 worker 生命周期

[上一级](../README.md) · [本实验入口](../../README.md) · [仓库学习地图](../../../README.md)
