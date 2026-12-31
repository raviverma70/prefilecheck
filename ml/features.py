"""Turn a pair of names into numbers, because a model can only learn from numbers.

Run from the project folder: python ml/features.py
It prints the average of each number for the train pairs.
"""

import csv
import re
from collections import Counter

from make_pairs import OUTPUT


def clean(name: str) -> str:
    """Small letters only, so that "RAVI " and "Ravi" give the same numbers."""
    return re.sub(r"[^a-z]", "", name.lower())


def edit_distance(a: str, b: str) -> int:
    """The fewest letters to add, remove or change. Same method as editDistance in lib/names.ts."""
    a, b = clean(a), clean(b)
    row = list(range(len(b) + 1))  # from an empty name to b: add every letter
    for i, x in enumerate(a, start=1):
        next_row = [i]
        for j, y in enumerate(b, start=1):
            remove = row[j] + 1
            add = next_row[j - 1] + 1
            change = row[j - 1] + (x != y)  # costs nothing when the letters are equal
            next_row.append(min(remove, add, change))
        row = next_row
    return row[-1]


def shared_letters(a: str, b: str) -> float:
    """Share of letters found in both names, in any order: 0 is none, 1 is all."""
    a, b = clean(a), clean(b)
    if not a or not b:
        return 0.0
    both = Counter(a) & Counter(b)  # & keeps the smaller count of each letter
    # Times 2, because each shared letter is in both names.
    return 2 * sum(both.values()) / (len(a) + len(b))


# Soundex, an old public method: letters that sound alike get the same digit.
SOUNDEX_GROUPS = {"bfpv": "1", "cgjkqsxz": "2", "dt": "3", "l": "4", "mn": "5", "r": "6"}
SOUNDEX_DIGIT = {letter: digit for letters, digit in SOUNDEX_GROUPS.items() for letter in letters}


def soundex(name: str) -> str:
    """First letter and three digits: Deepak and Dipak both give D120."""
    name = clean(name)
    if not name:
        return ""
    code = name[0].upper()
    last = SOUNDEX_DIGIT.get(name[0], "")
    for letter in name[1:]:
        if letter in "hw":
            continue  # Soundex rule: h and w do not separate two equal sounds
        digit = SOUNDEX_DIGIT.get(letter, "")  # a, e, i, o, u and y have no digit
        if digit != last:
            code += digit
        last = digit
    return code[:4].ljust(4, "0")


def same_sound(a: str, b: str) -> int:
    """1 when the Soundex codes are equal, else 0.

    We do not use sound_key from check_pairs.py. It undoes the rules that made
    the pairs, so it would give the model the answer.
    """
    return int(soundex(a) != "" and soundex(a) == soundex(b))


def longest(a: str, b: str) -> int:
    """Length of the longer name. One changed letter matters more in a short name."""
    return max(len(clean(a)), len(clean(b)))


def length_gap(a: str, b: str) -> int:
    """How many letters longer one name is than the other."""
    return abs(len(clean(a)) - len(clean(b)))


def same_first_letter(a: str, b: str) -> int:
    """Day 4 task for Ravi: see docs/DAY_04.md."""
    return 0


# The model will see the numbers in this order.
FEATURES = {
    "edit_distance": edit_distance,
    "shared_letters": shared_letters,
    "same_sound": same_sound,
    "longest": longest,
    "length_gap": length_gap,
}


def pair_features(a: str, b: str) -> dict[str, float]:
    """Return every feature of one pair. It sees only the names, never the label or the rule."""
    return {title: feature(a, b) for title, feature in FEATURES.items()}


def averages(pairs: list[dict[str, str]], label: str) -> dict[str, float]:
    """The average of each feature over the pairs with this label."""
    rows = [pair_features(pair["name_a"], pair["name_b"]) for pair in pairs if pair["label"] == label]
    return {title: sum(row[title] for row in rows) / len(rows) for title in FEATURES}


def main() -> None:
    with OUTPUT.open(newline="", encoding="utf-8") as file:
        # Train only. If we chose features by looking at test, the test score would not be fair.
        train = [pair for pair in csv.DictReader(file) if pair["split"] == "train"]

    spelling, different = averages(train, "spelling"), averages(train, "different")
    print(f"Averages over {len(train)} made-up train pairs")
    print(f"{'':16}{'spelling':>10}{'different':>11}")
    for title in FEATURES:
        print(f"{title:16}{spelling[title]:10.2f}{different[title]:11.2f}")


if __name__ == "__main__":
    main()
