// Run with `npm test` (node:test, no extra dependencies). Lives outside src/ so svelte-check,
// which has no Node types, does not type-check it.
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { sampleActivity, type Activity } from '#lib/data/activity.ts';
import { loadActivity } from '#lib/github.ts';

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

const commit = (sha: string, date: string) => ({
	sha: sha.padEnd(40, '0'),
	html_url: `https://github.com/x/${sha}`,
	commit: { message: `${sha}\nbody`, author: { date } }
});

/** A fake fetch that answers each URL from `routes`; anything missing is a 403. */
function fakeFetch(routes: Record<string, unknown>): typeof fetch {
	return (async (input: string | URL | Request) => {
		const url = String(input);
		const key = Object.keys(routes).find((k) => url.includes(k));
		return key
			? new Response(JSON.stringify(routes[key]), { status: 200 })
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

test('repos rate-limited: commits and languages keep the fallback, not the sample', async () => {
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

test('recent commits: same-day commits sort by time across repos', async () => {
	const a = await loadActivity(
		fakeFetch({
			'/repos?': [
				{ full_name: 'u/a', language: 'TypeScript' },
				{ full_name: 'u/b', language: 'Kotlin' }
			],
			'/repos/u/a/commits': [commit('early', '2026-12-01T01:00:00Z')],
			'/repos/u/b/commits': [commit('late', '2026-12-01T23:00:00Z')]
		})
	);
	assert.deepEqual(
		a.recent.map((c) => [c.message, c.date]),
		[
			['late', '2026-12-01'],
			['early', '2026-12-01']
		]
	);
	assert.deepEqual(a.languages, [
		{ name: 'TypeScript', pct: 50 },
		{ name: 'Kotlin', pct: 50 }
	]);
});

test('sample commits have unique shas (RecentCommits keys on sha)', () => {
	const shas = sampleActivity.recent.map((c) => c.sha);
	assert.equal(new Set(shas).size, shas.length);
});
