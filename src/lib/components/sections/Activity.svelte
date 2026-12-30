<!--
	04 — Activity. Contribution heatmap, headline stats, language mix and recent commits.
	`data` is loaded at build time (+page.server.ts); after load, and every hour while the page stays
	open, the section reloads it live in the browser (src/lib/github.ts: no token, cached for an hour).
	It keeps the last good data on failure.
-->
<script lang="ts">
	import { version } from '$app/env';
	import ActivityRow from '#lib/components/activity/ActivityRow.svelte';
	import ActivityStats from '#lib/components/activity/ActivityStats.svelte';
	import ContributionHeatmap from '#lib/components/activity/ContributionHeatmap.svelte';
	import LanguageBar from '#lib/components/activity/LanguageBar.svelte';
	import RecentCommits from '#lib/components/activity/RecentCommits.svelte';
	import SectionHead from '#lib/components/SectionHead.svelte';
	import type { Activity } from '#lib/data/activity.ts';
	import { profile } from '#lib/data/profile.ts';
	import { loadActivityCached } from '#lib/github.ts';

	let { data }: { data: Activity } = $props();

	/** Live data from GitHub; until it arrives (or if it fails) the build data shows. */
	let live = $state<Activity | null>(null);
	const a = $derived(live ?? data);

	$effect(() => {
		const refresh = () =>
			loadActivityCached(fetch, data, version)
				.then((fresh) => {
					if (fresh) live = fresh;
				})
				.catch(() => {});
		refresh();
		// asks often, but GitHub is only called again once the hour-long cache has run out
		const timer = setInterval(refresh, 5 * 60_000);
		return () => clearInterval(timer);
	});

	const note = $derived(
		a.source === 'github'
			? `Live from github.com/${profile.github} — what I have been building lately.`
			: 'Sample data — the GitHub API was unavailable when this page was built.'
	);
</script>

<section id="activity">
	<div class="wrap">
		<SectionHead id="activity" {note} />

		<div class="grid12 top">
			<ContributionHeatmap weeks={a.weeks} asOf={a.asOf} />
			<ActivityStats total={a.total} streak={a.longestStreak} topLanguage={a.topLanguage} />
		</div>

		<ActivityRow label="Languages">
			<LanguageBar languages={a.languages} />
		</ActivityRow>

		<ActivityRow label="Recent">
			<RecentCommits commits={a.recent} />
		</ActivityRow>
	</div>
</section>

<style>
	section {
		padding-bottom: 110px;
	}
	.top {
		row-gap: 40px;
		align-items: start;
	}

	@media (max-width: 1023px) {
		.top {
			row-gap: 32px;
		}
	}

	@media (max-width: 639px) {
		section {
			padding-bottom: 80px;
		}
	}
</style>
