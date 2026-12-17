"""Classify pair-counting answers and compare groups in the practical study.

Author: ANDREW NGAO KIMENYE (Independent Researcher — Kenya)
License: MIT License

The classifier checks a wrong answer against the counts produced by
neighbouring counting models. It reports the first matching category in this
order:

1. correct
2. order confusion            (ordered vs unordered)
3. repetition confusion       (self-pairs included vs excluded)
4. order and repetition confusion
5. off-by-one item count      (the right model applied to x - 1 or x + 1 items)
6. parity rounding            (an even count's half-step rounded to a whole mark)
7. blank / unclassified

Some wrong values belong to more than one category. For example, with
unordered distinct pairs, x(x + 1)/2 is both "repetition included" and
"used x + 1 items". The fixed order reports the first match, so treat the
categories as hypotheses about the error, not proof of the learner's reasoning.
Interviews or written working are needed to confirm the cause.
"""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from dataclasses import dataclass
from math import sqrt
from pathlib import Path
from statistics import mean, stdev

from positional_index import half_step_position


@dataclass(frozen=True)
class Item:
    """One quiz item: x items, whether order matters, whether repetition is allowed."""

    x: int
    ordered: bool
    repetition: bool


def count(x: int, ordered: bool, repetition: bool) -> int:
    """Return the number of two-item selections under a counting model."""
    if x < 0:
        raise ValueError("x must be nonnegative")
    if ordered:
        return x * x if repetition else x * (x - 1)
    return x * (x + 1) // 2 if repetition else x * (x - 1) // 2


def classify(item: Item, answer: int | None) -> str:
    """Return the error category for one learner answer."""
    if answer is None:
        return "blank"
    x, o, r = item.x, item.ordered, item.repetition
    if answer == count(x, o, r):
        return "correct"
    if answer == count(x, not o, r):
        return "order confusion"
    if answer == count(x, o, not r):
        return "repetition confusion"
    if answer == count(x, not o, not r):
        return "order and repetition confusion"
    if x > 1 and answer in (count(x - 1, o, r), count(x + 1, o, r)):
        return "off-by-one item count"
    if not o:
        # The unordered count is x times a half-step coordinate:
        # P(x) = (x - 1)/2 without repetition, P(x) + 1 = (x + 1)/2 with it.
        position = half_step_position(x) + (1 if r else 0)
        if position.denominator == 2:
            low, high = position.numerator // 2, position.numerator // 2 + 1
            if answer in (x * low, x * high):
                return "parity rounding"
    return "unclassified"


# Items in CLASSROOM-STUDY.md, in quiz order.
STUDY_ITEMS = (
    Item(8, ordered=False, repetition=False),  # q1: 28
    Item(5, ordered=False, repetition=True),   # q2: 15
    Item(4, ordered=True, repetition=True),    # q3: 16
    Item(6, ordered=True, repetition=False),   # q4: 30
)


def hedges_g(a: list[float], b: list[float]) -> float | None:
    """Return Hedges' g for group B minus group A, or None if it is undefined."""
    na, nb = len(a), len(b)
    if na < 2 or nb < 2:
        return None
    pooled = sqrt(((na - 1) * stdev(a) ** 2 + (nb - 1) * stdev(b) ** 2) / (na + nb - 2))
    if pooled == 0:
        return None
    correction = 1 - 3 / (4 * (na + nb) - 9)
    return correction * (mean(b) - mean(a)) / pooled


def analyze(path: Path) -> None:
    """Print error categories per item and effect sizes for score and time."""
    items = tuple(f"q{i}" for i in range(1, len(STUDY_ITEMS) + 1))
    tallies = {"A": [Counter() for _ in items], "B": [Counter() for _ in items]}
    scores = {"A": [], "B": []}
    times = {"A": [], "B": []}
    with path.open(newline="", encoding="utf-8-sig") as stream:
        for row in csv.DictReader(stream):
            group = row["group"].strip()
            if group not in tallies:
                raise ValueError(f"unknown group {group!r}")
            answers = [int(v) if v.strip() else None for v in (row[q] for q in items)]
            labels = [classify(it, ans) for it, ans in zip(STUDY_ITEMS, answers)]
            for tally, label in zip(tallies[group], labels):
                tally[label] += 1
            scores[group].append(labels.count("correct"))
            times[group].append(int(row["seconds"]))

    for group in ("A", "B"):
        print(f"Group {group} (n={len(scores[group])})")
        for name, tally in zip(items, tallies[group]):
            errors = {k: v for k, v in tally.items() if k != "correct"}
            detail = ", ".join(f"{k} ({v})" for k, v in sorted(errors.items())) or "none"
            print(f"  {name}: {detail}")
    for label, data in (("score", scores), ("seconds", times)):
        g = hedges_g(data["A"], data["B"])
        shown = f"{g:+.2f}" if g is not None else "undefined (need n >= 2 per group and nonzero spread)"
        print(f"Hedges' g, B minus A, {label}: {shown}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Classify quiz errors and report effect sizes.")
    parser.add_argument("csv_file", type=Path)
    args = parser.parse_args()
    try:
        analyze(args.csv_file)
    except (OSError, ValueError, KeyError, csv.Error) as error:
        parser.error(str(error))
