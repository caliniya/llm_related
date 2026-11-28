# MoE 路由实验的本地 BPE 分词器

这是数据与模型间的编号约定，不是训练好的语言模型。四个文件应作为一套使用，加载处见[上一级训练脚本](../moe_train.py)。

| 文件 | 看什么 |
| --- | --- |
| [tokenizer.json](tokenizer.json) | fast tokenizer 的序列化定义，包括 BPE 模型和特殊 token |
| [vocab.json](vocab.json) / [merges.txt](merges.txt) | 词片到 ID 的映射（本份为 6400 项）和相邻片段的合并次序 |
| [tokenizer_config.json](tokenizer_config.json) | BOS/EOS 与聊天模板；对话不等同于把用户文字直接拼起来 |

**不用装训练依赖的检查。** 在本目录运行 `python -c "import json; v=json.load(open('vocab.json', encoding='utf-8')); print(len(v), [v[t] for t in ('<pad>', '<unk>', '<s>', '</s>')])"`，预期 `6400 [0, 1, 2, 3]`。取 [train.jsonl](../train.jsonl) 的一句话作输入：分词决定 token 序列，专家路由发生在 embedding 之后，并不是 tokenizer 选择专家。

[返回本专题](../README.md) · [仓库学习地图](../../README.md)
