# 混合注意力模型的本地 BPE 分词器

这是数据与模型间的编号约定，不是训练好的语言模型。四个文件应作为一套使用，加载处见[上一级训练脚本](../pretrain.py)。

| 文件 | 看什么 |
| --- | --- |
| [tokenizer.json](tokenizer.json) | fast tokenizer 的序列化定义，包括 BPE 模型和特殊 token |
| [vocab.json](vocab.json) / [merges.txt](merges.txt) | 词片到 ID 的映射（本份为 6400 项）和相邻片段的合并次序 |
| [tokenizer_config.json](tokenizer_config.json) | BOS/EOS 与聊天模板；对话不等同于把用户文字直接拼起来 |

**不用装训练依赖的检查。** 在本目录运行 `python -c "import json; v=json.load(open('vocab.json', encoding='utf-8')); print(len(v), [v[t] for t in ('<pad>', '<unk>', '<s>', '</s>')])"`，预期 `6400 [0, 1, 2, 3]`。同一条 ID 序列要经过两种注意力层；不要因为更换层结构就改词表。若换了 tokenizer，先核对 `Config.vocab_size` 和旧 checkpoint 的 embedding 行数。

[返回本专题](../README.md) · [仓库学习地图](../../README.md)
