# 前向与反向 KL 的图解

在[同词表蒸馏](../README.md)中，先把 `P` 固定为教师、`Q` 固定为学生，再读[前向公式](fkl_formula.png)与[对应图](fkl.png)，最后交换顺序看[反向公式](rkl_formula.png)与[对应图](rkl.png)。

**看图时要问：**求和中每一项是乘教师的概率还是学生的概率？把答案对照 [utils.py](../utils.py) 的 `compute_fkl`、`compute_rkl`。这些是解释方向的插图，不是训练输出或模型文件。

[返回仓库学习地图](../../README.md)
