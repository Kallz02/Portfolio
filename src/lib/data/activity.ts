/**
 * Activity section data: its type, the GitHub user, and the sample fallback.
 * Kept free of image imports: src/lib/github.ts imports it and runs in the browser too.
 */

export const githubUser = 'Kallz02';

/** Organizations whose public repos count in the language mix (my membership is private, so GitHub cannot list them). */
export const githubOrgs = ['Neutrafi', 'SyncterOrg', 'ScroSync'];

export type Activity = {
	source: 'github' | 'sample';
	/** 'YYYY-MM-DD' of the last heatmap cell (build day). */
	asOf: string;
	/** 53–54 weeks × 7 days, each 0–4 (heat level), oldest week first, Sunday first; the last week holds asOf. */
	weeks: number[][];
	total: number;
	longestStreak: number;
	topLanguage: string;
	languages: { name: string; pct: number }[];
	/** Newest first. A run = commits in a row in the same repo; dates are 'YYYY-MM-DDTHH:MM'. */
	recent: {
		id: string;
		repo: string;
		language: string | null;
		/** Date of the oldest commit; the newest is `commits[0].date`. */
		from: string;
		/** All commits in the run; `commits` holds only the newest ones. */
		count: number;
		commits: { sha: string; date: string; kind: string; message: string; url: string }[];
	}[];
};

function sampleWeeks(): number[][] {
	let seed = 11;
	const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
	return Array.from({ length: 53 }, () =>
		Array.from({ length: 7 }, () => Math.min(4, Math.floor(rnd() * rnd() * 6)))
	);
}

export const sampleActivity: Activity = {
	source: 'sample',
	asOf: new Date().toISOString().slice(0, 10),
	weeks: sampleWeeks(),
	total: 1248,
	longestStreak: 23,
	topLanguage: 'TypeScript',
	languages: [
		{ name: 'TypeScript', pct: 38 },
		{ name: 'Python', pct: 24 },
		{ name: 'JavaScript', pct: 18 },
		{ name: 'Kotlin', pct: 12 },
		{ name: 'Other', pct: 8 }
	],
	recent: [
		{
			id: 'sample',
			repo: 'Kallz02/Portfolio',
			language: 'Svelte',
			from: '2024-02-24T12:00',
			count: 4,
			commits: [
				{
					sha: 'fe8cbcb',
					date: '2026-11-29T12:00',
					kind: '',
					message: 'Upgrade to Tailwind CSS 4 and drop material-tailwind',
					url: 'https://github.com/Kallz02/Portfolio'
				},
				{
					sha: '7a233d6',
					date: '2026-11-29T12:00',
					kind: '',
					message: 'Remove blog and email backend, upgrade to Svelte 5 + SvelteKit 3',
					url: 'https://github.com/Kallz02/Portfolio'
				},
				{
					sha: 'ef67291',
					date: '2024-06-04T12:00',
					kind: '',
					message: 'Fix responsiveness and new post errors',
					url: 'https://github.com/Kallz02/Portfolio'
				},
				{
					sha: '7c16323',
					date: '2024-02-24T12:00',
					kind: '',
					message: 'Some changes',
					url: 'https://github.com/Kallz02/Portfolio'
				}
			]
		}
	]
};
