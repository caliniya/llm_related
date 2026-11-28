# 任务裁判与隔离执行的测试边界

这些测试覆盖数学或代码任务的评分以及外部沙箱集成。只读断言时无需启动服务或执行测试载荷。

**阅读入口：** [`test_sandbox_on_cpu.py`](test_sandbox_on_cpu.py) → [`reward_score/`](reward_score/README.md)

**自检：** 指出一项能用固定返回值验证的评分约定；哪些场景还依赖隔离服务？

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
