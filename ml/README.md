# Name pairs for the model

`make_pairs.py` writes `data/pairs.csv`. **All pairs are made up by code.** The names are common first names, not taken from any person's documents.

Each row has two names, a label, the rule that made it, and its split (`train` or `test`).

| Label | Meaning | How a pair gets it |
|---|---|---|
| `spelling` | One name written two ways in English letters | One spelling rule changes one place in a name: Deepak / Dipak, Javed / Jawed |
| `different` | Two different names | A hand-written look-alike such as Ravi / Rani, or two random names from the list |

The spelling rules, with an example of each, are in `SPELLING_RULES` in `make_pairs.py`.

Two checks keep the labels honest:

- A new spelling is dropped if it is a name of its own, such as Nisa from Nisha or Joya from Zoya. The list of such names is short and hand-written, so it can miss some.
- Two names in the list never share a spelling.

There are as many `spelling` pairs as `different` pairs in train and in test, so a model can't score well by always giving the same answer.

## Train and test

The model learns from `train` pairs and is scored on `test` pairs. `split_names.py` splits by name, not by pair: if Ravi / Ravee were in train and Ravi / Rawi in test, the model would already know Ravi. Look-alike names go to the same side together, so no look-alike pair is lost.

About 30% of the names go to test. The share of pairs is a little higher, because some names have more spellings than others.

## Checks

`check_pairs.py` reads `data/pairs.csv` and looks for:

- **Duplicates:** the same two names twice, in either order.
- **Wrong labels:** a `spelling` pair that sounds different or is two known names, or a `different` pair that sounds the same.
- **Shared names:** a name, in any spelling, that is in both train and test.

## Features

A model learns from numbers, not names. `features.py` turns each pair into five numbers:

| Feature | What it says | Deepak / Dipak | Ravi / Rani |
|---|---|---|---|
| `edit_distance` | Fewest letters to add, remove or change | 2 | 1 |
| `shared_letters` | Share of letters in both names, 0 to 1 | 0.73 | 0.75 |
| `same_sound` | 1 if the Soundex codes are equal | 1 | 0 |
| `longest` | Length of the longer name | 6 | 4 |
| `length_gap` | Difference in length | 1 | 0 |

By edit distance alone, Ravi / Rani looks closer than Deepak / Dipak. The sound tells them apart.

Soundex is an old public method, not one of our rules. `check_pairs.py` has its own `sound_key`, but that undoes the rules that made the pairs: on the 180 train pairs it matches the label every time. A model using it would score well here, and the score would say nothing about real names.

Soundex makes mistakes. It was made for English, so it says Ravi and Rawi sound different, and Kiran and Karan sound the same.

`python ml/features.py` prints the average of each feature for the train pairs. It leaves out the test pairs, so that we don't choose features by looking at them.

## Baseline

`baseline.py` scores the rule the page uses today: one changed letter is a spelling difference, or two when the longer name has 8 letters or more. On the 108 made-up test pairs:

| Label | Page says `spelling` | Page says `different` |
|---|---|---|
| `spelling` | 40 | 14 |
| `different` | 6 | 48 |

It is right on 88 of 108 pairs, 81.5%. Always giving the same answer gets 50%. A model is worth using only if it beats 81.5% on these same pairs.

- The 6 are the worse mistake. The page tells a student it is only a spelling difference when the names are different.
- On the 180 train pairs the same rule gets 68.9%. Train has a larger share of look-alike names, and 108 pairs are few, so one pair moves the test score by almost 1%. A small win over the baseline would prove little.

`baseline.py` has a Python copy of the page rule. `test/baseline.test.ts` runs the real page code on the same pairs and must get the same four numbers. If you change the pairs or the rule, update the numbers in both tests and here.

`python ml/baseline.py` lists mistakes from train only. If we read the test mistakes and built the model around them, its test score would not be fair.

## First model

`train.py` trains logistic regression on the 180 train pairs. It learns one weight per feature. On the 108 made-up test pairs:

| Rule | Right | Accuracy | Different names called `spelling` | Spellings called `different` |
|---|---|---|---|---|
| Page rule | 88 | 81.5% | 6 | 14 |
| Same sound only | 101 | 93.5% | 1 | 6 |
| Logistic regression | 101 | 93.5% | 1 | 6 |

"Same sound only" is the `same_sound` feature with no learning. The model gives the same answer on all 108 pairs, so with these five features it adds nothing to Soundex.

| Feature | Weight |
|---|---|
| `edit_distance` | -1.29 |
| `shared_letters` | 0.74 |
| `same_sound` | 1.97 |
| `longest` | 0.33 |
| `length_gap` | 0.31 |

A weight above 0 pushes the answer to `spelling`, below 0 to `different`. The features are brought to one scale first, so a bigger weight means a stronger push.

If you change the features or the pairs, run `train.py` again and update these numbers.

## Run it

You need Python 3.9 or newer. Only `train.py` and its tests need scikit-learn.

```powershell
python -m pip install -r ml/requirements.txt
python ml/make_pairs.py
python ml/check_pairs.py
python ml/features.py
python ml/baseline.py
python ml/train.py
python -m unittest discover -s ml
```

## Limits

- The rules are our guess at how spellings vary. A good score on these pairs does not prove the model works on real documents.
- The wrong-label check undoes the same kind of rules that made the pairs. So these pairs are easier than real ones, and the check can still miss a name it does not know, such as Joya before we added it.
- `same_sound` is also easier here than on real names: alone, it matches the label on 169 of the 180 train pairs.
- Typing mistakes, such as two letters swapped, are not covered.
- Only single first names are covered, not surnames or full names.
