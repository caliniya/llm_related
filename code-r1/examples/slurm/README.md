# 在调度系统中组织 Ray 作业

这个 Slurm 作业示范如何在分配好的节点上协调 Ray；它假设已经有集群调度环境，不是 Windows 或普通单机的安装脚本。

**阅读入口：** [`ray_on_slurm.slurm`](ray_on_slurm.slurm)

**自检：** 找出资源申请与应用启动的分界，哪一段决定哪台机器是 head？

[上一级](../README.md) · [本实验入口](../../README.md) · [仓库学习地图](../../../README.md)
