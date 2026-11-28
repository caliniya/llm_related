# Llama 的分片权重读写（解题端快照）

沿 loader 和 saver 对照层号与参数名的映射；带 depracated 的文件是并列的旧实现，不应在不了解格式时替代现用加载器。

**本地阅读入口：** [`llama_loader.py`](llama_loader.py) → [`llama_saver.py`](llama_saver.py)

[上一级](../README.md) · [共用讲解与自检](../../../../../../../../code-r1/verl/models/llama/megatron/checkpoint_utils/README.md) · [本实验入口](../../../../../../README.md) · [仓库学习地图](../../../../../../../../README.md)
