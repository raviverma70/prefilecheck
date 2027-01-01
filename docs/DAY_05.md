# Day 5

**Date:** 1 January 2027

**Built:** `ml/baseline.py`, which scores today's page rule on the test pairs. A baseline is the simple answer that a model must beat.

Result on the 108 made-up test pairs, from `python ml/baseline.py`:

| Label | Page says `spelling` | Page says `different` |
|---|---|---|
| `spelling` | 40 | 14 |
| `different` | 6 | 48 |

88 of 108 are right, so the accuracy is 81.5%. These are made-up pairs, so this is not a score for real documents.

`test/baseline.test.ts` runs the real page code on the same pairs and gets the same four numbers, so the Python copy of the rule is a fair stand-in.

**Read first:** `ml/baseline.py`, starting with `page_rule`, then `count_answers`, then `accuracy`. Be able to explain:
- why 81.5% means little until you know that always giving one answer gets 50%
- which mistake is worse for a student: the 14 or the 6
- why the script lists mistakes from train pairs and not from test pairs

**Still open, do these first:**
- Day 1: `oddOneOut` in `lib/check.ts`. The steps are in `docs/DAY_01.md`.
- Day 2: `count_rules` in `ml/make_pairs.py`. The steps are in `docs/DAY_02.md`.
- Day 3: `find_self_pairs` in `ml/check_pairs.py`. The steps are in `docs/DAY_03.md`.
- Day 4: `same_first_letter` in `ml/features.py`. The steps are in `docs/DAY_04.md`. Try to finish this one before Day 6, because the model will use the features.

**Your task:** write `spelling_trust` in `ml/baseline.py`. When the page says `spelling`, how often is it right? The usual name for this is precision.
1. Get `right = counts["spelling", "spelling"]`.
2. Get `wrong = counts["different", "spelling"]`. These are different names that the page called a spelling difference.
3. If `right + wrong` is 0, return `0.0`. Otherwise Python would divide by zero.
4. Return `right / (right + wrong)`.
5. In `main`, print it below the accuracy line.
6. In `ml/test_baseline.py`, remove the `@unittest.skip(...)` line above `test_spelling_trust`.
7. Run `python -m unittest discover -s ml`, then `python ml/baseline.py`. Work out the number from the table on paper first and compare.

**Next:** logistic regression, our first model, trained on the train pairs and compared with 81.5% on the same test pairs. It needs scikit-learn, so there will be something to install.
