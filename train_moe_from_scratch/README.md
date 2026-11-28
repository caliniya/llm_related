# MoE：一个 token 会走哪几个专家？

在[稠密语言模型](../train_llm_from_scratch/README.md)的基础上，把部分前馈计算换成门控和多个专家。要区分两件事：门控为每个 token 选谁，以及怎样避免大部分 token 都涌向少数专家。

1. 先看 [train.jsonl](train.jsonl) 的 `text` 和 [sft.jsonl](sft.jsonl) 的指令、历史及回答，再读 [dataset.py](dataset.py) 如何产生移位标签。两份小文件适合检查流程，不代表完整训练集。
2. 在 [moe_train.py](moe_train.py) 按 `Gating` → `MoE.forward` → `load_balancing_loss_func` → `LLM.forward` 阅读。跟踪一个 token 的 top-k 专家、各自的权重、最后如何加回同一个隐藏向量。
3. [moe_sft_train.py](moe_sft_train.py) 从 `saves/moe` 开始指令微调；[moe_test.py](moe_test.py) 默认也读 `saves/moe`。测试微调效果时要显式换成 `saves/sft`；[1.ipynb](1.ipynb) 后面有路由张量演示，开头的画图单元需要额外的历史日志，不用从头整本执行。

**动手。** 在本目录配好 PyTorch、Transformers 和脚本所需的训练设备后，入口依次是 `python moe_train.py`、`python moe_sft_train.py`。先查看 [tokenizer](tokenizer/README.md) 和脚本的 `bf16`、批大小；原实验另提供 [MiniMind 数据来源](https://github.com/jingyaogong/minimind)和[数据截图](screenshot-20241207-093824.png)。

**自检。** 假设两个 token 都偏向第一个专家，画出 `topk=1` 时每个专家收到几个 token，再解释为何“只计算选中的专家”和“所有专家都被均匀使用”不是一回事。

### 数据、权重路径已确认后，再选启动方式

| 环境 | 预训练 | SFT（先准备上一步的输出） |
| --- | --- | --- |
| 普通 Python 入口 | `python moe_train.py` | `python moe_sft_train.py` |
| 单机两进程示例 | `torchrun --nproc_per_node=2 moe_train.py` | `torchrun --nproc_per_node=2 moe_sft_train.py` |

原实验也列出了 DeepSpeed 启动器；它不是运行本目录的前置条件。先让单进程成功处理一个小批次，再按自己的设备和训练配置选择并行方式。

[返回仓库学习地图](../README.md)
