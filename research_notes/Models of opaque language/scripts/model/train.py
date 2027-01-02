"""Train a reader on marked texts, on phrases people asked about, or on a larger reader's probabilities."""

from __future__ import annotations

import argparse
import random
import time
from collections.abc import Iterator, Sequence
from dataclasses import dataclass
from pathlib import Path

import torch
from torch import Tensor
from torch.nn.functional import binary_cross_entropy_with_logits

from reader import Reader, Text, Window, read_texts

MARK_WEIGHT = torch.tensor(3.0)
"""How much more a marked word counts than an unmarked one: a reader misses more than it invents."""


@dataclass(frozen=True)
class Source:
    """A file of texts and the share of them to train on."""

    path: Path
    share: float

    @classmethod
    def parse(cls, value: str) -> Source:
        path, _, share = value.partition("=")
        return cls(Path(path), float(share or 1))


@dataclass(frozen=True)
class Lesson:
    """A window with what the reader should learn from it."""

    window: Window
    candidates: Tensor
    marked: Tensor
    complete: bool
    odds: Tensor | None

    def loss(self, scores: Tensor) -> Tensor:
        """How far the words' log-odds are from what the lesson says."""
        if self.odds is not None:
            return 4 * binary_cross_entropy_with_logits(scores[self.candidates], self.odds[self.candidates])
        loss = scores.new_zeros(())
        if self.complete:
            target = torch.zeros(len(scores))
            target[self.marked] = 1
            loss = loss + 4 * binary_cross_entropy_with_logits(
                scores[self.candidates], target[self.candidates], pos_weight=MARK_WEIGHT
            )
        if len(self.marked):
            among = scores[self.marked] - torch.logsumexp(scores[self.candidates], 0)
            loss = loss - (0.5 if self.complete else 1) * among.mean()
        return loss


def lesson(text: Text, window: Window) -> Lesson | None:
    content = [i for i, word in enumerate(window.words) if not word.is_function_word]
    marked = [i for i in content if any(window.words[i].span.meets(mark) for mark in text.marks)]
    candidates = [i for i in content if text.scope is None or window.words[i].span.meets(text.scope)]
    if len(candidates) - len(marked) < 5 or not (marked or text.complete):
        return None
    odds = None
    if text.odds is not None:
        odds = torch.tensor([text.odds.get(word.span.start, 0.0) for word in window.words])
    return Lesson(
        window,
        candidates=torch.tensor(candidates, dtype=torch.long),
        marked=torch.tensor(marked, dtype=torch.long),
        complete=text.complete,
        odds=odds,
    )


def lessons(reader: Reader, sources: Sequence[Source], length: int) -> Iterator[Lesson]:
    for source in sources:
        texts = [text for text in read_texts(source.path) if not text.held_out]
        random.shuffle(texts)
        for text in texts[: int(source.share * len(texts))]:
            windows = reader.windows(text, length) if text.complete else [reader.window_around(text, length)]
            for window in windows:
                if window is not None and (found := lesson(text, window)) is not None:
                    yield found


def batches(lessons: list[Lesson], size: int) -> Iterator[list[Lesson]]:
    """The lessons again and again in random order, those of similar length together."""
    while True:
        random.shuffle(lessons)
        epoch = []
        for start in range(0, len(lessons), size * 40):
            group = sorted(lessons[start : start + size * 40], key=lambda item: len(item.window.ids))
            epoch += [group[at : at + size] for at in range(0, len(group), size)]
        random.shuffle(epoch)
        yield from epoch


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("encoder", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("sources", type=Source.parse, nargs="+", metavar="FILE[=SHARE]")
    parser.add_argument("--weights", type=Path, help="a trained reader to start from")
    parser.add_argument("--length", type=int, default=512)
    parser.add_argument("--batch", type=int, default=16)
    parser.add_argument("--rate", type=float, default=1e-4)
    parser.add_argument("--minutes", type=float, default=20)
    parser.add_argument("--threads", type=int, default=2)
    args = parser.parse_args()
    random.seed(1)
    torch.manual_seed(1)
    torch.set_num_threads(args.threads)
    reader = Reader(args.encoder, args.weights)
    course = list(lessons(reader, args.sources, args.length))
    print(f"{len(course)} windows", flush=True)
    pretrained = list(reader.encoder.parameters())
    known = {id(parameter) for parameter in pretrained}
    added = [parameter for parameter in reader.parameters() if id(parameter) not in known]
    optimizer = torch.optim.AdamW([{"params": pretrained}, {"params": added}], weight_decay=0.01)
    began, running = time.monotonic(), None
    for step, batch in enumerate(batches(course, args.batch)):
        done = (time.monotonic() - began) / (60 * args.minutes)
        if done >= 1:
            break
        for group, rate in zip(optimizer.param_groups, (args.rate, 10 * args.rate), strict=True):
            group["lr"] = rate * min(1, step / 100) * (1 - done)
        reader.train()
        scores = reader.read([item.window for item in batch])
        loss = torch.stack([item.loss(row) for item, row in zip(batch, scores, strict=True)]).mean()
        loss.backward()
        torch.nn.utils.clip_grad_norm_(reader.parameters(), 1.0)
        optimizer.step()
        optimizer.zero_grad()
        running = loss.item() if running is None else 0.98 * running + 0.02 * loss.item()
        if step % 150 == 149:
            print(f"step {step + 1}, {done:.0%} of the time, loss {running:.3f}", flush=True)
            torch.save(reader.state_dict(), args.out.with_suffix(".part"))
    torch.save(reader.state_dict(), args.out)
    print(f"{step} steps, {step * args.batch / len(course):.1f} times through the texts")


if __name__ == "__main__":
    main()
