# 推理 worker 的功能与集成测试

区分 Hugging Face 单后端、SGLang 异步服务以及 vLLM 调度用例；工具配置和性能脚本另放。

**阅读入口：** [`test_hf_rollout.py`](test_hf_rollout.py) → [`test_async_sglang_server.py`](test_async_sglang_server.py) → [`rollout_vllm/`](rollout_vllm/README.md)

**自检：** 要验证序列输出的正确性、异步调度和吞吐，应不应该使用同一项测试？

**其他子目录：**

- [`perf/`](perf/README.md)：异步 vLLM 的性能测量
- [`resource/`](resource/README.md)：rollout 测试使用的资源文件

[上一级](../README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../README.md)
