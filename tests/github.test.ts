// Run with `npm test` (node:test, no extra dependencies). Lives outside src/ so svelte-check,
// which has no Node types, does not type-check it.
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { sampleActivity, type Activity } from '#lib/data/activity.ts';
import { loadActivity, loadActivityCached } from '#lib/github.ts';

const DAY = 86_400_000;
const AS_OF = '2026-12-02'; // a Wednesday: the heatmap gets 54 weeks with 3 empty cells at the end

/** 371 days ending AS_OF, level 0 except a 5-day run (days -10..-6) and a 3-day run ending AS_OF. */
function contributionDays() {
	return Array.from({ length: 371 }, (_, i) => {
		const ago = 370 - i;
		const level = ago >= 6 && ago <= 10 ? 2 : ago <= 2 ? 3 : 0;
		return { date: new Date(Date.parse(AS_OF) - ago * DAY).toISOString().slice(0, 10), level };
	});
}

const commit = (sha: string, date: string, repo: string) => ({
	sha: sha.padEnd(40, '0'),
	html_url: `https://github.com/${repo}/commit/${sha}`,
	commit: { message: `${sha}\nbody`, author: { date } },
	repository: { full_name: repo }
});

/** A fake fetch that answers each URL from `routes`; anything missing is a 403. */
function fakeFetch(routes: Record<string, unknown>): typeof fetch {
	return (async (input: string | URL | Request) => {
		const url = decodeURIComponent(String(input));
		const key = Object.keys(routes).find((k) => url.includes(k));
		return key
			? routes[key] instanceof Response
				? routes[key]
				: new Response(JSON.stringify(routes[key]), { status: 200 })
			: new Response('rate limited', { status: 403 });
	}) as typeof fetch;
}

const contributions = { total: { lastYear: 42 }, contributions: contributionDays() };

test('contributions: last week holds asOf, streak counts consecutive days', async () => {
	const a = await loadActivity(fakeFetch({ 'github-contributions-api': contributions }));
	assert.equal(a.source, 'github');
	assert.equal(a.asOf, AS_OF);
	assert.equal(a.total, 42);
	assert.equal(a.longestStreak, 5);
	assert.equal(a.weeks.length, 54);
	const last = a.weeks.at(-1)!;
	const wd = new Date(AS_OF).getUTCDay();
	assert.equal(last[wd], 3, 'asOf sits in the last week at its weekday');
	assert.deepEqual(last.slice(wd + 1), [0, 0, 0], 'days after asOf are empty padding');
});

test('search rate-limited: commits and languages keep the fallback, not the sample', async () => {
	const fallback: Activity = {
		...sampleActivity,
		topLanguage: 'Build-time language',
		recent: [{ sha: 'b', date: '2026-12-01', repo: 'x/y', message: 'build data', url: 'u' }]
	};
	const a = await loadActivity(fakeFetch({ 'github-contributions-api': contributions }), fallback);
	assert.equal(a.source, 'github');
	assert.deepEqual(a.recent, fallback.recent);
	assert.equal(a.topLanguage, 'Build-time language');
});

test('organization repos: commits are listed and weigh the language mix', async () => {
	const a = await loadActivity(
		fakeFetch({
			'sort=author-date': {
				items: [
					commit('late', '2026-12-01T23:00:00.000+05:30', 'org/a'),
					commit('a2', '2026-12-01T22:00:00.000+05:30', 'org/a'),
					commit('a3', '2026-12-01T21:00:00.000+05:30', 'org/a'),
					commit('a4', '2026-12-01T20:00:00.000+05:30', 'org/a'),
					commit('a5', '2026-12-01T19:00:00.000+05:30', 'org/a'),
					commit('early', '2026-12-01T01:00:00.000+05:30', 'u/b')
				]
			},
			'/search/repositories': {
				items: [
					{ full_name: 'org/a', language: 'Rust' },
					{ full_name: 'u/b', language: 'Kotlin' },
					{ full_name: 'org/docs', language: null }
				]
			},
			'/repos/org/a/commits': new Response('[{}]', {
				headers: {
					link: '<https://api.github.com/x?per_page=1&page=2>; rel="next", <https://api.github.com/x?per_page=1&page=3>; rel="last"'
				}
			}),
			'/repos/u/b/commits': [{}] // one page, no link header
		})
	);
	assert.deepEqual(
		a.recent.map((c) => [c.repo, c.message, c.date]),
		[
			['org/a', 'late', '2026-12-01'],
			['org/a', 'a2', '2026-12-01'],
			['org/a', 'a3', '2026-12-01'],
			['u/b', 'early', '2026-12-01']
		]
	);
	assert.deepEqual(a.languages, [
		{ name: 'Rust', pct: 75 },
		{ name: 'Kotlin', pct: 25 }
	]);
	assert.equal(a.topLanguage, 'Rust');
});

test('browser cache: reused within a deploy, dropped by a new one', async () => {
	const store = new Map<string, string>();
	Object.defineProperty(globalThis, 'localStorage', {
		value: {
			getItem: (k: string) => store.get(k) ?? null,
			setItem: (k: string, v: string) => store.set(k, v)
		}
	});
	const load = async (total: number, version: string) => {
		const data = { ...contributions, total: { lastYear: total } };
		const fetchFn = fakeFetch({ 'github-contributions-api': data });
		return (await loadActivityCached(fetchFn, sampleActivity, version))?.total;
	};
	assert.equal(await load(1, 'v1'), 1);
	assert.equal(await load(2, 'v1'), 1);
	assert.equal(await load(3, 'v2'), 3);
});

test('sample commits have unique shas (RecentCommits keys on sha)', () => {
	const shas = sampleActivity.recent.map((c) => c.sha);
	assert.equal(new Set(shas).size, shas.length);
});
