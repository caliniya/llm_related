# 镜像分层：verl0.4-cu124-torch2.6-fa2.7.4（解题端快照）

基础 Dockerfile 固定公共环境；应用层在此之上增加相应推理或 Megatron 组件。目录名中的 CUDA、Torch 与 FlashAttention 是这套配方的组合。

**本地阅读入口：** [`Dockerfile.base`](Dockerfile.base) → [`Dockerfile.app.sglang.vllm.mcore0.12`](Dockerfile.app.sglang.vllm.mcore0.12) → [`Dockerfile.app.sglang.vllm.mcore0.13.preview`](Dockerfile.app.sglang.vllm.mcore0.13.preview)

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/docker/verl0.4-cu124-torch2.6-fa2.7.4/README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../../README.md)

---

# verl image with verl v0.4.x

## Important packages version

```txt
cuda==12.4
cudnn==9.8.0
torch==2.6.0
flash_attn=2.7.4
sglang==0.4.6.post5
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
    - `verlai/verl:base-verl0.4-cu124-cudnn9.8-torch2.6-fa2.7.4`
- App image:
    - `verlai/verl:app-verl0.4-sglang0.4.6.post5-vllm0.8.5-mcore0.12.1`: SGLang requires vLLM in 0.4.6.post5 version, vLLM can have some package conflicts with SGLang
    - `verlai/verl:app-verl0.4-vllm0.8.5-mcore0.12.1`
- Preview image:
    - `verlai/verl:app-verl0.4-sglang0.4.6.post5-vllm0.8.5-mcore0.13.0-preview`
    - `verlai/verl:app-verl0.4-vllm0.8.5-mcore0.13.0-preview`