"""A transformer that gives every word of a text a score: how likely a reader asks what it means."""

from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Iterator, Sequence
from dataclasses import dataclass
from pathlib import Path

import torch
from torch import Tensor, nn
from transformers import AutoModel, AutoTokenizer, PreTrainedTokenizerBase

WORD = re.compile(r"[A-Za-z0-9][\w'’./+-]*")
FUNCTION_WORDS = frozenset(
    "a an the of in to on at by for with from as is are was were be been being am and or but if then "
    "than that this these those it its it's i you he she we they me my your his her our their them us do "
    "does did done not no so can could would should will may might must have has had there here what "
    "which who when where why how".split()
)
LONGEST = 12_000
"""The characters read of one text."""


@dataclass(frozen=True)
class Span:
    """Characters of a text."""

    start: int
    end: int

    def meets(self, other: Span) -> bool:
        return self.start < other.end and other.start < self.end


@dataclass(frozen=True)
class Text:
    """A text with the phrases a reader asked about."""

    id: str
    text: str
    marks: tuple[Span, ...] = ()
    complete: bool = False
    """Whether a reader went through the whole text, so that an unmarked word was clear."""
    scope: Span | None = None
    """Where else the asked phrase could have been; the whole text without it."""
    odds: dict[int, float] | None = None
    """A larger model's probability for each word, by the word's first character."""

    @property
    def held_out(self) -> bool:
        return int(hashlib.sha256(self.id.encode()).hexdigest()[:8], 16) % 100 < 6


def read_texts(path: Path) -> list[Text]:
    """The texts of a JSONL file."""
    texts = []
    for line in path.open():
        row = json.loads(line)
        texts.append(
            Text(
                id=str(row["id"]),
                text=row["text"],
                marks=tuple(Span(*mark[:2]) for mark in row.get("spans", ())),
                complete=bool(row.get("full")),
                scope=Span(*row["scope"]) if row.get("scope") else None,
                odds={int(at): p for at, p in row["soft"].items()} if "soft" in row else None,
            )
        )
    return texts


@dataclass(frozen=True)
class Word:
    span: Span
    tokens: Span
    is_function_word: bool


@dataclass(frozen=True)
class Window:
    """As much of a text as the model reads at once."""

    ids: list[int]
    words: list[Word]


class Reader(nn.Module):
    """A pretrained encoder with a small network that scores each of its tokens."""

    def __init__(self, encoder: Path, weights: Path | None = None) -> None:
        super().__init__()
        self.tokenizer: PreTrainedTokenizerBase = AutoTokenizer.from_pretrained(encoder)
        self.encoder = AutoModel.from_pretrained(encoder, attn_implementation="sdpa")
        size = self.encoder.config.hidden_size
        self.hidden = nn.Linear(size, size)
        self.score = nn.Linear(size, 1)
        nn.init.zeros_(self.score.weight)
        self.scale = nn.Parameter(torch.tensor(1.0))
        self.shift = nn.Parameter(torch.tensor(-3.5))
        if weights is not None:
            self.load_state_dict(torch.load(weights))

    def forward(self, ids: Tensor, mask: Tensor) -> Tensor:
        """The log-odds of each token."""
        states = self.encoder(ids, attention_mask=mask).last_hidden_state
        scores = self.score(nn.functional.gelu(self.hidden(states))).squeeze(-1)
        return self.scale * scores + self.shift

    def windows(self, text: Text, length: int) -> Iterator[Window]:
        """The text in pieces of `length` tokens."""
        shown = text.text[:LONGEST]
        encoding = self.tokenizer(shown, add_special_tokens=False, return_offsets_mapping=True)
        ids, places = encoding["input_ids"], encoding["offset_mapping"]
        size = length - 2
        for start in range(0, len(ids), size):
            if start and len(ids) - start < 40:
                return
            yield self._window(shown, ids[start : start + size], places[start : start + size])

    def window_around(self, text: Text, length: int) -> Window | None:
        """The piece of `length` tokens that holds the first mark."""
        size = length - 2
        shown = text.text[:LONGEST]
        encoding = self.tokenizer(shown, add_special_tokens=False, return_offsets_mapping=True)
        ids, places = encoding["input_ids"], encoding["offset_mapping"]
        if not ids:
            return None
        mark = text.marks[0].start if text.marks else 0
        token = next((i for i, (_, end) in enumerate(places) if end > mark), 0)
        start = max(0, min(token // size * size, len(ids) - size))
        return self._window(shown, ids[start : start + size], places[start : start + size])

    def _window(self, text: str, ids: list[int], places: Sequence[tuple[int, int]]) -> Window:
        words, token = [], 0
        for match in WORD.finditer(text, places[0][0], places[-1][1]):
            while token < len(places) and places[token][1] <= match.start():
                token += 1
            last = token
            while last < len(places) and places[last][0] < match.end():
                last += 1
            if last > token:
                words.append(
                    Word(
                        span=Span(*match.span()),
                        tokens=Span(token + 1, last + 1),
                        is_function_word=match.group().lower() in FUNCTION_WORDS,
                    )
                )
        return Window([self.tokenizer.cls_token_id, *ids, self.tokenizer.sep_token_id], words)

    def read(self, windows: Sequence[Window]) -> list[Tensor]:
        """The log-odds of each window's words."""
        longest = max(len(window.ids) for window in windows)
        ids = torch.full((len(windows), longest), self.tokenizer.pad_token_id)
        mask = torch.zeros_like(ids)
        for row, window in enumerate(windows):
            ids[row, : len(window.ids)] = torch.tensor(window.ids)
            mask[row, : len(window.ids)] = 1
        with torch.autocast("cpu", torch.bfloat16):
            scores = self(ids, mask)
        return [means(row, window.words) for row, window in zip(scores.float(), windows, strict=True)]


def means(scores: Tensor, words: Sequence[Word]) -> Tensor:
    """Each word's mean over its tokens."""
    sums = torch.cat([scores.new_zeros(1), scores.cumsum(0)])
    first = torch.tensor([word.tokens.start for word in words], dtype=torch.long)
    last = torch.tensor([word.tokens.end for word in words], dtype=torch.long)
    return (sums[last] - sums[first]) / (last - first)


@dataclass(frozen=True)
class Scored:
    """A word of a text and the probability that a reader asks about it."""

    word: Word
    odds: float


@torch.no_grad()
def score(reader: Reader, text: Text, length: int = 512) -> list[Scored]:
    """Every word of `text` with its probability."""
    scored: list[Scored] = []
    for window in reader.windows(text, length):
        if not window.words:
            continue
        for word, odds in zip(window.words, torch.sigmoid(reader.read([window])[0]).tolist(), strict=True):
            if not scored or word.span.start >= scored[-1].word.span.end:
                scored.append(Scored(word, odds))
    return scored
