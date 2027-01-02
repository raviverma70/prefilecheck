# PrefileCheck

PrefileCheck shows where your name, father's name and date of birth differ across Aadhaar, marksheet and bank passbook, so you can sort it out before filling a form.

Scholarship forms in Uttar Pradesh can get stuck when documents don't match. Many students find out only after the form comes back.

## Run it

You need Node.js 20.9 or newer.

```powershell
npm install
npm run dev
```

Open http://localhost:3000 and press **Example dekho**. To run the tests, use `npm test`.

The name pairs and the model use Python 3.9 or newer and scikit-learn. The app runs without them.

```powershell
python -m pip install -r ml/requirements.txt
python ml/make_pairs.py
python ml/check_pairs.py
python ml/features.py
python ml/baseline.py
python ml/train.py
python -m unittest discover -s ml
```

## What it does today

It names the difference instead of giving a score:

| Documents say | PrefileCheck calls it |
|---|---|
| Rahul Singh / Rahul Kumar Singh | A word is missing |
| Rahul K Singh / Rahul Kumar Singh | Initial |
| Saba Khan / Sabba Khan | Spelling |
| Md Shahid / Mohammad Shahid | Short form |
| 05/08/2006 / 08/05/2006 | Day and month swapped |

Everything runs in the browser. Nothing is sent or saved, and the page never asks for an Aadhaar number.

## The model, in progress

The page doesn't use a model yet. `ml/` has the data for one: made-up name pairs, labelled as a spelling difference or a different name, split into train and test, and checked for mistakes. Each pair is turned into five numbers for a model to learn from, such as edit distance and sound. [ml/README.md](ml/README.md) explains the labels, the split, the checks, the numbers and the scores.

Scores on the 108 made-up test pairs:

| Rule | Right |
|---|---|
| The rule the page uses today | 88 (81.5%) |
| Same sound only, no learning | 101 (93.5%) |
| First model, logistic regression | 101 (93.5%) |

The model beats the page, but it does no better than checking the sound alone. These pairs are made up, so the scores say nothing yet about real documents.

## Limits

- You type the details, it doesn't read photos.
- Names must be in English letters.
- One changed letter counts as a spelling difference, so Ravi and Rani do too, though they are different names.
- Two changed letters in a short name count as different names, so Deepak and Dipak do too, though they are one name.
- It can't tell you which document an office will accept. Ask your college or the official portal.

## Next

- Compare a second model, then use the better one on the page to separate spelling differences from different names
- Hindi script and a full Hindi / English switch
- An API and database for anonymous counts of common problems, only with consent
- Trying it with real students

Built with help from Claude.
