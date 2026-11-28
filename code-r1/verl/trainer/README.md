# 训练器入口与角色装配

`main_ppo` 把 Hydra 配置、数据集、采样器和远程角色装配起来；真正的迭代循环在 ppo 子目录。SFT、单独生成和评估有各自入口。

**阅读入口：** [`main_ppo.py`](main_ppo.py) → [`ppo/`](ppo/README.md) → [`fsdp_sft_trainer.py`](fsdp_sft_trainer.py) → [`main_generation.py`](main_generation.py)

**自检：** 一次训练和一次纯生成分别从哪进入？哪一层决定训练需要哪些 worker？

**其他子目录：**

- [`config/`](config/README.md)：训练、评估与生成的默认配置

[上一级](../README.md) · [本实验入口](../../README.md) · [仓库学习地图](../../../README.md)
