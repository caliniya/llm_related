# 大语言模型实验室：从一次预测到一个 Agent

这是一个**按实验组织的学习仓库**，不是一个需要整体安装的应用。它围绕三个问题展开：模型怎样预测下一个 token，怎样从示范或奖励中改进，以及怎样借助文档、图像和工具完成任务。多数专题可以独立阅读；名称里的 `from_scratch` 指手写关键机制，不等于所有权重、数据或依赖都从零开始。

## 从哪里开始？

| 你想弄清什么 | 建议顺序 | 学完可以做什么 |
| --- | --- | --- |
| 一个聊天模型怎么训练 | [稠密 LLM](train_llm_from_scratch/README.md) → [MoE](train_moe_from_scratch/README.md) → [混合注意力](train_qwen3_next_from_scratch/README.md) | 给一条训练样本标出输入、预测目标和不计入损失的位置，再解释一个 token 被分给哪些专家 |
| 模型如何学会给出更好的回答 | [SFT 与 DPO](train_llm_from_scratch/README.md) → [PPO](ppo_from_scratch/README.md) → [GRPO](grpo_from_scratch/README.md) → [DAPO](dapo_from_scratch/README.md) | 对同一道题的多个回答手算优势，再从代码找出哪些 token 参与更新 |
| 没有训练显卡，想先做应用 | [中文检索](rag_demo/README.md) → [表格检索笔记本](table_rag.ipynb) → [工具调用](all_to_tool_call/README.md) → [Agent 状态图](langgraph_agent/README.md) | 先离线找出支持答案的原文，再区分模型生成的文本、工具请求和工具结果 |
| 模型怎样读图 | [SigLIP 图文匹配](train_siglip_from_scratch/README.md) → [视觉语言模型](train_multimodal_from_scratch/README.md) | 解释“哪张图和这句话最配”与“看图生成一段话”需要的输出有何不同 |

**第一步（只需 Python 标准库）**：在仓库根目录运行下面的命令，看随仓库提供的两种样本。预训练行有 `text`；微调行拆出了 `instruction`、`output` 和 `history` 等字段。接着打开 [Dataset 实现](train_moe_from_scratch/dataset.py)，找出这两种数据分别如何产生 `labels`。不必先下载模型。

```console
python -c "import json; from pathlib import Path; d=Path('train_moe_from_scratch'); print({p.name: sorted(json.loads(p.open(encoding='utf-8').readline())) for p in (d/'train.jsonl', d/'sft.jsonl')})"
```

### 读训练代码时，先问“监督信号从哪来？”

| 你在做什么 | 一条样本给模型什么 | 适合核对的实现 |
| --- | --- | --- |
| 预训练 / SFT（监督微调） | 预训练让前缀预测下一个 token；这里的对话 SFT 则把提问保留作上下文，只对回答计损失 | [同一个文件中的两种 Dataset](train_llm_from_scratch/dataset.py) |
| DPO（直接偏好优化） | 同一个提示附两种回答，数据标出哪种更受偏好，不需要现场给新回答打分 | [DPO 损失](train_llm_from_scratch/dpo_train.py) |
| 在线强化学习 | 策略先生成回答（rollout），再拿到奖励；优势（advantage）表示“比基线好多少”，不等于原始分数 | [GRPO 的组内比较](grpo_from_scratch/README.md) |
| 知识蒸馏 | 教师除了给一个正确词，还能给每个候选的概率或分数；学生学习这份分布 | [语言模型蒸馏](knowledge_distillation_llm/README.md)与[检索蒸馏](knowledge_distillation_embedding/README.md) |

## 27 个专题索引

