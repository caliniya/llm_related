# 按任务定义“答得对不对”（出题端快照）

从 GSM8K 的答案抽取开始，对照数学判等、几何题和其他评分模块。任务裁判输出一个分数；它与如何将同题分数转为策略优势是两步。

**本地阅读入口：** [`gsm8k.py`](gsm8k.py) → [`math.py`](math.py) → [`geo3k.py`](geo3k.py) → [`__init__.py`](__init__.py)

**其他子目录：**

- [`prime_code/`](prime_code/README.md)：PRIME 代码题评分的隔离边界
- [`prime_math/`](prime_math/README.md)：PRIME 数学任务的答案比较
- [`sandbox_fusion/`](sandbox_fusion/README.md)：外部沙箱评测结果如何转为奖励

[上一级](../README.md) · [共用讲解与自检](../../../../../../code-r1/verl/utils/reward_score/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../../README.md)
