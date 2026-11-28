# 镜像分层：verl0.5-preview-cu128-torch2.7.1-fa2.8.0（出题端快照）

基础 Dockerfile 固定公共环境；应用层在此之上增加相应推理或 Megatron 组件。目录名中的 CUDA、Torch 与 FlashAttention 是这套配方的组合。

**本地阅读入口：** [`Dockerfile.base`](Dockerfile.base) → [`Dockerfile.app.sglang.megatron`](Dockerfile.app.sglang.megatron)

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/docker/verl0.5-preview-cu128-torch2.7.1-fa2.8.0/README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../../README.md)

---

# verl image with verl v0.5

## Important packages version

```txt
cuda==12.8
cudnn==9.8.0
torch==2.7.1
flash_attn=2.8.0    ##
sglang==0.4.8
transformer_engine==2.5
megatron.core==core_r0.13.0
vidia-cudnn-cu12==9.8.0.87
```

## Target

- Base image:
    - `verlai/verl:base-verl0.5-preview-cu128-cudnn9.8-torch2.7.1-fa2.8.0`: We offer a base image with flash infer 0.2.6.post1 built in
- App image:
    - `verlai/verl:app-verl0.5-preview-sglang0.4.8-mcore0.13.0-preview`
- vllm temporarily not support latest version

## !!!Notice!!!

- pyext is lack of maintainace and cannot work with python 3.12, consider using replacement and deprecating this package.