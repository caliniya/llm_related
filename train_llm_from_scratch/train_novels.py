"""用本地分词器和小说 JSONL 试跑从零预训练，仅用于续写。"""

import argparse
from pathlib import Path

import torch
from transformers import AutoTokenizer, DefaultDataCollator, Trainer, TrainingArguments, set_seed

from dataset import LLMDataset
from train import Config, LLM

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description="用小说 JSONL 试跑从零预训练")
    parser.add_argument("--data", type=Path, default=HERE / "novels_pretrain.jsonl", help="输入 JSONL 路径")
    parser.add_argument("--output-dir", type=Path, default=HERE / "runs" / "novels_smoke", help="保存目录（必须不存在）")
    parser.add_argument("--steps", type=int, default=20, help="权重更新次数（默认 20）")
    options = parser.parse_args()
    if options.steps < 1:
        parser.error("--steps 必须大于 0")
    if not options.data.is_file():
        parser.error(f"找不到训练数据：{options.data}")
    if options.output_dir.exists():
        parser.error(f"输出目录已存在，请用 --output-dir 换一个：{options.output_dir}")

    tokenizer = AutoTokenizer.from_pretrained(HERE / "tokenizer", use_fast=True, local_files_only=True)

    # 1. 模型结构：先用比 train.py 默认值小的模型。
    config = Config(
        n_layers=4,                 # DecoderLayer 层数
        hidden_size=256,            # 每个 token 的向量宽度
        intermediate_size=768,      # MLP 内部宽度
        num_attention_heads=8,      # 查询头数；256 / 8 = 32 维/头
        num_key_value_heads=4,      # 键值头数；每 2 个查询头共享 1 个
        max_seq_len=512,            # 与 prepare_novels.py 的分段上限对齐
        vocab_size=len(tokenizer),  # 用本地分词器的 6400 个 token，不手动缩词表
    )
    dataset = LLMDataset(options.data, tokenizer=tokenizer, max_seq_len=config.max_seq_len)
    if not len(dataset):
        parser.error(f"训练数据为空：{options.data}")

    # 2. 训练设置：短跑优先；不启用 SFT、DPO 或 TensorBoard。
    args = TrainingArguments(
        output_dir=str(options.output_dir),
        max_steps=options.steps,
        per_device_train_batch_size=1,
        gradient_accumulation_steps=1,
        learning_rate=2e-4,
        logging_steps=1,
        dataloader_num_workers=0,  # Windows 上先用主进程加载
        bf16=torch.cuda.is_available() and torch.cuda.is_bf16_supported(),
        report_to="none",
        save_strategy="no",       # 试跑只保存最终权重，不保存中途断点
        save_safetensors=False,   # 沿用 train.py 对共享输入/输出权重的保存方式
    )
    set_seed(args.seed)
    model = LLM(config)           # 随机初始化，不读取任何已有模型权重
    print(f"样本数：{len(dataset):,}；参数量：{sum(p.numel() for p in model.parameters()):,}")
    trainer = Trainer(
        model=model,
        args=args,
        train_dataset=dataset,
        processing_class=tokenizer,
        data_collator=DefaultDataCollator(),
    )
    trainer.train()
    trainer.save_model()
    trainer.save_state()
    print(f"已保存模型：{options.output_dir.resolve()}")


if __name__ == "__main__":
    main()
