# Day 1

**Built:** name and date comparison, a page that works on phones, an example and tests.

**Read first:** `lib/names.ts`. Be able to explain why the checks go from the smallest difference to the largest.

**Your task:** write `oddOneOut` in `lib/check.ts`. It finds the one document that differs when the other two agree.
1. Return `null` unless all three documents have the field filled in.
2. Compare each pair with `compareNames`. Treat `"same"` and `"format"` as agreeing.
3. If exactly one pair agrees, return the `label` of the third document. Otherwise return `null`.
4. Remove the `skip` option in `test/check.test.ts` and run `npm test`. The page shows the answer by itself.

**Next:** collect name pairs for the model.
