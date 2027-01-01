import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { compareNames } from "../lib/names";

// ml/baseline.py has a Python copy of the page rule. This test runs the real page
// code on the same pairs, and ml/test_baseline.py expects the same four numbers.
test("page code gives the baseline counts on the made-up test pairs", () => {
  const file = readFileSync(new URL("../ml/data/pairs.csv", import.meta.url), "utf8");
  const counts: Record<string, number> = {};
  for (const line of file.trim().split(/\r?\n/).slice(1)) { // git on Windows may write \r\n
    const [a = "", b = "", label, , split] = line.split(",");
    if (split !== "test") continue;
    const key = `${label} -> ${compareNames(a, b)}`;
    counts[key] = (counts[key] ?? 0) + 1;
  }
  assert.deepEqual(counts, {
    "spelling -> spelling": 40,
    "spelling -> different": 14,
    "different -> spelling": 6,
    "different -> different": 48,
  });
});
