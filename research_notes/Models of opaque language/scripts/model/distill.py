"""Let a large reader score every word of unmarked texts, as lessons for a smaller one."""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import torch

from reader import LONGEST, Reader, read_texts

LEAST = 0.003
"""Probabilities below this are left out and read as 0."""


@torch.no_grad()
def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("encoder", type=Path)
    parser.add_argument("weights", type=Path)
    parser.add_argument("texts", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--length", type=int, default=512)
    parser.add_argument("--batch", type=int, default=8)
    parser.add_argument("--threads", type=int, default=2)
    args = parser.parse_args()
    torch.set_num_threads(args.threads)
    reader = Reader(args.encoder, args.weights).eval()
    texts = [text for text in read_texts(args.texts) if not text.held_out]
    pieces = [(i, window) for i, text in enumerate(texts) for window in reader.windows(text, args.length)]
    pieces.sort(key=lambda piece: len(piece[1].ids))
    odds: list[dict[int, float]] = [{} for _ in texts]
    began = time.monotonic()
    for start in range(0, len(pieces), args.batch):
        batch = pieces[start : start + args.batch]
        for (owner, window), scores in zip(batch, reader.read([window for _, window in batch]), strict=True):
            for word, p in zip(window.words, torch.sigmoid(scores).tolist(), strict=True):
                if p > LEAST:
                    odds[owner][word.span.start] = round(p, 3)
        if start % (100 * args.batch) == 0:
            print(f"{start} of {len(pieces)} windows, {time.monotonic() - began:.0f} s", flush=True)
    with args.out.open("w") as out:
        for text, found in zip(texts, odds, strict=True):
            row = {"id": text.id, "text": text.text[:LONGEST], "full": True, "soft": found}
            out.write(json.dumps(row) + "\n")


if __name__ == "__main__":
    main()
