# DeepSeek 相关机制：注意力、残差、记忆与推理训练

这一目录不是一套要依次运行的完整 DeepSeek 模型。按你想回答的问题选一个小实验：

| 问题 | 读哪里 | 先观察什么 |
| --- | --- | --- |
| 能否用更紧凑的表示缓存历史？ | [MLA.py](MLA.py) | 比较低秩 KV 和带旋转位置编码的部分；查看示例末尾的 `kv_cache` |
| 长序列里哪些旧信息仍值得看？ | [dpsk_v4_attention.py](dpsk_v4_attention.py) 与 [DSA 两阶段训练](dsa/README.md) | 前者组合局部窗口、压缩历史和索引；后者学习一个选位置的 indexer，是不同实验 |
| 一次能预测多远？ | [MTP_train](MTP_train/README.md) | 主头与辅助头的目标各移了几位 |
| 层之间怎样交换状态？ | [mHC.ipynb](mHC.ipynb) | 跟踪 `[B,L,n,dim]` 的多路隐状态；查看 Sinkhorn 归一化前后的行列和 |
| 如何按局部 token 片段查记忆？ | [engram.ipynb](engram.ipynb) | 从 `CompressedTokenizer` 到 n-gram 哈希、多头嵌入以及与主干的融合 |
| 数学回答如何得到奖励？ | [R1 风格训练](deepseek_r1_train/README.md) | 对齐格式分和答案分；[test.ipynb](test.ipynb) 是单独的在线模型调用示例 |

**适合先做的实验。** 有 PyTorch 时，在本目录执行 `python dpsk_v4_attention.py`。入口只造随机张量，不下载权重；对比 `csa output shape` 和 `csa history indices shape`，说明为什么“每个位置输出什么”和“每个位置看哪些历史块”不是同一个张量。其余分支的数据、分词器或模型依赖见各自导读。

[返回仓库学习地图](../README.md)
