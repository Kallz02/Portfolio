/**
 * GitHub data for the Activity section — no token, no server.
 * Runs at build time (prerender via +page.server.ts) and again in the visitor's browser.
 *
 *   contributions  github-contributions-api.jogruber.de (free, CORS-enabled; github.com's own
 *                  contributions page blocks browsers)
 *   repos, commits api.github.com (CORS-enabled; 60 unauthenticated calls / hour / visitor IP)
 *
 * Every request is time-boxed to 6 s and every part falls back to `sampleActivity`,
 * so `loadActivity` never throws. In the browser use `loadActivityCached`.
 */
import { githubUser, sampleActivity, type Activity } from '#lib/data/activity.ts';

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

// Accept is CORS-safelisted, so browsers send these calls without a preflight.
const GH_HEADERS = { Accept: 'application/vnd.github+json' };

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

/** Contributions calendar for the last year: daily levels (0–4), total and longest streak. */
async function loadContributions(
	fetchFn: typeof globalThis.fetch
): Promise<Pick<Activity, 'weeks' | 'total' | 'longestStreak' | 'asOf'>> {
	const json = JSON.parse(
		await getText(fetchFn, `https://github-contributions-api.jogruber.de/v4/${USER}?y=last`)
	) as { total?: { lastYear?: number }; contributions?: ContributionDay[] };
	const days = (json.contributions ?? []).filter(
		(d) => d.date <= new Date().toISOString().slice(0, 10)
	);
	if (days.length < 300) throw new Error(`only ${days.length} contribution days`);

	days.sort((a, b) => a.date.localeCompare(b.date));
	const recent = days.slice(-371);

	// Pad the front so week 0 starts on a Sunday, then slice into weeks of 7.
	const lead = new Date(`${recent[0].date}T00:00:00Z`).getUTCDay();
	const cells: number[] = [...new Array<number>(lead).fill(0), ...recent.map((d) => d.level)];
	while (cells.length % 7 !== 0) cells.push(0);
	const weeks: number[][] = [];
	for (let i = 0; i < cells.length; i += 7) weeks.push(cells.slice(i, i + 7));

	const total = json.total?.lastYear ?? sampleActivity.total;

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
 * The four newest commits across the three most recently pushed repos (own repos, no author
 * filter: commits made from an email not linked to GitHub would otherwise be skipped).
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
				const url = `https://api.github.com/repos/${repo}/commits?per_page=4`;
				return (JSON.parse(await getText(fetchFn, url, GH_HEADERS)) as GhCommit[]).map((c) => ({
					sha: c.sha.slice(0, 7),
					date: c.commit.author.date,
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
		// Sort on the full timestamp so same-day commits from different repos keep their order.
		.sort((a, b) => b.date.localeCompare(a.date))
		.slice(0, 4)
		.map((c) => ({ ...c, date: c.date.slice(0, 10) }));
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

/**
 * Load everything the Activity section needs. Never throws: each part that fails falls back to
 * `fallback` (the sample at build time, the build data in the browser).
 */
export async function loadActivity(
	fetchFn: typeof globalThis.fetch,
	fallback: Activity = sampleActivity
): Promise<Activity> {
	const [contributions, repos] = await Promise.all([
		loadContributions(fetchFn).catch(() => null),
		loadRepos(fetchFn).catch((): GhRepo[] => [])
	]);
	const recent = await loadRecent(fetchFn, repos).catch(() => fallback.recent);
	let languages: Pick<Activity, 'languages' | 'topLanguage'>;
	try {
		languages = loadLanguages(repos);
	} catch {
		languages = { languages: fallback.languages, topLanguage: fallback.topLanguage };
	}

	return {
		source: contributions ? 'github' : 'sample',
		asOf: contributions?.asOf ?? fallback.asOf,
		weeks: contributions?.weeks ?? fallback.weeks,
		total: contributions?.total ?? fallback.total,
		longestStreak: contributions?.longestStreak ?? fallback.longestStreak,
		topLanguage: languages.topLanguage,
		languages: languages.languages,
		recent
	};
}

const CACHE_KEY = 'gh-activity';
const CACHE_MS = 3_600_000;

/**
 * Browser only. `loadActivity`, cached in localStorage for an hour so reloads don't spend the
 * visitor's 60 GitHub calls / hour. Parts that fail keep `fallback` (the build data).
 * Resolves `null` when GitHub was unreachable: keep the build data.
 */
export async function loadActivityCached(
	fetchFn: typeof globalThis.fetch,
	fallback: Activity
): Promise<Activity | null> {
	try {
		const cached = JSON.parse(localStorage.getItem(CACHE_KEY) ?? 'null');
		if (cached && Date.now() - cached.at < CACHE_MS) return cached.data as Activity;
	} catch {
		// unreadable or blocked storage: load fresh
	}
	const fresh = await loadActivity(fetchFn, fallback);
	if (fresh.source !== 'github') return null;
	try {
		localStorage.setItem(CACHE_KEY, JSON.stringify({ at: Date.now(), data: fresh }));
	} catch {
		// storage full or blocked: skip the cache
	}
	return fresh;
}
