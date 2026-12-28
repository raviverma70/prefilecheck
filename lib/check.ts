import { compareDates, type DateResult } from "./dates";
import { compareNames, type NameResult } from "./names";

export const FIELDS = ["name", "father", "dob"] as const;
export type Field = (typeof FIELDS)[number];
export type Doc = { label: string } & Record<Field, string>;
export type Finding = { field: Field; docs: [string, string]; values: [string, string]; result: NameResult | DateResult };
export type Report = { findings: Finding[]; notChecked: Field[] };

/** Compare every pair of documents. Blank boxes are skipped, never counted as a match. */
export function checkDocuments(docs: Doc[]): Report {
  const report: Report = { findings: [], notChecked: [] };
  for (const field of FIELDS) {
    const filled = docs.filter((d) => d[field].trim() !== "");
    if (filled.length < 2) report.notChecked.push(field);
    filled.forEach((a, i) => {
      for (const b of filled.slice(i + 1)) {
        const result = field === "dob" ? compareDates(a.dob, b.dob) : compareNames(a[field], b[field]);
        report.findings.push({ field, docs: [a.label, b.label], values: [a[field], b[field]], result });
      }
    });
  }
  return report;
}

/** Day 1 task for Ravi: see docs/DAY_01.md. */
export function oddOneOut(_docs: Doc[], _field: "name" | "father"): string | null {
  return null;
}
