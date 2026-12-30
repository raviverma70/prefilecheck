"""Check data/pairs.csv by hand-written rules before a model learns from it.

Each check returns a list of problems in plain words. An empty list means it found none.
Run from the project folder: python ml/check_pairs.py
"""

import csv
import re
import sys

from make_pairs import NAMES, OUTPUT, OWN_NAMES

# Spellings that usually stand for the same sound. Order matters: "ee" must
# become "i" before double letters are removed, or Deepak would turn into Depak.
SAME_SOUND = [("ph", "f"), ("sh", "s"), ("w", "v"), ("z", "j"), ("ee", "i"), ("oo", "u")]


def sound_key(name: str) -> str:
    """Return one simple form for all spellings of a name: Deepak and Dipak both give dipak."""
    key = name.lower()
    for find, replace in SAME_SOUND:
        key = key.replace(find, replace)
    return re.sub(r"(.)\1", r"\1", key)  # aa -> a, nn -> n


def find_duplicates(pairs: list[dict[str, str]]) -> list[str]:
    """The same two names must not appear twice, in either order."""
    seen = set()
    problems = []
    for pair in pairs:
        names = frozenset([pair["name_a"], pair["name_b"]])  # a set has no order
        if names in seen:
            problems.append(f"{pair['name_a']} / {pair['name_b']} appears twice")
        seen.add(names)
    return problems


def find_wrong_labels(pairs: list[dict[str, str]]) -> list[str]:
    """Compare each label with what the sound and our name lists say."""
    known_names = set(NAMES) | OWN_NAMES
    problems = []
    for pair in pairs:
        a, b = pair["name_a"], pair["name_b"]
        same_sound = sound_key(a) == sound_key(b)
        both_known = a in known_names and b in known_names
        if pair["label"] == "spelling" and (both_known or not same_sound):
            problems.append(f"{a} / {b} is labelled spelling, but looks like two names")
        # Nisha / Nisa sound the same here but are known to be two names, so they may be "different".
        if pair["label"] == "different" and same_sound and not both_known:
            problems.append(f"{a} / {b} is labelled different, but looks like one name")
    return problems


def find_shared_names(pairs: list[dict[str, str]]) -> list[str]:
    """No name may be in both train and test. The sound key also catches a new spelling of it."""
    first_side = {}
    problems = []
    for pair in pairs:
        for name in (pair["name_a"], pair["name_b"]):
            if first_side.setdefault(sound_key(name), pair["split"]) != pair["split"]:
                problems.append(f"{name} is in both train and test")
    return problems


def find_self_pairs(pairs: list[dict[str, str]]) -> list[str]:
    """Day 3 task for Ravi: see docs/DAY_03.md."""
    return []


CHECKS = [
    ("duplicates", find_duplicates),
    ("wrong labels", find_wrong_labels),
    ("names in both train and test", find_shared_names),
]


def main() -> None:
    with OUTPUT.open(newline="", encoding="utf-8") as file:
        pairs = list(csv.DictReader(file))

    print(f"Checked {len(pairs)} made-up pairs")
    total = 0
    for title, check in CHECKS:
        problems = check(pairs)
        total += len(problems)
        print(f"  {title}: {len(problems)}")
        for problem in problems:
            print(f"    {problem}")
    if total:
        sys.exit(1)  # lets other tools see that the check failed


if __name__ == "__main__":
    main()