| 方向 | 专题与入口 |
| --- | --- |
| 文本模型架构 | [稠密 Transformer、预训练/SFT/DPO](train_llm_from_scratch/README.md) · [稀疏专家路由](train_moe_from_scratch/README.md) · [Qwen3-Next 风格的混合层](train_qwen3_next_from_scratch/README.md) · [Kimi 风格的跨层残差注意力](kimi_attnres/README.md) · [DeepSeek 专题：MLA、MTP、DSA 等](deepseek_learn/README.md) |
| 图文学习 | [SigLIP 双编码器](train_siglip_from_scratch/README.md) · [从投影层到多图对话](train_multimodal_from_scratch/README.md) |
| 蒸馏与推理 | [检索向量蒸馏](knowledge_distillation_embedding/README.md) · [同词表语言模型蒸馏](knowledge_distillation_llm/README.md) · [跨分词器对齐](knowledge_distillation_llm_cross_tokenizer/README.md) · [s1 推理轨迹与生成预算](s1_from_scratch/README.md) |
| 从奖励更新策略 | [PPO：学习价值函数](ppo_from_scratch/README.md) · [GRPO：和同题候选比](grpo_from_scratch/README.md) · [DAPO：过滤与非对称裁剪](dapo_from_scratch/README.md) · [RLOO：和其余候选比](rloo/README.md) · [ReMax：和贪心回答比](remax/README.md) · [REINFORCE++：批次归一化与可选基线](reinforce++/README.md) |
| 强化学习扩展 | [GDPO：分别处理多项奖励](gdpo/README.md) · [Code-R1：代码任务评分](code-r1/README.md) · [Agent Zero：出题与解题](llm_agent_zero/README.md) · [Training-Free GRPO：更新文字经验而非权重](training-free_grpo/README.md) |
| 文档与检索 | [中文混合检索与 RRF](rag_demo/README.md) · [OCR 与表格布局](table_extract/README.md) · [PDF 页面转 Markdown](pdf2markdown/README.md) |
| 工具与 Agent | [工具调用代理](all_to_tool_call/README.md) · [LangGraph 规划与执行](langgraph_agent/README.md) · [搜索与研究报告](deep_research/README.md) |

### 根目录的四个独立示例

- [all_embd_to_openai.py](all_embd_to_openai.py)：把本地 OpenVINO BGE 向量模型包装为 HTTP 服务；从 `/health` 和 `/v1/embeddings` 两条路由看输入、向量和返回格式。
- [gradio_mcp_client.py](gradio_mcp_client.py)：用 Gradio 串起聊天模型和通过 SSE 连接的 MCP 工具服务。先读 `query` 如何把工具结果送回模型；不需要为阅读启动对外服务。
- [table_rag.ipynb](table_rag.ipynb)：比较 Word 表格“表头＋逐行”和文档转 HTML 后分段两种索引方式。示例 `.docx` 和本地向量模型需另备。
- [date_modify.ipynb](date_modify.ipynb)：先用 `jionlp` 解析“去年第一季度”等相对日期，再让模型改写查询。检查工具收到的是时间范围，而不是模糊描述。

## 运行前先确认

### 共用工作区的 Python 环境

用编辑器打开**仓库根目录**（而不是单个专题文件夹）。常规 PyTorch / Transformers 学习实验可以共用根目录 `.venv`；Windows 解释器为 `.venv\Scripts\python.exe`。在 VS Code 用 `Python: Select Interpreter` 选择它，Notebook 则在右上角的内核选择器里选同一个环境（此工作区已注册为 `Python (llm_related)`）。若编辑器记住了旧专题的解释器，手动重新选择一次。

解释器可以共用，但脚本的相对路径仍以**当前工作目录**为准。例如，从仓库根目录的 PowerShell 运行下列检查，不会启动训练：

```powershell
cd .\train_llm_from_scratch
& ..\.venv\Scripts\python.exe -c "from dataset import LLMDataset; print(LLMDataset.__name__)"
```

1. **按专题准备环境。** 没有覆盖全仓库的 `requirements.txt` 或统一入口。独立训练脚本常用 PyTorch、Transformers；各份 verl 有自己的依赖。命令如无说明，都从相应专题目录运行，Notebook 的工作目录也要一致。
2. **先看输入，再跑入口。** 搜索 `from_pretrained`、`load_dataset`、`output_dir`、`resume_from_checkpoint` 和 `CUDA_VISIBLE_DEVICES`。把作者机器上的路径和卡号换成自己的；训练曲线、`trainer_state` 和 tokenizer 都不是模型权重。首次训练不要从不存在的 checkpoint 恢复。
3. **区分本地练习和外部服务。** RAG 的关键词检索、样本字段和奖励公式不需要在线模型。服务类示例则可能读写文件、记录提示词或调用收费接口；只用自己的测试数据和凭据，不照搬示例配置。带 Shell 或生成代码执行的工具先用固定返回值模拟，不要直接接入日常工作环境。
4. **不必通读四份 verl。** 通用实现可从 [Code-R1 的框架源码地图](code-r1/verl/README.md) 进入。做具体实验时分别看 [GDPO](gdpo/README.md)、[出题端](llm_agent_zero/curriculum/README.md)、[解题端](llm_agent_zero/executor/README.md) 的本地配置与奖励代码；它们都叫 `verl`，但不能随意互换。
