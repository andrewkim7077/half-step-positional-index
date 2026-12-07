"""Summarize the classroom comparison quiz from a CSV of anonymous responses."""

import argparse
from collections import Counter
import csv
from pathlib import Path
from statistics import mean, median

ANSWERS = (28, 15, 16, 30)
ITEMS = tuple(f"q{i}" for i in range(1, len(ANSWERS) + 1))


def summarize(path: Path) -> None:
    """Validate all rows and print aggregate results for groups A and B."""
    groups = {"A": [], "B": []}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        required = {"participant_id", "group", "seconds", *ITEMS}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("CSV is missing required columns")
        for row in reader:
            try:
                participant = row["participant_id"].strip()
                group = row["group"].strip()
                seconds = int(row["seconds"])
                values = tuple(row[item].strip() for item in ITEMS)
                answers = tuple(int(value) if value else None for value in values)
                if not participant or participant in seen or group not in groups or not 0 <= seconds <= 300:
                    raise ValueError("invalid ID, group or elapsed time")
            except (ValueError, TypeError, AttributeError) as error:
                raise ValueError(f"line {reader.line_num}: {error}") from error
            seen.add(participant)
            groups[group].append((seconds, answers))

    for group, responses in groups.items():
        if not responses:
            print(f"Group {group}: no responses")
            continue
        scores = [
            sum(actual == expected for actual, expected in zip(answers, ANSWERS))
            for _, answers in responses
        ]
        duration = median(seconds for seconds, _ in responses)
        print(f"Group {group}: n={len(responses)}, mean={mean(scores):.2f}/4, median={duration:g}s")
        for index, expected in enumerate(ANSWERS):
            errors = Counter(
                str(answers[index]) if answers[index] is not None else "blank"
                for _, answers in responses if answers[index] != expected
            )
            detail = ", ".join(f"{value} ({count})" for value, count in errors.most_common())
            print(f"  {ITEMS[index]} errors: {detail or 'none'}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    args = parser.parse_args()
    try:
        summarize(args.csv_file)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
