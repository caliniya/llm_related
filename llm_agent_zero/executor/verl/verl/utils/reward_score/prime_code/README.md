# PRIME 代码题评分的隔离边界（解题端快照）

这里的测试辅助和判定逻辑会处理待评代码。仅为学习请阅读接口和预期结果，或用已知通过/失败的固定结果，不要在宿主机执行生成内容。

**本地阅读入口：** [`__init__.py`](__init__.py) → [`utils.py`](utils.py) → [`testing_util.py`](testing_util.py)

[上一级](../README.md) · [共用讲解与自检](../../../../../../../code-r1/verl/utils/reward_score/prime_code/README.md) · [本实验入口](../../../../../README.md) · [仓库学习地图](../../../../../../../README.md)

---

## LiveCodeBench

### Introduction
[LiveCodeBench](https://github.com/LiveCodeBench/LiveCodeBench) provides holistic and contamination-free evaluation of coding capabilities of LLMs. Particularly, LiveCodeBench continuously collects new problems over time from contests across three competition platforms -- LeetCode, AtCoder, and CodeForces. 

### How to reproduce
Our evaluation is grounded on the version found in LiveCodeBench.
> **Installation**
```bash
# Make sure the CUDA version > 12.0.
pip install -r requirements.txt
pip install flash-attn --no-build-isolation
```

### Acknowleage
Thank you to the [LiveCodeBench](https://livecodebench.github.io/leaderboard.html) team for their contributions to the open-source community.