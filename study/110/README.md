# study/110：从零训练一个中文小模型

这是独立的实验目录。不从 `train_llm_from_scratch` 导入模型或数据类；旧实验、权重和小说 TXT 不必移动。下面命令复用仓库根目录的 `.venv`。

| 文件 / 目录 | 职责 |
| --- | --- |
| [config.toml](config.toml) | 数据路径、分词器、模型结构、训练步数和批大小 |
| [process/prepare_novels.py](process/prepare_novels.py) | TXT 分句、按 token 上限合并为预训练 JSONL |
| [settings.py](settings.py)、[dataset.py](dataset.py) | 共用分词规则；按文件行偏移读训练数据，生成错位一位的标签 |
| [model.py](model.py)、[train.py](train.py) | 稠密 Transformer；从随机权重开始训练 |
| [generate.py](generate.py) | 从保存目录加载模型和配套分词器，续写给定开头 |
| [tokenizer/](tokenizer/README.md)、[data/](data/README.md)、`runs/` | 默认分词器、本地语料和输出；大语料及训练产物不进 Git |

## 一次跑通：转换 → 训练 → 续写

从**仓库根目录**的 PowerShell 执行：

```powershell
cd .\study\110
$py = "..\..\.venv\Scripts\python.exe"

# 如果 data/novels_pretrain.jsonl 已经生成，跳过这条。源 TXT 保持在旧目录也可以。
& $py .\process\prepare_novels.py ..\..\train_llm_from_scratch\data --pack

& $py .\train.py
& $py .\generate.py --prompt "窗外的雨渐渐停了，" --max-new-tokens 40
```

默认训练 **20 步**，最后将 `model.safetensors`、`config.json`、分词器和训练日志保存到 `runs/pretrain_smoke/`。20 步只验证数据、训练、保存和加载，不代表续写会通顺。本阶段没有做对话 SFT。

重跑要换一个还不存在的目录。传入 MiniMind 等已有 `text` JSONL 时，不需要先走 TXT 转换：

```powershell
& $py .\train.py --data .\data\pretrain_t2t_mini.jsonl --max-samples 100 --steps 20 --output-dir .\runs\minimind_test
& $py .\generate.py --model-dir .\runs\minimind_test --prompt "今天一早，" --temperature 0
```

`--max-samples 100` 只取开头 100 条来验流程，不是随机抽样。`--steps` 是权重更新次数，不是扫完整个数据集多少遍。当前只保存最终权重，不保存可从中断点恢复的优化器状态。

## 上下文和分词器怎么改？

- 默认 **12 层、隐藏宽度 768、约 9000 万参数**（配 6400 词表），单卡批大小 1。`[model].max_seq_len = 768` 是每条样本的 token 上限，包含起止标记。可以试 `1024`；转换和训练使用同一配置，RoPE 也会按这个长度建立。想让原先按 512 分成的小段实际变长，要从原始 TXT 重新 `--pack`，用 `-o` 存到新文件，并相应修改 `[paths].train_data` 或 `--data`。单改上限不会把旧 JSONL 的邻行拼起来。
- 默认保留小词表的 Byte-Level BPE，能编码中文。如果以后用中文语料训练了新分词器，在 `[paths].tokenizer` 填它的本地目录。模型自动读词表大小；换词表后从零训练，别把新分词器配给旧权重。生成时使用权重目录内保存的旧配套分词器，不随 TOML 一起换。
- `config.toml` 的路径相对于 `study/110`；显式给出的输入、`--data`、`-o`、`--output-dir` 或 `--model-dir` 的相对路径则以终端当前目录为准。

[返回仓库学习地图](../../README.md)
