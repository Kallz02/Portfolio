/** Timeline maths and formatting: the year axis, bar positions and date labels. */
import { axis, type Entry } from '#lib/data/timeline.ts';

/** Every year on the axis, oldest first. */
export const axisYears = Array.from({ length: axis.end - axis.start }, (_, i) => axis.start + i);

/** Year boundaries, where the vertical grid lines go (one more than the years). */
export const axisLines = [...axisYears, axis.end];

/** Position of a decimal year across the axis, in percent. */
export const axisPercent = (year: number) => ((year - axis.start) / (axis.end - axis.start)) * 100;

/** 'YYYY-MM' (or null = today) → decimal year, e.g. '2023-05' → 2023.33. */
export function toYear(ym: string | null): number {
	const d = ym
		? { y: +ym.slice(0, 4), m: +ym.slice(5, 7) }
		: { y: new Date().getFullYear(), m: new Date().getMonth() + 1 };
	return d.y + (d.m - 1) / 12;
}

/** Bar position on the axis: [start, end) in decimal years. */
export function span(e: Entry): [number, number] {
	return [toYear(e.start), toYear(e.end) + 1 / 12];
}

const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

/** 'May 2023 — Present', 'May — Aug 2023', '2018 — 2020' (education shows years only). */
export function dateRange(e: Entry): string {
	const fmt = (ym: string) => `${MONTHS[+ym.slice(5, 7) - 1]} ${ym.slice(0, 4)}`;
	if (e.kind === 'edu') return `${e.start.slice(0, 4)} — ${(e.end ?? 'Present').slice(0, 4)}`;
	if (!e.end) return `${fmt(e.start)} — Present`;
	if (e.start.slice(0, 4) === e.end.slice(0, 4))
		return `${MONTHS[+e.start.slice(5, 7) - 1]} — ${fmt(e.end)}`;
	return `${fmt(e.start)} — ${fmt(e.end)}`;
}

/** '3 yrs 7 mos', '4 mos'. Counts both the start and end month. */
export function duration(e: Entry): string {
	const end = e.end ?? new Date().toISOString().slice(0, 7);
	const months =
		(+end.slice(0, 4) - +e.start.slice(0, 4)) * 12 + (+end.slice(5, 7) - +e.start.slice(5, 7)) + 1;
	const y = Math.floor(months / 12);
	const m = months % 12;
	return [y ? `${y} yr${y > 1 ? 's' : ''}` : '', m ? `${m} mo${m > 1 ? 's' : ''}` : '']
		.filter(Boolean)
		.join(' ');
}
