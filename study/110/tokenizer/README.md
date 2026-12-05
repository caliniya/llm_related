# 项目的本地分词器

默认是从[教学目录](../../../train_llm_from_scratch/tokenizer/README.md)复制的 6400 词 Byte-Level BPE，不需要联网，也不是模型权重。它通过中文的 UTF-8 字节片段编码文字，所以词表里不一定看到直接写出来的汉字。

[config.toml](../config.toml) 的 `[paths].tokenizer` 同时用于分段和训练。可指向另外一套能由 `AutoTokenizer` 本地加载、且声明了 EOS 的分词器；BOS 可选。训练会保存配套分词器。换词表时从零训练，用新分词器重新统计长度，不能继续加载旧模型的权重。
