# 从下一个 token 到偏好对齐

这个专题手写一个解码器，并让它依次学会续写、回答指令和偏好较好的回答。先学它再读 [MoE](../train_moe_from_scratch/README.md)：后者保留了很多相同的骨架。

| 顺序 | 看哪里 | 跟踪什么 |
| --- | --- | --- |
| 1. 编码 | [零基础：用「您好」理解分词](train_tokenizer_beginner.ipynb) → [原训练笔记](train_tokenizer.ipynb) → [附带的 tokenizer](tokenizer/README.md) | 同一句话如何变成 ID；不必重训词表才能学后续步骤 |
| 2. 准备标签 | [dataset.py](dataset.py) 的 `LLMDataset`、`SFTDataset`、`DPODataset` | 纯文本的 `X` 和 `Y` 错开一位；SFT 只监督回答；DPO 每条样本含偏好对 |
| 3. 学习续写 | [train.py](train.py) 的 `Attention` → `DecoderLayer` → `LLM` | 注意力的因果约束，以及 `ignore_index=0` 如何配合标签 |
| 4. 学习对话 | [sft_train.py](sft_train.py) → [dpo_train.py](dpo_train.py) | SFT 从 `saves/model` 读起；DPO 比较当前模型和参考模型对两种回答的相对偏好 |
| 5. 观察结果 | [交互测试](test_llm.ipynb)、[预训练日志](trainer_state_pretrain.json)、[SFT 日志](trainer_state_sft.json) | 同一个提示分别用续写和聊天模板测试；日志能用来画曲线，不能用于推理 |

**运行条件。** 从本目录使用 PyTorch 和 Transformers。脚本分别读取 `mobvoi_seq_monkey_general_open_corpus.jsonl`、`sft_data_zh.jsonl` 和偏好数据，完整数据与 checkpoint 不随本目录提供。原实验参考 [MiniMind 数据项目](https://github.com/jingyaogong/minimind) 和[数据截图](screenshot-20241207-093824.png)。先匹配字段，再运行 `python train.py`、`python sft_train.py`；可选的 `python dpo_train.py` 还需改其中的绝对路径。还可以翻阅[逐格建模笔记](train.ipynb)，与脚本版前向传播对照。

**无 GPU 练习。** 用纸写出 `[起始, 甲, 乙, 结束, 0]` 的 `X`、`Y`；在 `LLM.forward` 找到最后一个 `0` 为什么不计入损失。若想看真实数据，隔壁带有 [MoE 预训练样本](../train_moe_from_scratch/train.jsonl)。

### 数据、权重路径已确认后，再选启动方式

| 环境 | 预训练 | SFT（先准备上一步的输出） |
| --- | --- | --- |
| 普通 Python 入口 | `python train.py` | `python sft_train.py` |
| 单机两进程示例 | `torchrun --nproc_per_node=2 train.py` | `torchrun --nproc_per_node=2 sft_train.py` |

原实验也列出了 DeepSpeed 启动器；它不是运行本目录的前置条件。先让单进程成功处理一个小批次，再按自己的设备和训练配置选择并行方式。

[返回仓库学习地图](../README.md)
