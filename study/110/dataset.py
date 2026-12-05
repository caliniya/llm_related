"""按行读取 {"text": ...} 的 JSONL，不把整份文本装进内存。"""

import json
from array import array
from pathlib import Path

import torch
from torch.nn.utils.rnn import pad_sequence
from torch.utils.data import Dataset
from transformers import PreTrainedTokenizerBase

from settings import encode_text


class TextDataset(Dataset):
    def __init__(
        self, path: Path, tokenizer: PreTrainedTokenizerBase, max_seq_len: int, max_samples: int | None = None,
    ):
        self.path = path
        self.tokenizer = tokenizer
        self.max_seq_len = max_seq_len
        self.offsets = array("Q")
        # 只记录每条非空行在文件里的字节偏移；Trainer 可以按索引打乱顺序。
        with path.open("rb") as file:
            while max_samples is None or len(self.offsets) < max_samples:
                offset = file.tell()
                line = file.readline()
                if not line:
                    break
                if line.strip():
                    self.offsets.append(offset)
        if not len(self.offsets):
            raise ValueError(f"没有可训练的数据：{path}")

    def __len__(self) -> int:
        return len(self.offsets)

    def __getitem__(self, index: int) -> dict[str, torch.Tensor]:
        with self.path.open("rb") as file:
            file.seek(self.offsets[index])
            line = file.readline()
        try:
            row = json.loads(line)
        except ValueError as exc:
            raise ValueError(f"{self.path} 第 {index + 1} 条记录不是有效 JSON：{exc}") from exc
        text = row.get("text") if isinstance(row, dict) else None
        if not isinstance(text, str) or not text.strip():
            raise ValueError(f"{self.path} 第 {index + 1} 条记录缺少非空字符串 text。")
        ids = encode_text(self.tokenizer, text)[:self.max_seq_len]
        if len(ids) < 2:
            raise ValueError(f"{self.path} 第 {index + 1} 条记录分词后没有可预测的下一个 token。")
        ids = torch.tensor(ids, dtype=torch.long)
        return {"input_ids": ids[:-1], "labels": ids[1:]}


def collate_text(rows: list[dict[str, torch.Tensor]], *, pad_token_id: int) -> dict[str, torch.Tensor]:
    # 只补到这一批的最长样本；右侧 padding 不会被前面的 token 看到。
    return {
        "input_ids": pad_sequence([row["input_ids"] for row in rows], batch_first=True, padding_value=pad_token_id),
        "labels": pad_sequence([row["labels"] for row in rows], batch_first=True, padding_value=-100),
    }
