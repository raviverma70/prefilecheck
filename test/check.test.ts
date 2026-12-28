import assert from "node:assert/strict";
import { test } from "node:test";
import { checkDocuments, oddOneOut, type Doc } from "../lib/check";
import { compareDates } from "../lib/dates";
import { compareNames } from "../lib/names";

const cases = [
  ["Ravi Kumar", "Ravi Kumar", "same"],
  ["Ravi Kumar", "RAVI  KUMAR.", "format"],
  ["Suresh Singh", "Shri Suresh Singh", "title"],
  ["Md Shahid", "Mohammad Shahid", "short-form"],
  ["Ravikumar Patel", "Ravi Kumar Patel", "joined"],
  ["Patel Ravi", "Ravi Patel", "order"],
  ["Rahul K Singh", "Rahul Kumar Singh", "initial"],
  ["Rahul Singh", "Rahul Kumar Singh", "missing-word"],
  ["Saba Khan", "Sabba Khan", "spelling"],
  ["Ravi Patel", "Ravi Verma", "different"],
  ["रवि पटेल", "Ravi Patel", "other-script"],
] as const;

for (const [a, b, want] of cases) {
  test(`${a} / ${b} is ${want}`, () => {
    assert.equal(compareNames(a, b), want);
    assert.equal(compareNames(b, a), want); // order of documents must not matter
  });
}

test("dates", () => {
  assert.equal(compareDates("05/08/2006", "2006-08-05"), "same");
  assert.equal(compareDates("05/08/2006", "08/05/2006"), "day-month-swapped");
  assert.equal(compareDates("05/08/2006", "06/08/2006"), "different");
  assert.equal(compareDates("31/02/2006", "05/08/2006"), "invalid");
});

const doc = (label: string, name: string): Doc => ({ label, name, father: "", dob: "" });

test("compares all three pairs and reports blank fields", () => {
  const report = checkDocuments([doc("A", "Ravi Patel"), doc("B", "Ravi Patel"), doc("C", "Ravi Verma")]);
  assert.equal(report.findings.length, 3);
  assert.deepEqual(report.notChecked, ["father", "dob"]);
});

test("odd one out", { skip: "Day 1 task: remove this option when oddOneOut is written" }, () => {
  assert.equal(oddOneOut([doc("A", "Ravi Patel"), doc("B", "RAVI PATEL"), doc("C", "Ravi Verma")], "name"), "C");
  assert.equal(oddOneOut([doc("A", "Ravi Patel"), doc("B", "Ravi Patel"), doc("C", "Ravi Patel")], "name"), null);
  assert.equal(oddOneOut([doc("A", "Ravi Patel"), doc("B", "Amit Rao"), doc("C", "Neha Jain")], "name"), null);
  assert.equal(oddOneOut([doc("A", "Ravi Patel"), doc("B", ""), doc("C", "Ravi Verma")], "name"), null);
});
