# Day 4

**Date:** 31 December 2026

**Built:** `ml/features.py`, which turns a pair of names into five numbers: edit distance, shared letters, same sound, longest name and length gap. These numbers are called features.

Averages over the 180 made-up train pairs, from `python ml/features.py`:

| Feature | `spelling` | `different` |
|---|---|---|
| `edit_distance` | 1.44 | 3.58 |
| `shared_letters` | 0.82 | 0.48 |
| `same_sound` | 0.90 | 0.02 |
| `longest` | 5.98 | 5.40 |
| `length_gap` | 0.92 | 0.68 |

**Read first:** `ml/features.py`, starting with `shared_letters`, then `soundex`, then `pair_features`. Leave `edit_distance` for last and work out Ravi / Rani on paper. Be able to explain:
- why edit distance alone can't separate Ravi / Rani from Deepak / Dipak
- why `sound_key` from Day 3 is not a feature (it undoes the rules that made the pairs, so it gives away the answer)
- why the averages use only train pairs

**Still open, do these first:**
- Day 1: `oddOneOut` in `lib/check.ts`. The steps are in `docs/DAY_01.md`.
- Day 2: `count_rules` in `ml/make_pairs.py`. The steps are in `docs/DAY_02.md`.
- Day 3: `find_self_pairs` in `ml/check_pairs.py`. The steps are in `docs/DAY_03.md`.

**Your task:** write `same_first_letter` in `ml/features.py`. A different first letter often means a different name, as in Mohan / Rohan.
1. Call `clean` on both names, as `shared_letters` does.
2. If either name is empty, return 0. Otherwise `a[0]` would crash.
3. Return 1 if the first letters are equal, else 0.
4. Add `"same_first_letter": same_first_letter` to the end of `FEATURES`.
5. In `ml/test_features.py`, remove the `@unittest.skip(...)` line above `test_same_first_letter`.
6. Run `python -m unittest discover -s ml`, then `python ml/features.py`. Is the new average different for the two labels?

**Next:** the baseline. We score today's page rules on the test pairs, so that the model has a number to beat.
