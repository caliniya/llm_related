# 需要多 GPU 的独立单测（出题端快照）

此处是多卡单元测试，不是完整 RL 训练。用 FSDP checkpoint 与张量容器的用例观察跨进程状态。

**本地阅读入口：** [`test_fsdp_ckpt.py`](test_fsdp_ckpt.py) → [`test_tensor_dict.py`](test_tensor_dict.py) → [`run_all.sh`](run_all.sh)

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/tests/special_distributed/README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../../README.md)

---

This folder is reserved for unit tests (instead of end-to-end tests) that require multiple GPUs.
