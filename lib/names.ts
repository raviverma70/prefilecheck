export type NameResult =
  | "same" | "format" | "title" | "short-form" | "joined" | "order"
  | "initial" | "missing-word" | "spelling" | "different" | "other-script";

const TITLES = new Set(["SHRI", "SRI", "SMT", "KM", "MR", "MRS", "MS", "DR", "LATE"]);
const MOHAMMAD = new Set(["MD", "MOHD", "MOHAMMAD", "MOHAMMED", "MOHAMAD", "MUHAMMAD"]);

/** Capital letters only, with dots, commas and extra spaces removed. */
export function words(name: string): string[] {
  return name.normalize("NFKD").replace(/\p{M}/gu, "").toUpperCase().replace(/[^A-Z]+/g, " ").trim().split(" ").filter(Boolean);
}

/** Say how two names differ. Checks run from the smallest difference to the largest. */
export function compareNames(first: string, second: string): NameResult {
  if (first.trim() === second.trim()) return "same";
  if (hasOtherScript(first) || hasOtherScript(second)) return "other-script";
  let a = words(first);
  let b = words(second);
  if (equal(a, b)) return "format";

  a = a.filter((w) => !TITLES.has(w));
  b = b.filter((w) => !TITLES.has(w));
  if (equal(a, b)) return "title";

  a = a.map((w) => (MOHAMMAD.has(w) ? "MOHAMMAD" : w));
  b = b.map((w) => (MOHAMMAD.has(w) ? "MOHAMMAD" : w));
  if (equal(a, b)) return "short-form";
  if (a.join("") === b.join("")) return "joined";
  if (equal([...a].sort(), [...b].sort())) return "order";

  if (a.length === b.length) {
    const pairs = a.map((w, i) => [w, b[i] ?? ""] as const);
    if (pairs.every(([x, y]) => x === y || isInitial(x, y))) return "initial";
    if (pairs.every(([x, y]) => x === y || isInitial(x, y) || closeSpelling(x, y))) return "spelling";
  }
  const [short, long] = a.length < b.length ? [a, b] : [b, a];
  if (short.length > 0 && short.length < long.length && contains(long, short)) return "missing-word";
  return "different";
}

function hasOtherScript(name: string) {
  return /[^\p{Script=Latin}\P{L}]/u.test(name);
}

function equal(a: string[], b: string[]) {
  return a.length === b.length && a.every((w, i) => w === b[i]);
}

function isInitial(x: string, y: string) {
  return x[0] === y[0] && x.length !== y.length && (x.length === 1 || y.length === 1);
}

/** True when every word of `short` is in `long`, counting repeated words. */
function contains(long: string[], short: string[]) {
  const left = [...long];
  return short.every((w) => {
    const at = left.indexOf(w);
    if (at === -1) return false;
    left.splice(at, 1);
    return true;
  });
}

/** One changed letter for short words, two for words of 8 letters or more. */
function closeSpelling(x: string, y: string) {
  const longest = Math.max(x.length, y.length);
  if (longest < 3) return false;
  return editDistance(x, y) <= (longest >= 8 ? 2 : 1);
}

/** Levenshtein distance: the fewest letters to add, remove or change. */
export function editDistance(a: string, b: string): number {
  let row = Array.from({ length: b.length + 1 }, (_, i) => i);
  for (let i = 1; i <= a.length; i++) {
    const next = [i];
    for (let j = 1; j <= b.length; j++) {
      next.push(Math.min(row[j]! + 1, next[j - 1]! + 1, row[j - 1]! + (a[i - 1] === b[j - 1] ? 0 : 1)));
    }
    row = next;
  }
  return row[b.length]!;
}
