# Day 3

**Date:** 30 December 2026

**Built:**
- `ml/check_pairs.py` checks the pairs for duplicates, wrong labels, and names that are in both train and test.
- `ml/split_names.py` puts each name in train or test. Look-alike names such as Ravi and Rani stay on the same side.
- `ml/make_pairs.py` now writes a `split` column. The file has 288 made-up pairs: 180 train and 108 test, half `spelling` and half `different` on each side.

**Mistakes found:** reading the Day 2 file by eye showed two wrong labels. Zoya / Joya and Ravi / Raavi were called `spelling`, but Joya and Raavi are names of their own. Both are now in `OWN_NAMES`. The Day 2 file had no duplicates.

**Read first:** `ml/check_pairs.py`, starting with `sound_key`. Then `split_names` in `ml/split_names.py`. Be able to explain:
- why the split is by name and not by pair
- why Ravi and Rani must be on the same side
- why the tests plant mistakes on purpose

**Still open:**
- Day 1: `oddOneOut` in `lib/check.ts`. The commit "Find the one document that differs" changed only `docs/DAY_01.md`, so the function still returns `null`. Write it, then remove the `skip` option from the "odd one out" test in `test/check.test.ts` and run `npm test`. Before you commit, `git status` should list both files.
- Day 2: `count_rules` in `ml/make_pairs.py`. The steps are in `docs/DAY_02.md`.

**Your task:** write `find_self_pairs` in `ml/check_pairs.py`. It finds pairs where both names are the same, because such a pair teaches the model nothing.
1. Start with an empty list called `problems`.
2. For each pair, compare the two names after `.strip().lower()`, so that `Ravi` and `RAVI ` count as the same.
3. If they are equal, add a short sentence to `problems`. Return the list at the end.
4. Add `("same name twice", find_self_pairs)` to `CHECKS`.
5. In `ml/test_check_pairs.py`, remove the `@unittest.skip(...)` line above `test_finds_self_pairs`.
6. Run `python -m unittest discover -s ml`, then `python ml/check_pairs.py`.

**Next:** turn each pair into numbers the model can use: edit distance, shared letters, sound and length.
