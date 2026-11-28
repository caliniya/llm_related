# 跨分词器蒸馏：先把位置和词表对齐

Qwen 学生和 GLM 教师可以把同一段文本切成不同数量的 token；即使某个 ID 数字相同，所代表的文本也未必相同。因此不能截短两个 logits 张量就逐位置计算普通 KL。

1. [example.json](example.json) 提供 `prompt`、`answer` 样本；[dataset.py](dataset.py) 和 [train.py](train.py) 的 `KGTrainer` 将提示、回答分别送入两种 tokenizer。
2. 在 `ULDLoss` 中顺着 `get_alignment_groups_from_ids` → `merge_prob_with_alignment_groups` 阅读：先把对应同一段回答的位置组成组，再合并组内概率。
3. `init_vocab_mapping` 与 `compute_hybrid_uld_loss` 处理词表维度：匹配部分按映射计算 KL，未匹配部分排序、补齐再比较 L1。源码里注释掉的“全部排序”是另一条方案，不是当前默认。

**动手。** 用“今天下雨”举例，假设教师切成两个片段、学生切成三个，画出两侧要合并的范围。再用本目录样例检查自己准备的 tokenizer，而不是先载入两个大模型。真实训练同时需要师生权重、PEFT、PyTorch/Transformers 和 GPU；下面是原实验记录的启动方式与依赖版本，不是全仓统一依赖。

---

## 训练
### 直接运行
python train.py
### torchrun
torchrun --nproc_per_node=2 train.py
## 部分python包的版本
- transformers==4.45.2
- torch==2.6.0
- torchaudio==2.6.0
- torchvision==0.21.0
- tokenizers==0.20.3

[返回仓库学习地图](../README.md)
