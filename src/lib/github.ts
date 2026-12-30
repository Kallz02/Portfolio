/**
 * GitHub data for the Activity section — no token, no server.
 * Runs at build time (prerender via +page.server.ts) and again in the visitor's browser.
 *
 *   contributions  github-contributions-api.jogruber.de (free, CORS-enabled; github.com's own
 *                  contributions page blocks browsers)
 *   repos, commits api.github.com (CORS-enabled; unauthenticated limits per visitor IP: 10 searches
 *                  / minute, 60 other calls / hour)
 *
 * Commits and languages cover public work in organizations too. Private repos only count towards
 * the calendar and its total, as on the GitHub profile.
 *
 * Every request is time-boxed to 6 s and every part falls back to `sampleActivity`,
 * so `loadActivity` never throws. In the browser use `loadActivityCached`.
 */
import { githubOrgs, githubUser, sampleActivity, type Activity } from '#lib/data/activity.ts';

const TIMEOUT_MS = 6000;
const DAY_MS = 86_400_000;
const USER = githubUser;

type ContributionDay = { date: string; level: number };

type GhRepo = { language: string | null; full_name: string };
type GhCommit = {
	sha: string;
	html_url: string;
	commit: { message: string; author: { date: string } };
	repository: { full_name: string };
};

// Accept is CORS-safelisted, so browsers send these calls without a preflight.
const GH_HEADERS = { Accept: 'application/vnd.github+json' };

/** GET a URL. Throws on network error, timeout or a non-2xx status. */
async function get(
	fetchFn: typeof globalThis.fetch,
	url: string,
	headers?: Record<string, string>
): Promise<Response> {
	const res = await fetchFn(url, { headers, signal: AbortSignal.timeout(TIMEOUT_MS) });
	if (!res.ok) throw new Error(`GET ${url} → ${res.status}`);
	return res;
}

