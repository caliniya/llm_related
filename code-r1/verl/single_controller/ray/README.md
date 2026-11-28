# Ray 后端的资源池与工作组

Ray 把通用分派接口接到 placement group 和远程 actor；Megatron 版本在此基础上处理进一步的并行拓扑。

**阅读入口：** [`base.py`](base.py) → [`megatron.py`](megatron.py)

**自检：** 同一训练角色的逻辑分组与它实际落在哪些设备上，分别由哪些对象描述？

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
