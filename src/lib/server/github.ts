/**
 * GitHub data for the Activity section. Runs at build time (prerender, +page.server.ts) and
 * live at the edge (functions/api/github.ts, cached for an hour).
 *
 * Every request is time-boxed to 6 s and every step falls back to the matching part of
 * `sampleActivity`, so `loadActivity` never throws.
 * Relative import on purpose: the Cloudflare function bundler does not know the #lib alias.
 */
import { githubUser, sampleActivity, type Activity } from '../data/activity.ts';

const TIMEOUT_MS = 6000;
const DAY_MS = 86_400_000;
const USER = githubUser;

type ContributionDay = { date: string; level: number };

type GhRepo = { fork?: boolean; language?: string | null; full_name?: string };
type GhCommit = {
	sha: string;
	html_url: string;
	commit: { message: string; author: { date: string } };
};

const UA = { 'User-Agent': 'akshayk.dev-portfolio' };
let GH_HEADERS: Record<string, string> = { Accept: 'application/vnd.github+json', ...UA };

/** GET a URL as text. Throws on network error, timeout or a non-2xx status. */
async function getText(
	fetchFn: typeof globalThis.fetch,
	url: string,
	headers?: Record<string, string>
): Promise<string> {
	const res = await fetchFn(url, { headers, signal: AbortSignal.timeout(TIMEOUT_MS) });
	if (!res.ok) throw new Error(`GET ${url} → ${res.status}`);
	return res.text();
}

/**
 * Contributions calendar, scraped from the public HTML page (no token needed):
 * every `<td data-date="YYYY-MM-DD" data-level="N">` cell, the "N contributions in the
 * last year" total, and the longest run of consecutive non-zero days.
 */
async function loadContributions(
	fetchFn: typeof globalThis.fetch
): Promise<Pick<Activity, 'weeks' | 'total' | 'longestStreak' | 'asOf'>> {
	const html = await getText(fetchFn, `https://github.com/users/${USER}/contributions`, UA);

	const days: ContributionDay[] = [];
	// Match whole <td …> tags first: attribute order on the page may change.
	for (const tag of html.match(/<td\b[^>]*>/g) ?? []) {
		const date = /data-date="(\d{4}-\d{2}-\d{2})"/.exec(tag)?.[1];
		const level = /data-level="(\d)"/.exec(tag)?.[1];
		if (date && level !== undefined) days.push({ date, level: Number(level) });
	}
	if (days.length < 300) throw new Error(`only ${days.length} contribution days parsed`);

	days.sort((a, b) => a.date.localeCompare(b.date));
	const recent = days.slice(-371);

	// Pad the front so week 0 starts on a Sunday, then slice into weeks of 7.
	const lead = new Date(`${recent[0].date}T00:00:00Z`).getUTCDay();
	const cells: number[] = [...new Array<number>(lead).fill(0), ...recent.map((d) => d.level)];
	while (cells.length % 7 !== 0) cells.push(0);
	const weeks: number[][] = [];
	for (let i = 0; i < cells.length; i += 7) weeks.push(cells.slice(i, i + 7));

	const totalMatch = /([\d,]+)\s+contributions?\s+in the last year/i.exec(html);
	const total = totalMatch ? Number(totalMatch[1].replace(/,/g, '')) : sampleActivity.total;

	let longestStreak = 0;
	let run = 0;
	for (let i = 0; i < recent.length; i++) {
		if (recent[i].level <= 0) {
			run = 0;
			continue;
		}
		const prev = recent[i - 1];
		const consecutive = !!prev && Date.parse(recent[i].date) - Date.parse(prev.date) === DAY_MS;
		run = consecutive ? run + 1 : 1;
		longestStreak = Math.max(longestStreak, run);
	}

	return { weeks, total, longestStreak, asOf: recent[recent.length - 1].date };
}

