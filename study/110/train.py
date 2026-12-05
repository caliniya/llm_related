"""从随机权重开始，对 {"text": ...} JSONL 做下一 token 预训练。"""

import argparse
from functools import partial
from pathlib import Path

import torch
from transformers import Trainer, TrainingArguments, set_seed

from dataset import TextDataset, collate_text
from model import ModelConfig, StudyLM
from settings import DEFAULT_CONFIG, load_tokenizer, project_path, read_config


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG, help="配置文件（默认 config.toml）")
    parser.add_argument("--data", type=Path, help="覆盖训练数据路径")
    parser.add_argument("--output-dir", type=Path, help="覆盖输出目录；必须还不存在")
    parser.add_argument("--steps", type=int, help="覆盖权重更新次数")
    parser.add_argument("--max-samples", type=int, help="只读文件开头 N 条，便于试跑")
    args = parser.parse_args()

    try:
        settings = read_config(args.config)
        paths, training = settings["paths"], settings["training"]
        data = args.data or project_path(paths["train_data"])
        output = args.output_dir or project_path(paths["output_dir"])
        steps = args.steps if args.steps is not None else training["steps"]
        if steps < 1 or (args.max_samples is not None and args.max_samples < 1):
            raise ValueError("训练步数和样本数上限必须大于 0。")
        if not data.is_file():
            raise FileNotFoundError(f"找不到数据：{data}。请先用 process/prepare_novels.py 生成，或通过 --data 指定。")
        if output.exists():
            raise FileExistsError(f"输出目录已存在：{output}。请用 --output-dir 换一个新目录。")
        tokenizer = load_tokenizer(project_path(paths["tokenizer"]))
        pad_id = tokenizer.pad_token_id
        assert pad_id is not None  # load_tokenizer 已设置缺失的 padding 标记。
        config = ModelConfig(
            **settings["model"], vocab_size=len(tokenizer), pad_token_id=pad_id,
            bos_token_id=tokenizer.bos_token_id, eos_token_id=tokenizer.eos_token_id,
        )
        dataset = TextDataset(data, tokenizer, config.max_seq_len, args.max_samples)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))

    cuda = torch.cuda.is_available()
    train_args = TrainingArguments(
        output_dir=str(output),
        max_steps=steps,
        per_device_train_batch_size=training["batch_size"],
        gradient_accumulation_steps=training["gradient_accumulation_steps"],
        learning_rate=training["learning_rate"],
        logging_steps=training["logging_steps"],
        dataloader_num_workers=0,
        dataloader_pin_memory=cuda,
        bf16=cuda and torch.cuda.is_bf16_supported(),
        optim="adamw_torch_fused" if cuda else "adamw_torch",
        report_to="none",
        save_strategy="no",  # 只保存最终模型，暂不实现断点续训。
        save_safetensors=True,
    )
    set_seed(train_args.seed)
    model = StudyLM(config)
    print(f"{len(dataset):,} 条样本，模型 {sum(p.numel() for p in model.parameters()):,} 个参数，"
          f"每条最多 {config.max_seq_len} token，训练 {steps:,} 步。")
    trainer = Trainer(
        model=model, args=train_args, train_dataset=dataset, processing_class=tokenizer,
        data_collator=partial(collate_text, pad_token_id=pad_id),
    )
    trainer.train()
    trainer.save_model()
    trainer.save_state()
    print(f"已保存模型：{output.resolve()}")


if __name__ == "__main__":
    main()
