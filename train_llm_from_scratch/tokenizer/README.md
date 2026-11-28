# 稠密语言模型的本地 BPE 分词器

这是数据与模型间的编号约定，不是训练好的语言模型。四个文件应作为一套使用，加载处见[上一级训练脚本](../train.py)。

| 文件 | 看什么 |
| --- | --- |
| [tokenizer.json](tokenizer.json) | fast tokenizer 的序列化定义，包括 BPE 模型和特殊 token |
| [vocab.json](vocab.json) / [merges.txt](merges.txt) | 词片到 ID 的映射（本份为 6400 项）和相邻片段的合并次序 |
| [tokenizer_config.json](tokenizer_config.json) | BOS/EOS 与聊天模板；对话不等同于把用户文字直接拼起来 |

**不用装训练依赖的检查。** 在本目录运行 `python -c "import json; v=json.load(open('vocab.json', encoding='utf-8')); print(len(v), [v[t] for t in ('<pad>', '<unk>', '<s>', '</s>')])"`，预期 `6400 [0, 1, 2, 3]`。观察 `LLMDataset` 的移位和模型损失的 `ignore_index=0` 能否对应；重训词表则从[分词器训练笔记](../train_tokenizer.ipynb)开始。

第一次看 Python 分词代码？先做[用「您好」读懂分词器](../train_tokenizer_beginner.ipynb)的前两节：用现成词表读出编号，再逐行看 `yield` 怎样交出一句正文。无需下载语料或重训。

[返回本专题](../README.md) · [仓库学习地图](../../README.md)
