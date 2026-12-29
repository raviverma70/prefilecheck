# Name pairs for the model

`make_pairs.py` writes `data/pairs.csv`. **All pairs are made up by code.** The names are common first names, not taken from any person's documents.

Each row has two names, a label, and the rule that made it.

| Label | Meaning | How a pair gets it |
|---|---|---|
| `spelling` | One name written two ways in English letters | One spelling rule changes one place in a name: Deepak / Dipak, Javed / Jawed |
| `different` | Two different names | A hand-written look-alike such as Ravi / Rani, or two random names from the list |

The spelling rules, with an example of each, are in `SPELLING_RULES` in `make_pairs.py`.

Two checks keep the labels honest:

- A new spelling is dropped if it is a name of its own, such as Nisa from Nisha. The list of such names is short and hand-written, so it can miss some.
- Two names in the list never share a spelling.

There are as many `spelling` pairs as `different` pairs, so a model can't score well by always giving the same answer.

## Run it

You need Python 3.9 or newer. Nothing to install yet.

```powershell
python ml/make_pairs.py
python -m unittest discover -s ml
```

## Limits

- The rules are our guess at how spellings vary. A good score on these pairs does not prove the model works on real documents.
- Typing mistakes, such as two letters swapped, are not covered.
- Only single first names are covered, not surnames or full names.
