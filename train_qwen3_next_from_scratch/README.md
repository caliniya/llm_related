# 混合解码层：何时保留 KV，何时更新递归状态？

这是 Qwen3-Next 风格的教学模型，不是下载官方大模型运行推理。先理解[稠密解码器](../train_llm_from_scratch/README.md)和 [MoE 路由](../train_moe_from_scratch/README.md)，再看这里替换了哪些层。

- [pretrain.py](pretrain.py)：从 `Config.softmax_attn_index` 和 `DecoderLayer` 入手。默认索引 `[3, 7]` 走常规注意力，其他层走 `GatedDeltaNet`。第二个独立选择是前馈层用 `MLP` 还是 `MoE`，不要把这两个选择混在一起。
- 同文件的 `DynamicCache` 同时列出 KV、卷积状态和递归状态；沿 `generate` 对照整段输入与逐 token 解码各更新哪一类状态。
- [dataset.py](dataset.py)、[tokenizer](tokenizer/README.md) → `python pretrain.py` → [sft_train.py](sft_train.py) → [test_moe.ipynb](test_moe.ipynb)。[moe_test.py](moe_test.py) 是脚本版推理入口；[预训练](pretrain.jpg)和 [SFT](sft.jpg) 两张图是已有实验记录。

**准备与验证。** 脚本读取未附带的 `pretrain.jsonl`、`sft_1024.jsonl`，微调与推理写死了作者的 `checkpoint-5000` 等路径，须改成自己的产物。即使不训练，也可以按层号列一张“注意力类型／缓存／前馈类型”表，检验自己是否能解释为什么第 3 层和第 4 层不能共用一种缓存形状。

### 数据、权重路径已确认后，再选启动方式

| 环境 | 预训练 | SFT（先准备上一步的输出） |
| --- | --- | --- |
| 普通 Python 入口 | `python pretrain.py` | `python sft_train.py` |
| 单机两进程示例 | `torchrun --nproc_per_node=2 pretrain.py` | `torchrun --nproc_per_node=2 sft_train.py` |

原实验也列出了 DeepSpeed 启动器；它不是运行本目录的前置条件。先让单进程成功处理一个小批次，再按自己的设备和训练配置选择并行方式。

[返回仓库学习地图](../README.md)
