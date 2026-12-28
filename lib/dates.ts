export type DateResult = "same" | "day-month-swapped" | "different" | "invalid";
type Parts = { day: number; month: number; year: number };

/** Reads 05/08/2006, 5-8-2006, 05.08.2006 and 2006-08-05. The day comes before the month. */
export function parseDate(text: string): Parts | null {
  const t = text.trim();
  const iso = t.match(/^(\d{4})-(\d{1,2})-(\d{1,2})$/);
  const indian = t.match(/^(\d{1,2})[-/.](\d{1,2})[-/.](\d{4})$/);
  const found = iso ? [iso[3], iso[2], iso[1]] : indian?.slice(1);
  if (!found) return null;
  const [day, month, year] = found.map(Number) as [number, number, number];
  const d = new Date(Date.UTC(year, month - 1, day));
  const real = d.getUTCFullYear() === year && d.getUTCMonth() === month - 1 && d.getUTCDate() === day;
  return real ? { day, month, year } : null;
}

export function compareDates(first: string, second: string): DateResult {
  const a = parseDate(first);
  const b = parseDate(second);
  if (!a || !b) return "invalid";
  if (a.year === b.year && a.month === b.month && a.day === b.day) return "same";
  if (a.year === b.year && a.month === b.day && a.day === b.month) return "day-month-swapped";
  return "different";
}
