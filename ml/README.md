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

## Run it

You need Python 3.9 or newer. Nothing to install yet.

```powershell
python ml/make_pairs.py
python ml/check_pairs.py
python -m unittest discover -s ml
```

## Limits

- The rules are our guess at how spellings vary. A good score on these pairs does not prove the model works on real documents.
- The wrong-label check undoes the same kind of rules that made the pairs. So these pairs are easier than real ones, and the check can still miss a name it does not know, such as Joya before we added it.
- Typing mistakes, such as two letters swapped, are not covered.
- Only single first names are covered, not surnames or full names.
