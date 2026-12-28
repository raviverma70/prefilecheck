# Plan

One step a day, about 90 minutes. Each day ends with passing tests, an updated README when something changed for users, and a `docs/DAY_NN.md` note with one small task for Ravi.

| Day | Step |
|---|---|
| 1 | Compare names and dates, first page, tests |
| 2 | Python script that makes labelled name pairs (`ml/`), with the rules for each label written down |
| 3 | Check the pairs by hand rules: duplicates, wrong labels, train and test sharing a base name |
| 4 | Features for a pair: edit distance, shared letters, sound, length |
| 5 | Baseline: today's rules scored on the test pairs |
| 6 | Logistic regression, compared with the baseline |
| 7 | One tree model, cross-validation, pick the simpler one if they are close |
| 8 | Look at the mistakes and write them down |
| 9 | Export the model to JSON and run it in the browser with matching results |
| 10 | Show "spelling" or "different name" on the page, and say when the model is unsure |
| 11-12 | Hindi script names: transliterate, then compare |
| 13 | Hindi and English switch |
| 14 | Print-friendly summary to take to the college office |
| 15-16 | API route and PostgreSQL table for anonymous problem counts, with consent. No names or dates stored |
| 17 | Rate limit, input checks and API tests |
| 18 | Page with the counts |
| 19-20 | Keyboard, screen reader and small phone checks |
| 21 | GitHub Actions: tests on every push |
| 22-23 | Deploy |
| 24-27 | Try it with 10 students who agree, fix what confuses them |
| 28 | Measure the model on real pairs that students agreed to share |
| 29 | Final README with real results and limits |
| 30 | Interview notes: decisions, mistakes, what to do next |

Rules: made-up data is always called made-up, results are never invented, and real names or document details never go into this repo.
