# 验证监督微调与序列并行的一致性

一个脚本组织 SFT 作业，另一个测试比较 SP 情况下的损失。理解容差比单看运行完成提示更有用。

**阅读入口：** [`run_sft.sh`](run_sft.sh) → [`test_sp_loss_match.py`](test_sp_loss_match.py)

**自检：** 如果训练能够结束但 loss 不一致，该优先检查标签掩码还是奖励模型？

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
