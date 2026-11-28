# mcore 中的 Qwen2.5-VL 视觉与语言组件

这里同时有视觉编码、投影相关配置以及位置索引逻辑；从模型如何接收图文输入往下追，不要单看文本注意力。

**阅读入口：** [`model.py`](model.py) → [`vision_model.py`](vision_model.py) → [`vision_config.py`](vision_config.py) → [`rope_utils.py`](rope_utils.py)

**自检：** 一张图进入文本序列时，哪些字段决定视觉特征的位置和对应旋转位置索引？

[上一级](../readme.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../README.md)
