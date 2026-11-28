# verl 文档源码入口（出题端快照）

本目录是 Sphinx 文档源。先用目录树找到最小训练示例，再追到数据、奖励、worker 文档；不要先从编译网站开始。

**本地阅读入口：** [`index.rst`](index.rst) → [`start/`](start/README.md) → [`preparation/`](preparation/README.md) → [`workers/`](workers/README.md)

**其他子目录：**

- [`_static/`](_static/README.md)：文档展示资源
- [`advance/`](advance/README.md)：扩展接口与训练状态
- [`algo/`](algo/README.md)：从基线比较不同强化学习目标
- [`amd_tutorial/`](amd_tutorial/README.md)：AMD 平台上的构建与推理说明
- [`api/`](api/README.md)：按组件查接口
- [`ascend_tutorial/`](ascend_tutorial/README.md)：Ascend 环境的快速入口
- [`examples/`](examples/README.md)：用例子连接配置与运行流程
- [`faq/`](faq/README.md)：按症状回查常见问题
- [`perf/`](perf/README.md)：弄清性能瓶颈而不是只改 batch size
- [`sglang_multiturn/`](sglang_multiturn/README.md)：多轮生成中的交互与工具

[上一级](../README.md) · [共用讲解与自检](../../../../code-r1/docs/README.md) · [仓库学习地图](../../../../README.md)

Last updated: 2026-11-28（中文导读）

---

# verl documentations

## Build the docs

```bash
# If you want to view auto-generated API docstring, please make sure verl is available in python path. For instance, install verl via:
# pip install .. -e[test]

# Install dependencies needed for building docs.
pip install -r requirements-docs.txt

# Build the docs.
make clean
make html
```

## Open the docs with your browser

```bash
python -m http.server -d _build/html/
```
Launch your browser and navigate to http://localhost:8000 to view the documentation. Alternatively you could drag the file `_build/html/index.html` to your local browser and view directly.