/** Contributions calendar for the last year: daily levels (0–4), total and longest streak. */
async function loadContributions(
	fetchFn: typeof globalThis.fetch
): Promise<Pick<Activity, 'weeks' | 'total' | 'longestStreak' | 'asOf'>> {
	const res = await get(fetchFn, `https://github-contributions-api.jogruber.de/v4/${USER}?y=last`);
	const json = (await res.json()) as {
		total?: { lastYear?: number };
		contributions?: ContributionDay[];
	};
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

/** The first page of a GitHub search. */
async function search<T>(
	fetchFn: typeof globalThis.fetch,
	what: 'commits' | 'repositories',
	q: string,
	params: string
): Promise<T[]> {
	const url = `https://api.github.com/search/${what}?q=${encodeURIComponent(q)}&${params}`;
	return (await (await get(fetchFn, url, GH_HEADERS)).json()).items;
}

/** How many commits I made in `repo` since `since`: one commit per page, so the last page number. */
async function countCommits(
	fetchFn: typeof globalThis.fetch,
	repo: string,
	since: string
): Promise<number> {
	const url = `https://api.github.com/repos/${repo}/commits?author=${USER}&since=${since}&per_page=1`;
	const res = await get(fetchFn, url, GH_HEADERS);
	const last = res.headers.get('link')?.match(/[?&]page=(\d+)>; rel="last"/);
	return last ? Number(last[1]) : (await res.json()).length; // no link header: 0 or 1 commit
}

const yearAgo = () => new Date(Date.now() - 365 * DAY_MS).toISOString().slice(0, 10);

/** Public repos, own and in organizations, pushed to in the last year; the newest push first. */
function loadRepos(fetchFn: typeof globalThis.fetch): Promise<GhRepo[]> {
	const owners = [`user:${USER}`, ...githubOrgs.map((org) => `org:${org}`)].join(' ');
	return search<GhRepo>(
		fetchFn,
		'repositories',
		`${owners} pushed:>=${yearAgo()}`,
		'sort=updated&per_page=100'
	);
}

/** Conventional-commit prefix → the label shown beside the message. */
const KINDS = new Map([
	['feat', 'Feature'],
	['fix', 'Fix'],
	['ui', 'Design'],
	['perf', 'Speed'],
	['refactor', 'Refactor'],
	['docs', 'Docs'],
	['test', 'Tests'],
	['build', 'Build'],
	['ci', 'Build'],
	['chore', 'Chore']
]);

/** "fix(app): stop the tap (#12)" → kind "Fix", message "Stop the tap". */
function parseMessage(raw: string): { kind: string; message: string } {
	const title = raw.split('\n')[0].replace(/ \(#\d+\)$/, '');
	const [, prefix = '', rest = ''] = title.match(/^(\w+)(?:\([^)]*\))?!?: (.+)$/) ?? [];
	const kind = KINDS.get(prefix.toLowerCase()) ?? '';
	// capitalize the first word, but leave names such as "iOS" alone
	const message = (kind ? rest : title).replace(
		/^[a-z]+(?![A-Za-z])/,
		(word) => word[0].toUpperCase() + word.slice(1)
	);
	return { kind, message };
}

const LOADED = 100;
const RUNS = 9;
const COMMITS_PER_RUN = 6;

/**
 * My newest commits in any public repo, organizations included, as runs: commits in a row in the
 * same repo. Each run keeps its newest commits and counts the rest.
 */
async function loadRecent(
	fetchFn: typeof globalThis.fetch,
	repos: Promise<GhRepo[]>
): Promise<Activity['recent']> {
	const [items, known] = await Promise.all([
		search<GhCommit>(
			fetchFn,
			'commits',
			`author:${USER}`,
			`sort=author-date&order=desc&per_page=${LOADED}`
		),
		repos.catch((): GhRepo[] => []) // only the lane colours need them
	]);
	if (items.length < 1) throw new Error('no commits found');

	const runs: Activity['recent'] = [];
	for (const c of items) {
		const repo = c.repository.full_name;
		const date = c.commit.author.date.slice(0, 16); // my local time, as GitHub sends it
		let run = runs.at(-1);
		if (!run || run.repo !== repo) {
			const language = known.find((r) => r.full_name === repo)?.language ?? null;
			run = { id: '', repo, language, from: date, count: 0, commits: [] };
			runs.push(run);
		}
		run.id = c.html_url; // the oldest commit: stays the same when the run grows
		run.from = date;
		run.count++;
		if (run.commits.length < COMMITS_PER_RUN) {
			run.commits.push({
				sha: c.sha.slice(0, 7),
				date,
				...parseMessage(c.commit.message),
				url: c.html_url
			});
		}
	}
	// The oldest run may go on past the commits loaded, so its count would be wrong.
	if (items.length === LOADED && runs.length > 1) runs.pop();
	return runs.slice(0, RUNS);
}

/**
 * Language mix of the last year's commits, own and organization repos: each repo's main language,
 * weighted by my commits there. Top four plus "Other".
 */
async function loadLanguages(
	fetchFn: typeof globalThis.fetch,
	allRepos: Promise<GhRepo[]>
): Promise<Pick<Activity, 'languages' | 'topLanguage'>> {
	const since = yearAgo();
	// shortcut: 20 repos, one call each out of 60 an hour; use a token once more are active.
	const repos = (await allRepos).filter((r) => r.language).slice(0, 20);

	const counts = new Map<string, number>();
	let total = 0;
	await Promise.all(
		repos.map(async ({ full_name, language }) => {
			const commits = await countCommits(fetchFn, full_name, since);
			counts.set(language!, (counts.get(language!) ?? 0) + commits);
			total += commits;
		})
	);
	if (total === 0) throw new Error('no languages found');

	const ranked = [...counts.entries()].filter(([, n]) => n > 0).sort((a, b) => b[1] - a[1]);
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
	const repos = loadRepos(fetchFn);
	const [contributions, recent, { languages, topLanguage }] = await Promise.all([
		loadContributions(fetchFn).catch(() => null),
		loadRecent(fetchFn, repos).catch(() => fallback.recent),
		loadLanguages(fetchFn, repos).catch(() => fallback)
	]);

	return {
		source: contributions ? 'github' : 'sample',
		asOf: contributions?.asOf ?? fallback.asOf,
		weeks: contributions?.weeks ?? fallback.weeks,
		total: contributions?.total ?? fallback.total,
		longestStreak: contributions?.longestStreak ?? fallback.longestStreak,
		topLanguage,
		languages,
		recent
	};
}

const CACHE_KEY = 'gh-activity';
const CACHE_MS = 3_600_000;

/**
 * Browser only. `loadActivity`, cached in localStorage for an hour so reloads don't spend the
 * visitor's GitHub calls. Parts that fail keep `fallback` (the build data).
 * A new deploy (`version`) drops the cache. Resolves `null` when GitHub was unreachable: keep the
 * build data.
 */
export async function loadActivityCached(
	fetchFn: typeof globalThis.fetch,
	fallback: Activity,
	version: string
): Promise<Activity | null> {
	try {
		const cached = JSON.parse(localStorage.getItem(CACHE_KEY) ?? 'null');
		if (cached?.version === version && Date.now() - cached.at < CACHE_MS)
			return cached.data as Activity;
	} catch {
		// unreadable or blocked storage: load fresh
	}
	const fresh = await loadActivity(fetchFn, fallback);
	if (fresh.source !== 'github') return null;
	try {
		localStorage.setItem(CACHE_KEY, JSON.stringify({ at: Date.now(), version, data: fresh }));
	} catch {
		// storage full or blocked: skip the cache
	}
	return fresh;
}
