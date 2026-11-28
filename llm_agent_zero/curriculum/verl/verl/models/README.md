# 模型、后端和权重加载器如何配对（出题端快照）

模型注册表选择对应实现，权重注册表挑选读写函数；Transformers、按模型写的 Megatron 层及通用 mcore 不是同一条路径。

**本地阅读入口：** [`registry.py`](registry.py) → [`weight_loader_registry.py`](weight_loader_registry.py) → [`transformers/`](transformers/README.md) → [`mcore/`](mcore/readme.md)

**其他子目录：**

- [`llama/`](llama/README.md)：Llama 的分布式模型适配入口
- [`qwen2/`](qwen2/README.md)：Qwen2 的分布式模型适配入口

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/verl/models/README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../../README.md)

---

# Models
Common modelzoo such as huggingface/transformers stuggles when using Pytorch native model parallelism. Following the design principle of vLLM, we keep a simple, parallelizable, highly-optimized with packed inputs in verl. 
## Adding a New Huggingface Model
### Step 1: Copy the model file from HF to verl
- Add a new file under verl/models/hf
- Copy ONLY the model file from huggingface/transformers/models to verl/models/hf

### Step 2: Modify the model file to use packed inputs
- Remove all the code related to inference (kv cache)
- Modify the inputs to include only
    - input_ids (total_nnz,)
    - cu_seqlens (total_nnz + 1,)
    - max_seqlen_in_batch: int
- Note that this requires using flash attention with causal mask.

### Step 2.5: Add tests
- Add a test to compare this version and the huggingface version
- Following the infrastructure and add tests to tests/models/hf

### Step 3: Add a function to apply tensor parallelism
- Please follow
    - https://pytorch.org/docs/stable/distributed.tensor.parallel.html
    - https://pytorch.org/tutorials/intermediate/TP_tutorial.html
- General comments
    - Tensor Parallelism in native Pytorch is NOT auto-parallelism. The way it works is to specify how model parameters and input/output reshards using configs. These configs are then registered as hooks to perform input/output resharding before/after model forward.

### Step 4: Add a function to apply data parallelism
- Please use FSDP2 APIs
- See demo here https://github.com/pytorch/torchtitan/blob/main/torchtitan/parallelisms/parallelize_llama.py#L413

### Step 5: Add a function to apply pipeline parallelism
- Comes in Pytorch 2.4
- Currently only in alpha in nightly version
- Check torchtitan for more details

