"""项目路径和训练、分段、续写共用的分词规则。"""

import tomllib
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from transformers import PreTrainedTokenizerBase

ROOT = Path(__file__).resolve().parent
DEFAULT_CONFIG = ROOT / "config.toml"


def read_config(path: Path = DEFAULT_CONFIG) -> dict:
    with path.open("rb") as file:
        return tomllib.load(file)


def project_path(path: str | Path) -> Path:
    return (ROOT / Path(path).expanduser()).resolve()


def load_tokenizer(path: Path) -> "PreTrainedTokenizerBase":
    from transformers import AutoTokenizer

    if not path.is_dir():
        raise FileNotFoundError(f"找不到本地分词器目录：{path}")
    tokenizer = AutoTokenizer.from_pretrained(str(path), use_fast=True, local_files_only=True)
    if tokenizer.eos_token_id is None:
        raise ValueError(f"分词器没有结束标记 eos_token：{path}")
    if tokenizer.pad_token_id is None:
        # 内置词表包含 <pad>，但原 tokenizer_config.json 未声明它。
        tokenizer.pad_token = "<pad>" if "<pad>" in tokenizer.get_vocab() else tokenizer.eos_token
    return tokenizer


def encode_text(tokenizer: "PreTrainedTokenizerBase", text: str, *, end: bool = True) -> list[int]:
    ids = tokenizer.encode(text, add_special_tokens=False, verbose=False)
    bos, eos = tokenizer.bos_token_id, tokenizer.eos_token_id
    if bos is not None:
        ids.insert(0, bos)
    if end and eos is not None:
        ids.append(eos)
    return ids
