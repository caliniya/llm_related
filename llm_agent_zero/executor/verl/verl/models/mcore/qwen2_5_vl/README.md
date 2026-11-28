# mcore 中的 Qwen2.5-VL 视觉与语言组件（解题端快照）

这里同时有视觉编码、投影相关配置以及位置索引逻辑；从模型如何接收图文输入往下追，不要单看文本注意力。

**本地阅读入口：** [`model.py`](model.py) → [`vision_model.py`](vision_model.py) → [`vision_config.py`](vision_config.py) → [`rope_utils.py`](rope_utils.py)

[上一级](../readme.md) · [共用讲解与自检](../../../../../../../code-r1/verl/models/mcore/qwen2_5_vl/README.md) · [本实验入口](../../../../../README.md) · [仓库学习地图](../../../../../../../README.md)
