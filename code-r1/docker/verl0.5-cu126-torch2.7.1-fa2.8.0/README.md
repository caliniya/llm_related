# 镜像分层：verl0.5-cu126-torch2.7.1-fa2.8.0

基础 Dockerfile 固定公共环境；应用层在此之上增加相应推理或 Megatron 组件。目录名中的 CUDA、Torch 与 FlashAttention 是这套配方的组合。

**阅读入口：** [`Dockerfile.base`](Dockerfile.base) → [`Dockerfile.app.sglang.mcore0.12`](Dockerfile.app.sglang.mcore0.12) → [`Dockerfile.app.sglang.mcore0.13.preview`](Dockerfile.app.sglang.mcore0.13.preview)

**自检：** 在应用层定位基础镜像引用，再读后端特有的安装步骤；这个组合能否直接与其他目录的基础层互换？

[上一级](../README.md) · [本实验入口](../../README.md) · [仓库学习地图](../../../README.md)

---

# verl image with verl v0.5

## Important packages version

```txt
cuda==12.6
cudnn==9.8.0
torch==2.7.1
flash_attn=2.8.0    ##
sglang==0.4.8
vllm==0.8.5.post1
vidia-cudnn-cu12==9.8.0.87
transformer_engine==2.3
megatron.core==core_v0.12.1
# Preview
transformer_engine==2.5
megatron.core==core_r0.13.0
```

## Target

- Base image:
    - `verlai/verl:base-verl0.5-cu126-cudnn9.8-torch2.7.1-fa2.8.0`: We offer a base image with flash infer 0.2.6.post1 built in
- App image:
    - `verlai/verl:app-verl0.5-sglang0.4.8-mcore0.12.1`
    - `verlai/verl:app-verl0.5-sglang0.4.8-mcore0.13.0-preview`
- vllm temporarily not support latest version