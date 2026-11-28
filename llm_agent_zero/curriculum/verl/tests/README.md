# 把测试当成可核对的接口示例（出题端快照）

从不依赖整次训练的协议、配置断言开始，再读 trainer 与 worker 的小范围测试；special_e2e 等目录需要的环境与普通单测不同。

**本地阅读入口：** [`test_protocol_on_cpu.py`](test_protocol_on_cpu.py) → [`trainer/`](trainer/README.md) → [`workers/`](workers/README.md) → [`special_e2e/`](special_e2e/README.md)

**其他子目录：**

- [`experimental/`](experimental/README.md)：实验性功能的回归样例
- [`interactions/`](interactions/README.md)：多轮反馈及注册表的测试
- [`models/`](models/README.md)：模型兼容与序列并行测试
- [`single_controller/`](single_controller/README.md)：控制器如何分派数据和合并结果
- [`special_distributed/`](special_distributed/README.md)：需要多 GPU 的独立单测
- [`special_npu/`](special_npu/README.md)：Ascend NPU 上的专用回归例子
- [`special_sanity/`](special_sanity/README.md)：文档、配置与仓库结构的静态检查
- [`special_standalone/`](special_standalone/README.md)：独立运行的内存缓冲区测试
- [`tools/`](tools/README.md)：工具基类的接口测试
- [`utils/`](utils/README.md)：工具层的数值和工程边界

[上一级](../README.md) · [共用讲解与自检](../../../../code-r1/tests/README.md) · [仓库学习地图](../../../../README.md)

---

# Tests layout

Each folder under tests/ corresponds to a test category for a sub-namespace in verl. For instance:
- `tests/trainer` for testing functionality related to `verl/trainer`
- `tests/models` for testing functionality related to `verl/models`
- ...

There are a few folders with `special_` prefix, created for special purposes:
- `special_distributed`: unit tests that must run with multiple GPUs
- `special_e2e`: end-to-end tests with training/generation scripts
- `special_npu`: tests for NPUs
- `special_sanity`: a suite of quick sanity tests
- `special_standalone`: a set of test that are designed to run in dedicated environments

Accelerators for tests 
- By default tests are run with GPU available, except for the ones under `special_npu`, and any test script whose name ends with `on_cpu.py`.
- For test scripts with `on_cpu.py` name suffix would be tested on CPU resources in linux environment.

# Workflow layout

All CI tests are configured by yaml files in `.github/workflows/`. Here's an overview of all test configs:
1. A list of always triggered CPU sanity tests: `check-pr-title.yml`, `secrets_scan.yml`, `check-pr-title,yml`, `pre-commit.yml`, `doc.yml`
2. Some heavy multi-GPU unit tests, such as `model.yml`, `vllm.yml`, `sgl.yml`
3. End-to-end tests: `e2e_*.yml`
4. Unit tests
  - `cpu_unit_tests.yml`, run pytest on all scripts with file name pattern `tests/**/test_*_on_cpu.py`
  - `gpu_unit_tests.yml`, run pytest on all scripts with file without the `on_cpu.py` suffix.
  - Since cpu/gpu unit tests by default runs all tests under `tests`, please make sure tests are manually excluded in them when
    - new workflow yaml is added to `.github/workflows`
    - new tests are added to workflow mentioned in 2.