/** Public repos, most recently pushed first. */
async function loadRepos(fetchFn: typeof globalThis.fetch): Promise<GhRepo[]> {
	const repos = JSON.parse(
		await getText(
			fetchFn,
			`https://api.github.com/users/${USER}/repos?per_page=100&sort=pushed`,
			GH_HEADERS
		)
	) as GhRepo[];
	if (!Array.isArray(repos)) throw new Error('repos payload is not an array');
	return repos.filter((r) => !r.fork);
}

/**
 * The four newest commits by USER across the three most recently pushed repos.
 * (Public PushEvents no longer carry commit lists, so this asks each repo directly.)
 */
async function loadRecent(
	fetchFn: typeof globalThis.fetch,
	repos: GhRepo[]
): Promise<Activity['recent']> {
	const names = repos.flatMap((r) => (r.full_name ? [r.full_name] : [])).slice(0, 3);
	const lists = await Promise.all(
		names.map(async (repo) => {
			try {
				const url = `https://api.github.com/repos/${repo}/commits?per_page=4&author=${USER}`;
				return (JSON.parse(await getText(fetchFn, url, GH_HEADERS)) as GhCommit[]).map((c) => ({
					sha: c.sha.slice(0, 7),
					date: c.commit.author.date.slice(0, 10),
					repo,
					message: c.commit.message.split('\n')[0],
					url: c.html_url
				}));
			} catch {
				return [];
			}
		})
	);
	const recent = lists
		.flat()
		.sort((a, b) => b.date.localeCompare(a.date))
		.slice(0, 4);
	if (recent.length < 1) throw new Error('no commits found');
	return recent;
}

/** Language mix across non-fork repositories: top four plus "Other". */
function loadLanguages(repos: GhRepo[]): Pick<Activity, 'languages' | 'topLanguage'> {
	const counts = new Map<string, number>();
	let total = 0;
	for (const repo of repos) {
		if (!repo.language) continue;
		counts.set(repo.language, (counts.get(repo.language) ?? 0) + 1);
		total++;
	}
	if (total === 0) throw new Error('no languages found');

	const ranked = [...counts.entries()].sort((a, b) => b[1] - a[1]);
	const top = ranked
		.slice(0, 4)
		.map(([name, count]) => ({ name, pct: Math.round((count / total) * 100) }));
	const otherCount = ranked.slice(4).reduce((sum, [, count]) => sum + count, 0);
	const languages =
		otherCount > 0 ? [...top, { name: 'Other', pct: Math.round((otherCount / total) * 100) }] : top;

	return { languages, topLanguage: ranked[0][0] };
}

/** Load everything the Activity section needs. Falls back to `sampleActivity` per part. Never throws. */
export async function loadActivity(
	fetchFn: typeof globalThis.fetch,
	token?: string
): Promise<Activity> {
	// A token lifts the API limit from 60 to 5,000 requests an hour (shared edge IPs hit 60 fast).
	GH_HEADERS = {
		Accept: 'application/vnd.github+json',
		...UA,
		...(token ? { Authorization: `Bearer ${token}` } : {})
	};
	const contributions = await loadContributions(fetchFn).catch(() => null);
	const repos = await loadRepos(fetchFn).catch((): GhRepo[] => []);
	const recent = await loadRecent(fetchFn, repos).catch(() => sampleActivity.recent);
	let languages: Pick<Activity, 'languages' | 'topLanguage'>;
	try {
		languages = loadLanguages(repos);
	} catch {
		languages = { languages: sampleActivity.languages, topLanguage: sampleActivity.topLanguage };
	}

	return {
		source: contributions ? 'github' : 'sample',
		asOf: contributions?.asOf ?? sampleActivity.asOf,
		weeks: contributions?.weeks ?? sampleActivity.weeks,
		total: contributions?.total ?? sampleActivity.total,
		longestStreak: contributions?.longestStreak ?? sampleActivity.longestStreak,
		topLanguage: languages.topLanguage,
		languages: languages.languages,
		recent
	};
}
