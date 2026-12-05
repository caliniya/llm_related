"""把小说 TXT 按中文句号切分，转换成本项目可读的 JSONL。"""

import argparse
import codecs
import json
import re
import shutil
import sys
import tempfile
from collections.abc import Callable, Iterator
from pathlib import Path


# 直接执行 process/ 下的脚本时，也能导入项目根目录的共用设置。
if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from settings import DEFAULT_CONFIG, encode_text, load_tokenizer, project_path, read_config

SENTENCE_END = re.compile(r"。+[”’」』）》〉】〕]*")


def collect_txt_files(inputs: list[Path]) -> list[Path]:
    """收集单个 TXT 或目录直属的 TXT；保留输入顺序，不重复处理同一文件。"""
    files = {}
    for source in inputs:
        source = source.expanduser()
        if source.is_dir():
            candidates = sorted(
                (p for p in source.iterdir() if p.is_file() and p.suffix.lower() == ".txt"),
                key=lambda p: p.name.casefold(),
            )
            if not candidates:
                raise ValueError(f"目录里没有 .txt 文件：{source}")
        elif not source.is_file():
            raise ValueError(f"找不到输入：{source}")
        elif source.suffix.lower() != ".txt":
            raise ValueError(f"请先把小说转为 .txt：{source}")
        else:
            candidates = [source]
        for path in candidates:
            files.setdefault(path.resolve(), path)
    return list(files.values())


def read_novel(path: Path, encoding: str | None) -> tuple[str, str]:
    raw = path.read_bytes()
    if encoding:
        encodings = (encoding,)
    elif raw.startswith((codecs.BOM_UTF32_LE, codecs.BOM_UTF32_BE)):
        encodings = ("utf-32",)
    elif raw.startswith((codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE)):
        encodings = ("utf-16",)
    else:
        encodings = ("utf-8-sig", "gb18030")
    for candidate in encodings:
        try:
            return raw.decode(candidate).lstrip("\ufeff"), candidate
        except UnicodeError:
            continue
    raise ValueError(f"读不懂文本编码：{path}。可另存为 UTF-8，或用 --encoding 指定编码。")


def split_sentences(text: str) -> Iterator[str]:
    """保留句号及其紧跟的右引号；句尾没有句号的内容也不丢弃。"""
    start = 0
    for match in SENTENCE_END.finditer(text):
        yield text[start:match.end()]
        start = match.end()
    if text[start:].strip():
        yield text[start:]


def fit_sentence(
    text: str, count_tokens: Callable[[str], int], max_tokens: int
) -> Iterator[tuple[str, int]]:
    """只在单句超过 token 上限时再拆，避免训练时直接截掉后半句。"""
    stripped = text.strip()
    if not stripped:
        return
    size = count_tokens(stripped)
    if size <= max_tokens:
        yield text, size  # 合并时保留原句之间的空格与换行。
    else:
        middle = len(text) // 2
        if not middle:
            raise ValueError("token 上限太小，连单个字符和起止标记都放不下。")
        yield from fit_sentence(text[:middle], count_tokens, max_tokens)
        yield from fit_sentence(text[middle:], count_tokens, max_tokens)


def make_rows(
    text: str, count_tokens: Callable[[str], int], max_tokens: int, pack: bool
) -> Iterator[tuple[str, int]]:
    chunk, chunk_size = "", 0
    for sentence in split_sentences(text):
        for part, size in fit_sentence(sentence, count_tokens, max_tokens):
            if not pack:
                yield part.strip(), size
                continue
            if chunk:
                combined = chunk + part
                combined_size = count_tokens(combined.strip())
                if combined_size <= max_tokens:
                    chunk, chunk_size = combined, combined_size
                    continue
                yield chunk.strip(), chunk_size
            chunk, chunk_size = part, size
    if chunk:
        yield chunk.strip(), chunk_size


def convert(
    inputs: list[Path], output: Path, count_tokens: Callable[[str], int],
    max_tokens: int, pack: bool, encoding: str | None,
) -> None:
    if output.exists():
        raise FileExistsError(f"输出已存在，不会覆盖：{output}。请用 -o 换一个文件名。")

    # 先写临时文件：若中途读到损坏的 TXT，不会留下看似可用的半份训练集。
    total_rows, total_tokens, longest = 0, 0, 0
    with tempfile.TemporaryFile(mode="w+", encoding="utf-8", newline="\n") as pending:
        for path in inputs:
            novel, used_encoding = read_novel(path, encoding)
            rows, tokens = 0, 0
            for text, size in make_rows(novel, count_tokens, max_tokens, pack):
                pending.write(json.dumps({"text": text}, ensure_ascii=False) + "\n")
                rows += 1
                tokens += size
                longest = max(longest, size)
            total_rows += rows
            total_tokens += tokens
            print(f"{path.name}（{used_encoding}）：{rows:,} 条，{tokens:,} token")
        if not total_rows:
            raise ValueError("没有可导出的正文，请检查 TXT 是否为空。")

        pending.seek(0)
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("x", encoding="utf-8", newline="\n") as dest:
            shutil.copyfileobj(pending, dest)
    print(f"已写入 {output}：{total_rows:,} 条，{total_tokens:,} token，最长 {longest} token。")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", metavar="TXT或目录", nargs="+", type=Path)
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG, help="配置文件（默认 config.toml）")
    parser.add_argument("-o", "--output", type=Path, default=project_path("data/novels_pretrain.jsonl"),
                        help="输出 JSONL 路径，默认 data/novels_pretrain.jsonl；不覆盖旧文件")
    parser.add_argument("--pack", action="store_true", help="把同一本小说的相邻句合并进一条样本")
    parser.add_argument("--max-tokens", type=int,
                        help="每条样本的 token 上限，含起止标记；默认取配置的 max_seq_len")
    parser.add_argument("--encoding", help="手动指定 TXT 编码；默认识别 UTF-8、有 BOM 的 UTF-16/32 或 GB18030")
    args = parser.parse_args()
    try:
        settings = read_config(args.config)
        model_limit = settings["model"]["max_seq_len"]
        limit = model_limit if args.max_tokens is None else args.max_tokens
        if not 8 <= limit <= model_limit:
            raise ValueError(f"--max-tokens 必须介于 8 和 {model_limit} 之间。要提高上限，请改配置的 max_seq_len。")
        inputs = collect_txt_files(args.inputs)
        tokenizer = load_tokenizer(project_path(settings["paths"]["tokenizer"]))

        def count_tokens(text: str) -> int:
            return len(encode_text(tokenizer, text))

        convert(inputs, args.output.expanduser(), count_tokens, limit, args.pack, args.encoding)
    except (OSError, LookupError, ValueError, TypeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
