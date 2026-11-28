# 几何题中的多模态、多轮配置

把 Geo3K 脚本与同级的纯文本 GSM8K 对照，再看单份配置和多 GPU 例子的差别。

**阅读入口：** [`run_qwen2.5-3b_geo3k_multiturn.sh`](run_qwen2.5-3b_geo3k_multiturn.sh) → [`run_qwen2.5-3b_geo3k_multiturn_4xgpu.sh`](run_qwen2.5-3b_geo3k_multiturn_4xgpu.sh)

**自检：** 哪些配置因输入含图而改变，哪些只因设备数量变化？

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
