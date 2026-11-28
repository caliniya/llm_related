# 到期前是否该提前存档

测试用例模拟剩余时间、步长和不同环境下的到期信息，检查 `should_save_ckpt_esi` 的决策，而非读写真实大模型。

**阅读入口：** [`test_esi_save_ckpt_on_cpu.py`](test_esi_save_ckpt_on_cpu.py)

**自检：** 系统没有提供到期时间，与剩余时间不足一次训练步时，预期决策有何差别？

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
