"""How good are a reader's marks? Against marks by three large models, and against questions people asked."""

from __future__ import annotations

import argparse
import json
import math
import re
import statistics
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, replace
from pathlib import Path

import torch
from sklearn.metrics import average_precision_score, roc_auc_score

from reader import Reader, Scored, Span, Text, score

JOINS = re.compile(r"[ \w`*'’-]*")
"""What may stand between two marked words of one phrase."""


def phrases(text: str, words: Sequence[Scored], least: float) -> list[Span]:
    """Runs of words with a probability of at least `least`, with at most one other word in between."""
    found: list[Span] = []
    last = -3
    for index, scored in enumerate(words):
        if scored.odds < least or scored.word.is_function_word:
            continue
        span = scored.word.span
        if index - last <= 2 and JOINS.fullmatch(text, found[-1].end, span.start):
            found[-1] = replace(found[-1], end=span.end)
        else:
            found.append(span)
        last = index
    return found


@dataclass(frozen=True)
class Vote:
    """A place and how many of three large models marked it."""

    span: Span
    readers: int


@dataclass(frozen=True)
class VotedText:
    text: Text
    votes: tuple[Vote, ...]

    def readers(self, span: Span) -> int:
        """The most readers that agree on a place `span` meets."""
        return max((vote.readers for vote in self.votes if vote.span.meets(span)), default=0)


def read_voted(path: Path) -> list[VotedText]:
    rows = [json.loads(line) for line in path.open()]
    return [
        VotedText(
            Text(row["id"], row["text"], complete=True),
            tuple(Vote(Span(start, end), readers) for start, end, readers in row["votes"]),
        )
        for row in rows
    ]


def check_votes(reader: Reader, texts: Sequence[VotedText], counts: Iterable[int], length: int) -> None:
    """Prints how many of the reader's phrases the large models marked too."""
    read = [(voted, score(reader, voted.text, length)) for voted in texts]
    content = [(voted, scored) for voted, words in read for scored in words if not scored.word.is_function_word]
    truth = [voted.readers(scored.word.span) >= 2 for voted, scored in content]
    odds = [scored.odds for _, scored in content]
    print(f"words: AUC {roc_auc_score(truth, odds):.3f}, average precision {average_precision_score(truth, odds):.3f}")
    steps = sorted(odds, reverse=True)
    for count in counts:
        low, high = 0, len(steps) - 1
        while low < high:
            middle = (low + high) // 2
            if sum(len(phrases(voted.text.text, words, steps[middle])) for voted, words in read) >= count:
                high = middle
            else:
                low = middle + 1
        least = steps[low]
        marked = [(voted, phrases(voted.text.text, words, least)) for voted, words in read]
        report(marked, least)


def report(marked: Sequence[tuple[VotedText, list[Span]]], least: float) -> None:
    agreed = [voted.readers(span) for voted, spans in marked for span in spans]
    words = sum(len(voted.text.text.split()) for voted, _ in marked)
    places = [(vote, spans) for voted, spans in marked for vote in voted.votes]

    def found(readers: int) -> float:
        hits = [any(vote.span.meets(span) for span in spans) for vote, spans in places if vote.readers >= readers]
        return statistics.mean(hits)

    print(
        f"probability {least:.2f}: {len(agreed)} phrases, {1000 * len(agreed) / words:.1f} per 1,000 words; "
        f"marked by one or more {statistics.mean(n >= 1 for n in agreed):.0%}, by two or more "
        f"{statistics.mean(n >= 2 for n in agreed):.0%}; finds {found(2):.0%} of what two agree on, "
        f"{found(3):.0%} of what all three agree on"
    )


@dataclass(frozen=True)
class Question:
    """A text, the phrase a person asked about, and phrases of the same form in the same line."""

    text: Text
    asked: Span
    others: tuple[Span, ...]


def read_questions(path: Path) -> list[Question]:
    questions = []
    for line in path.open():
        row = json.loads(line)
        cut = max(0, len(row["text"]) - 9000)
        item = row["items"][0]
        move = lambda span: Span(span[0] - cut, span[1] - cut)  # noqa: E731
        questions.append(
            Question(
                Text(str(row["id"]), row["text"][cut:], complete=True),
                move(item["span"]),
                tuple(move(span) for span in item["controls"]),
            )
        )
    return questions


def check_questions(reader: Reader, questions: Sequence[Question], shares: Iterable[float], length: int) -> None:
    """Prints how often the reader marks the phrase asked about, and how often the others."""
    read = [(question, score(reader, question.text, length)) for question in questions]
    for share in shares:
        gains, asked, others = [], [], []
        for question, words in read:
            odds = sorted((w.odds for w in words if not w.word.is_function_word), reverse=True)
            least = odds[max(0, round(share * len(words)) - 1)]
            marked = [w.word.span for w in words if w.odds >= least and not w.word.is_function_word]
            hit = lambda span, marked=marked: any(span.meets(mark) for mark in marked)  # noqa: E731
            asked.append(float(hit(question.asked)))
            others.append(statistics.mean(float(hit(span)) for span in question.others))
            gains.append(asked[-1] - others[-1])
        error = 1.96 * statistics.pstdev(gains) / math.sqrt(len(gains))
        print(
            f"{share:.0%} of words marked: asked {statistics.mean(asked):.0%}, others {statistics.mean(others):.0%}, "
            f"difference {100 * statistics.mean(gains):.0f} ± {100 * error:.0f} points, {len(gains)} questions"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("encoder", type=Path)
    parser.add_argument("weights", type=Path)
    parser.add_argument("--voted", type=Path)
    parser.add_argument("--questions", type=Path, nargs="*", default=[])
    parser.add_argument("--length", type=int, default=512)
    parser.add_argument("--threads", type=int, default=2)
    args = parser.parse_args()
    torch.set_num_threads(args.threads)
    reader = Reader(args.encoder, args.weights).eval()
    if args.voted:
        check_votes(reader, read_voted(args.voted), (50, 100, 200, 340), args.length)
    if args.questions:
        questions = [question for path in args.questions for question in read_questions(path)]
        check_questions(reader, questions, (0.03, 0.06, 0.10), args.length)


if __name__ == "__main__":
    main()
