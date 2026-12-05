# 本地训练数据

预训练使用 UTF-8 JSONL，每行一个 `{"text": "……"}`。放在这里的原始小说、转换结果和公开数据不纳入 Git。

- TXT 转换见 [process/prepare_novels.py](../process/prepare_novels.py)，默认输出 `novels_pretrain.jsonl`，不覆盖原文件。
- MiniMind `pretrain_t2t_mini.jsonl` 之类的同字段文件可直接给 `train.py --data`。训练逐行按索引读取，单条超出配置长度的尾部会被截掉。
- 正式实验先留出整篇文档或小说章节做验证。只使用你有权用于训练的文本；公开数据也要确认用途限制。
