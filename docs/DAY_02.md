# Day 2

**Date:** 29 December 2026

**Built:** `ml/make_pairs.py`, which makes 292 made-up name pairs for the model: 146 `spelling` and 146 `different`. The rules for each label are in `ml/README.md`.

**Read first:** `ml/make_pairs.py`, starting with `spellings`. Be able to explain:
- why Ravi / Rani needs the label `different`, though only one letter changes
- why both labels have the same number of pairs
- why the random numbers use a fixed seed

**Still open from Day 1:** `oddOneOut` in `lib/check.ts` still returns `null` every time. Do this first. The steps are in `docs/DAY_01.md`. When it is written, remove the `skip` option from the "odd one out" test in `test/check.test.ts` and run `npm test`.

**Your task:** write `count_rules` in `ml/make_pairs.py`. It counts how many pairs each rule made.
1. Start with an empty dictionary.
2. Go through `pairs`. For each pair, add 1 to the count for `pair["rule"]`. `counts.get(rule, 0)` helps the first time a rule appears.
3. Return the dictionary.
4. In `ml/test_make_pairs.py`, remove the `@unittest.skip(...)` line above `test_count_rules`.
5. Run `python -m unittest discover -s ml`, then `python ml/make_pairs.py`. The script now prints the counts. Which rule made the most spelling pairs?

**Next:** check the pairs for duplicates, wrong labels, and base names shared between train and test.
