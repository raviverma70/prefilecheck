# Day 6

**Date:** 2 January 2027

**Built:** `ml/train.py`, our first model. Logistic regression learns one weight per feature from the 180 train pairs, adds up feature × weight, and turns the total into an answer.

Result on the 108 made-up test pairs, from `python ml/train.py`:

| Rule | Right | Accuracy | Different names called `spelling` | Spellings called `different` |
|---|---|---|---|---|
| Page rule (Day 5) | 88 | 81.5% | 6 | 14 |
| Same sound only | 101 | 93.5% | 1 | 6 |
| Logistic regression | 101 | 93.5% | 1 | 6 |

The model beats the page rule, but it gives the same answer as `same_sound` alone on all 108 pairs. So the win comes from Soundex, not from learning. Our made-up pairs are also easy for Soundex, so this says nothing yet about real documents.

**Install once:** `python -m pip install -r ml/requirements.txt`. This adds scikit-learn. The web app doesn't need it.

**Read first:** `ml/train.py`, starting with `train_model`, then `model_rule`, then `spelling_weights`. Be able to explain:
- why `fit` gets only train pairs
- what `StandardScaler` does, and why the weights can't be compared without it
- why we also score "same sound only", and what it tells us about the model

**Still open, do these first:**
- Day 1: `oddOneOut` in `lib/check.ts`. The steps are in `docs/DAY_01.md`. Your commit of 29 December changed only that note, so the function still returns `null`.
- Day 2: `count_rules` in `ml/make_pairs.py`. The steps are in `docs/DAY_02.md`.
- Day 3: `find_self_pairs` in `ml/check_pairs.py`. The steps are in `docs/DAY_03.md`.
- Day 5: `spelling_trust` in `ml/baseline.py`. The steps are in `docs/DAY_05.md`.

**Your task:** no new function today. Finish `same_first_letter` from Day 4 and see what the model does with it.
1. Run `python ml/train.py` and note the three scores and the weights.
2. Write `same_first_letter` in `ml/features.py`. The steps are in `docs/DAY_04.md`.
3. Run `python ml/train.py` again. The model picks up the new feature by itself, because it reads `FEATURES`.
4. Is the new weight above or below 0? Does that fit Mohan / Rohan?
5. Write two lines in your own words under this task: what changed, and why.

A lower score is not a bug in your code. A new feature doesn't always help, and one or two pairs out of 108 prove little. Don't keep or drop the feature because of the test score: on Day 7 we decide that from train pairs only.

**Next:** one tree model, and cross-validation, which scores models on train pairs without touching test. If the two models are close, we keep the simpler one.
