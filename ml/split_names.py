"""Decide which names go to train and which to test. Used by make_pairs.py.

If Ravi / Ravee is in train and Ravi / Rawi is in test, the model has already met
Ravi, and its test score looks better than it is. So each name goes to one side only.
"""

import random


def name_families(names: list[str], lookalikes: list[tuple[str, str]]) -> list[list[str]]:
    """Group names joined by look-alike pairs: Amit-Ajit and Amit-Sumit give one family of three."""
    family = {name: [name] for name in names}
    for a, b in lookalikes:
        if family[a] is not family[b]:
            family[a].extend(family[b])
            for name in family[b]:
                family[name] = family[a]

    # Names in one family point to the same list, so keep each list once.
    unique = []
    for name in names:
        if name == family[name][0]:
            unique.append(family[name])
    return unique


def split_names(
    names: list[str], lookalikes: list[tuple[str, str]], test_share: float = 0.3, seed: int = 7
) -> dict[str, str]:
    """Return "train" or "test" for each name. Families stay whole, so no look-alike pair is lost."""
    families = name_families(names, lookalikes)
    random.Random(seed).shuffle(families)

    side = {}
    test_count = 0
    for family in families:
        # Fill test first. A family that would make it too big goes to train.
        fits = test_count + len(family) <= test_share * len(names)
        if fits:
            test_count += len(family)
        for name in family:
            side[name] = "test" if fits else "train"
    return side
