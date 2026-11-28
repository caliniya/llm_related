# SigLIP：学习图像与文字是否匹配

这里训练的是图文**打分器**，不会生成描述。视觉和文本编码器分别读图与句子，在同一批样本里比较每一对的相似度。`from_scratch` 体现在手写匹配目标；脚本仍加载预训练的视觉和文本骨干。

1. [data_process.ipynb](data_process.ipynb) 展示 MUGE 文本 JSONL 与图像 TSV；[dataset.py](dataset.py) 的 `SiglipDataset` 和 `MyDataCollator` 把图文整成批次。笔记本示范把多个划分合在一起，独立评测时应另留测试集。
2. [model.py](model.py) 的 `SiglipModel.forward`：归一化两个编码器的 pooled 向量，点积得到 `B × B` 矩阵，加入可学习尺度和偏置。对角线标签为 `+1`，非对角线为 `-1`，对每对用 `logsigmoid` 计算损失。可对照 [CLIP 图](clip.png)与 [SigLIP 图](siglip.png)。
3. [train.py](train.py) 读取 MUGE 文件以及本地 ViT、中文文本编码器，写入 `outputs`；首次训练检查 `resume_from_checkpoint=True`。[test.ipynb](test.ipynb) 从作者机器上的 `outputs` 读取模型，为候选描述打分。把模型、tokenizer 和 processor 路径统一到自己的实验，再比较得分。

**纸笔实验。** 为“猫、车”两张图各配一句描述，列出完整的 `2 × 2` 正负标签。如果把第二句也换成同一只猫的描述，哪一个非对角负例可能不合理？下一站：[把视觉特征送入会生成文本的 LLM](../train_multimodal_from_scratch/README.md)。

[返回仓库学习地图](../README.md)
