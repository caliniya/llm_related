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

### 只用小说试跑预训练

选用公版或获准用于训练的小说，先留出一章不参与训练。将其余章节保存为 `.txt`，然后在仓库根目录用 PowerShell 运行：

```powershell
.\.venv\Scripts\python.exe .\train_llm_from_scratch\prepare_novels.py "D:\小说\用于训练" --pack
```

也可以直接传入一个或多个 `.txt` 路径。脚本按中文句号 `。` 切分，保留标点和末尾无句号的文本；不加 `--pack` 时默认每句一条，加上后把同一本小说的相邻句合并，能保留更多上下文。用本地分词器检查每条最多 512 token（含起止标记），超过上限的单句会再拆开。脚本不会删除正文中的目录或广告，最好先在 TXT 里清理。

默认生成本目录的 `novels_pretrain.jsonl`。这是每行一个 `{"text": "…"}` 的 JSONL，不是带方括号的 JSON 数组；脚本会打印样本数和不含填充的 token 数，已有输出不会覆盖（可用 `-o` 换名）。

生成后，从仓库根目录运行下面的 **20 步预训练试跑**。不用改 `train.py` 的原入口，也不用运行 SFT 或 DPO：

```powershell
.\.venv\Scripts\python.exe .\train_llm_from_scratch\train_novels.py
```

- [train_novels.py](train_novels.py) 的 `Config(...)` 设定模型形状：4 层、向量宽度 256、8 个查询头 / 4 个键值头、MLP 宽度 768。词表大小从已有分词器读取；`max_seq_len=512` 同时传给数据集，跟分段长度一致。改宽度和头数时，确保隐藏宽度是查询头数的倍数、查询头数是键值头数的倍数，且每头维度是偶数（RoPE 要求）。
- 同一文件的 `TrainingArguments(...)` 控制训练：每次送入 1 条样本，累积 1 批就更新一次权重，学习率 `2e-4`。可用 `--steps` 改更新次数，用 `--data` 指定其他同格式的 JSONL。
- 日志里的 `loss` 是预测下一个 token 的损失。试跑只验数据读取、权重更新和保存，不验续写质量。最终权重、模型配置和分词器保存在 `train_llm_from_scratch/runs/novels_smoke/`。重跑时用 `--output-dir .\train_llm_from_scratch\runs\novels_try2` 换个新目录，避免覆盖。

**数据量怎么选？** 十几条样本也可以先跑 20 步，验证读取数据、更新与保存。短跑完成后，想进一步比较续写，可先把语料加到约 50 万～200 万 token，再用保留章节的开头测试。这个范围是学习实验的起点，不保证从零训练的模型能流畅写小说。显存紧张时先把每卡批大小降到 `1` 或 `2`。

### 用训练好的模型续写

训练结束时终端会打印 `已保存模型：...`。保存目录中，`pytorch_model.bin` 是权重，`config.json` 是结构配置，`tokenizer.json` 等是配套分词器，`trainer_state.json` 记录训练步数和损失。只想测试续写时，不需要重新训练。

在仓库根目录执行，默认读取 `runs/novels_smoke` 下的模型：

```powershell
.\.venv\Scripts\python.exe .\train_llm_from_scratch\generate_novels.py --prompt "窗外的雨渐渐停了，"
```

如果训练时改了目录，例如 `--output-dir .\train_llm_from_scratch\runs\novels_try2`，续写时传同一个目录：

```powershell
.\.venv\Scripts\python.exe .\train_llm_from_scratch\generate_novels.py --model-dir .\train_llm_from_scratch\runs\novels_try2 --prompt "窗外的雨渐渐停了，" --max-new-tokens 40
```

[续写脚本](generate_novels.py) 会从同一个目录加载权重和分词器，CUDA 可用时用 GPU，否则用 CPU。输入小说的开头，而不是问题；只做了预训练的模型不是聊天助手。十几条样本跑 20 步的版本很可能输出重复或不连贯的文字。

### 数据、权重路径已确认后，再选启动方式

| 环境 | 预训练 | SFT（先准备上一步的输出） |
| --- | --- | --- |
| 普通 Python 入口 | `python train.py` | `python sft_train.py` |
| 单机两进程示例 | `torchrun --nproc_per_node=2 train.py` | `torchrun --nproc_per_node=2 sft_train.py` |

原实验也列出了 DeepSpeed 启动器；它不是运行本目录的前置条件。先让单进程成功处理一个小批次，再按自己的设备和训练配置选择并行方式。

[返回仓库学习地图](../README.md)
