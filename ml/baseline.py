"""Score today's page rule on the test pairs, so that the model has a number to beat.

Run from the project folder: python ml/baseline.py
"""

import csv

from features import edit_distance, longest
from make_pairs import OUTPUT

LABELS = ["spelling", "different"]


def load_pairs(split: str) -> list[dict[str, str]]:
    """Read the "train" or the "test" pairs from data/pairs.csv."""
    with OUTPUT.open(newline="", encoding="utf-8") as file:
        return [pair for pair in csv.DictReader(file) if pair["split"] == split]


def page_rule(a: str, b: str) -> str:
    """Same rule as closeSpelling in lib/names.ts, for two single names that are not equal.

    test/baseline.test.ts scores the real page code on the same pairs. If the
    two rules stop agreeing, one of the two tests fails.
    """
    length = longest(a, b)
    if length < 3:
        return "different"
    allowed = 2 if length >= 8 else 1
    return "spelling" if edit_distance(a, b) <= allowed else "different"


def count_answers(pairs: list[dict[str, str]], rule) -> dict[tuple[str, str], int]:
    """Count each (label, answer). This is called a confusion matrix.

    `rule` is any function that takes two names and returns a label, so the
    model can be scored by the same code on Day 6.
    """
    counts = {(label, answer): 0 for label in LABELS for answer in LABELS}
    for pair in pairs:
        # The rule gets only the names. The label is used after it has answered.
        answer = rule(pair["name_a"], pair["name_b"])
        counts[pair["label"], answer] += 1
    return counts


def accuracy(counts: dict[tuple[str, str], int]) -> float:
    """Share of pairs where the answer equals the label."""
    total = sum(counts.values())
    if total == 0:
        return 0.0
    return sum(counts[label, label] for label in LABELS) / total


def spelling_trust(counts: dict[tuple[str, str], int]) -> float:
    """Day 5 task for Ravi: see docs/DAY_05.md."""
    return 0.0


def main() -> None:
    test = load_pairs("test")
    counts = count_answers(test, page_rule)
    print(f"Page rule on {len(test)} made-up test pairs")
    print(f"{'label':12}{'page: spelling':>16}{'page: different':>17}")
    for label in LABELS:
        print(f"{label:12}{counts[label, 'spelling']:16}{counts[label, 'different']:17}")
    print(f"Accuracy: {accuracy(counts):.1%}")

    # Show mistakes from train only. If we read the test mistakes and then build
    # the model around them, the test score is no longer fair.
    wrong = [pair for pair in load_pairs("train") if page_rule(pair["name_a"], pair["name_b"]) != pair["label"]]
    print(f"\nMistakes on train pairs: {len(wrong)}. The first five of each label:")
    for label in LABELS:
        names = [f"{pair['name_a']} / {pair['name_b']}" for pair in wrong if pair["label"] == label]
        print(f"  {label}: {', '.join(names[:5])}")


if __name__ == "__main__":
    main()
