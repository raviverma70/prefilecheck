"""Make labelled name pairs for the model. The rules are explained in ml/README.md.

The pairs are made up by code. They do not come from real documents.
Run from the project folder: python ml/make_pairs.py
"""

import csv
import random
import re
from itertools import combinations
from pathlib import Path

from split_names import split_names

OUTPUT = Path(__file__).parent / "data" / "pairs.csv"
COLUMNS = ["name_a", "name_b", "label", "rule", "split"]

# Common first names, one spelling each. Never add both Meena and Mina here:
# the script would then call them different names.
NAMES = """
Abhay Ajay Ajit Amit Anil Anita Arun Asha Aziz Babita Deepak Deepti Dinesh
Farhan Farhana Firoz Ganesh Geeta Imran Irfan Javed Kalim Karan Kavita Kiran
Leena Mahesh Manoj Meena Mohan Mohit Mukesh Naresh Naved Neha Nikhil Nisha
Nitin Pooja Poonam Rajesh Rakesh Ramesh Rani Ravi Reena Rohan Rohit Salim
Sarita Saroj Savita Seeta Shabana Shabnam Sohan Sumit Sunil Sunita Suresh
Sushil Tarun Usha Varun Veena Vijay Vikas Vinay Vivek Zakir Zoya
""".split()

# Different names that look close. These are the hard cases: the page calls
# Ravi / Rani a spelling difference today, and the model should learn not to.
LOOKALIKES = [
    ("Ravi", "Rani"), ("Amit", "Ajit"), ("Amit", "Sumit"), ("Anil", "Sunil"),
    ("Sunil", "Sushil"), ("Mohan", "Rohan"), ("Mohan", "Sohan"), ("Rohan", "Sohan"),
    ("Rohit", "Mohit"), ("Kavita", "Savita"), ("Kavita", "Babita"), ("Savita", "Sarita"),
    ("Anita", "Sunita"), ("Ramesh", "Rakesh"), ("Rajesh", "Rakesh"), ("Ramesh", "Rajesh"),
    ("Suresh", "Naresh"), ("Mahesh", "Ramesh"), ("Mahesh", "Mukesh"), ("Dinesh", "Ganesh"),
    ("Vijay", "Vinay"), ("Ajay", "Abhay"), ("Ajay", "Vijay"), ("Pooja", "Poonam"),
    ("Asha", "Usha"), ("Asha", "Nisha"), ("Neha", "Nisha"), ("Geeta", "Seeta"),
    ("Meena", "Reena"), ("Reena", "Veena"), ("Meena", "Leena"), ("Kiran", "Karan"),
    ("Deepak", "Deepti"), ("Vikas", "Vivek"), ("Imran", "Irfan"), ("Salim", "Kalim"),
    ("Shabana", "Shabnam"), ("Farhan", "Farhana"), ("Manoj", "Saroj"), ("Arun", "Varun"),
    ("Varun", "Tarun"), ("Javed", "Naved"), ("Nitin", "Nikhil"),
]

# One name written two ways in English letters: (rule name, find, replace with).
# (?<=...) and (?!...) look at the letters beside a match without changing them.
SPELLING_RULES = [
    ("ee-to-i", r"ee", "i"),                                   # Deepak -> Dipak
    ("i-to-ee", r"(?<=[^aeiou])i(?![aeiou])", "ee"),           # Salim -> Saleem
    ("oo-to-u", r"oo", "u"),                                   # Pooja -> Puja
    ("u-to-oo", r"(?<=[^aeiou])u(?![aeiou])", "oo"),           # Arun -> Aroon
    ("a-to-aa", r"(?<=[^aeiou])a(?=[^aeiou])", "aa"),          # Rajesh -> Raajesh
    ("v-to-w", r"v", "w"),                                     # Javed -> Jawed
    ("sh-to-s", r"sh", "s"),                                   # Shabana -> Sabana
    ("f-to-ph", r"f", "ph"),                                   # Irfan -> Irphan
    ("z-to-j", r"z", "j"),                                     # Firoz -> Firoj
    ("double-letter", r"(?<=[aiu])([bdklmnpt])(?=[aeiu])", r"\1\1"),  # Anil -> Annil
]

# A rule can land on a name of its own. Nisa is not a spelling of Nisha.
# Joya (from Zoya) and Raavi (from Ravi) were found by reading the file on Day 3.
OWN_NAMES = {"Nisa", "Joya", "Raavi"}


def spellings(name: str) -> list[tuple[str, str]]:
    """Return (new spelling, rule) for each rule that fits. One change at a time."""
    found = []
    for rule, find, replace in SPELLING_RULES:
        # count=1 changes only the first match, like a single slip in one document.
        new = re.sub(find, replace, name.lower(), count=1).capitalize()
        if new != name and new not in NAMES and new not in OWN_NAMES:
            found.append((new, rule))
    return found


def make_pairs(seed: int = 7) -> list[dict[str, str]]:
    """Return as many "different" pairs as "spelling" pairs, in train and in test."""
    side = split_names(NAMES, LOOKALIKES)

    # Shuffle all easy pairs. A fixed seed gives the same file every time,
    # so a changed score later means the code changed, not the luck.
    known = {frozenset(pair) for pair in LOOKALIKES}
    others = [pair for pair in combinations(NAMES, 2) if frozenset(pair) not in known]
    random.Random(seed).shuffle(others)

    rows = []
    for split in ("train", "test"):
        names = [name for name in NAMES if side[name] == split]
        spelling = [(name, new, "spelling", rule, split) for name in names for new, rule in spellings(name)]
        lookalike = [(a, b, "different", "look-alike", split) for a, b in LOOKALIKES if side[a] == split]
        # Both names must be on this side, or a test name would leak into train.
        easy = [(a, b, "different", "random", split) for a, b in others if side[a] == side[b] == split]
        needed = len(spelling) - len(lookalike)
        rows += spelling + lookalike + easy[:needed]

    return [dict(zip(COLUMNS, row)) for row in rows]


def count_rules(pairs: list[dict[str, str]]) -> dict[str, int]:
    """Day 2 task for Ravi: see docs/DAY_02.md."""
    return {}


def main() -> None:
    pairs = make_pairs()
    OUTPUT.parent.mkdir(exist_ok=True)
    with OUTPUT.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(pairs)

    spelling = sum(pair["label"] == "spelling" for pair in pairs)
    print(f"{len(pairs)} made-up pairs: {spelling} spelling, {len(pairs) - spelling} different")
    for split in ("train", "test"):
        print(f"  {split}: {sum(pair['split'] == split for pair in pairs)}")
    for rule, count in count_rules(pairs).items():
        print(f"  {rule}: {count}")


if __name__ == "__main__":
    main()
