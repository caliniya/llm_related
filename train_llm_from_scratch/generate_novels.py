"""加载 train_novels.py 保存的模型，续写一段纯文本。"""

import argparse
from pathlib import Path

import torch
from transformers import AutoTokenizer

from train import LLM

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description="用本地训练的小说模型续写一段文字")
    parser.add_argument("--model-dir", type=Path, default=HERE / "runs" / "novels_smoke",
                        help="模型保存目录，传文件夹而不是权重文件")
    parser.add_argument("--prompt", required=True, help="要续写的文字开头")
    parser.add_argument("--max-new-tokens", type=int, default=40, help="最多续写多少 token（默认 40）")
    args = parser.parse_args()
    if not args.prompt.strip():
        parser.error("--prompt 不能为空")
    if args.max_new_tokens < 1:
        parser.error("--max-new-tokens 必须大于 0")

    model_dir = args.model_dir.resolve()
    if not (model_dir / "config.json").is_file():
        parser.error(f"找不到模型配置：{model_dir / 'config.json'}；请先训练或指定已保存的目录")

    tokenizer = AutoTokenizer.from_pretrained(model_dir, local_files_only=True)
    model = LLM.from_pretrained(model_dir, local_files_only=True)
    # 和预训练一样加 <s>，但不加 </s>，因为这里的文本还有下文。
    prompt_ids = tokenizer.encode(f"<s>{args.prompt}", add_special_tokens=False)
    budget = min(args.max_new_tokens, model.config.max_seq_len - len(prompt_ids))
    if budget <= 0:
        parser.error(f"开头已达到模型的 {model.config.max_seq_len} token 上限，请缩短 --prompt")

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.to(device).eval()
    input_ids = torch.tensor([prompt_ids], device=device)
    # 原版 LLM.generate 的循环上限是 max_new_tokens - 1（含开头），在这里换算。
    generated = next(model.generate(
        {"input_ids": input_ids, "labels": None},
        eos=tokenizer.eos_token_id,
        max_new_tokens=len(prompt_ids) + budget + 1,
        stream=False,
        top_k=20,
        use_kv_cache=False,
    ))
    continuation = tokenizer.decode(generated[0].tolist(), skip_special_tokens=True)
    print(f"输入：{args.prompt}")
    print(f"模型生成：{continuation if continuation.strip() else '（没有生成可显示的正文）'}")


if __name__ == "__main__":
    main()
