# Llama 的分片权重读写

沿 loader 和 saver 对照层号与参数名的映射；带 depracated 的文件是并列的旧实现，不应在不了解格式时替代现用加载器。

**阅读入口：** [`llama_loader.py`](llama_loader.py) → [`llama_saver.py`](llama_saver.py)

**自检：** 读写两个方向对同一层是否采用相反映射？如果只保存一个 rank 会缺什么？

[上一级](../README.md) · [本实验入口](../../../../../README.md) · [仓库学习地图](../../../../../../README.md)
