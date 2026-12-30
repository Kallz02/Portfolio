<!--
	Latest commits as a graph: one coloured line per repo, one dot per run (commits in a row in the
	same repo). Each run opens to list its commits; the first one starts open.
-->
<script lang="ts">
	import { reveal } from '#lib/actions/reveal.ts';
	import { githubUser, type Activity } from '#lib/data/activity.ts';
	import { languageColour } from '#lib/data/brands.ts';

	let { runs }: { runs: Activity['recent'] } = $props();
	type Run = Activity['recent'][number];

	const lanes = $derived([...new Set(runs.map((r) => r.repo))]);
	const colours = $derived(
		new Map(runs.map((r) => [r.repo, languageColour(r.language ?? 'Other')] as const))
	);

	/** Runs opened or closed by the visitor, by run id, so a live refresh keeps them that way. */
	let toggled = $state<Record<string, boolean>>({});
	const isOpen = (run: Run, i: number) => toggled[run.id] ?? i === 0;
	const anyOpen = $derived(runs.some(isOpen));

	function toggleAll() {
		const open = !anyOpen;
		for (const run of runs) toggled[run.id] = open;
	}

	const repoName = (repo: string) => repo.split('/')[1];

	const day = (date: string) =>
		new Date(`${date.slice(0, 10)}T00:00:00Z`).toLocaleDateString('en-GB', {
			day: '2-digit',
			month: 'short',
			timeZone: 'UTC'
		});

	/** "30 Dec", or "28 Dec – 30 Dec" when the run covers more than one day. */
	function when(run: Run): string {
		const [from, to] = [day(run.from), day(run.commits[0].date)];
		return from === to ? to : `${from} – ${to}`;
	}
</script>

<div class="head">
	<ul class="legend">
		{#each lanes as repo (repo)}
			<li><i style="background: {colours.get(repo)}"></i>{repoName(repo)}</li>
		{/each}
	</ul>
	<button type="button" class="mono all" onclick={toggleAll}>
		{anyOpen ? 'Collapse all' : 'Expand all'}
	</button>
</div>

<div class="graph" style="--lanes: {lanes.length}">
	{#each lanes as repo, i (repo)}
		<span class="lane" style="--lane: {i}; background: {colours.get(repo)}"></span>
	{/each}

	{#each runs as run, i (run.id)}
		{@const oneDay = run.from.slice(0, 10) === run.commits[0].date.slice(0, 10)}
		<details
			style="--lane: {lanes.indexOf(run.repo)}; --colour: {colours.get(run.repo)}"
			bind:open={() => isOpen(run, i), (open) => (toggled[run.id] = open)}
		>
			<summary>
				<span class="text" use:reveal>
					<strong>{repoName(run.repo)}</strong>
					<span class="latest">{run.commits[0].message}</span>
					<span class="mono when">
						{run.count}
						{run.count === 1 ? 'commit' : 'commits'} · {when(run)}
					</span>
				</span>
				<span class="sign" aria-hidden="true"></span>
			</summary>

			<div class="commits">
				{#each run.commits as commit (commit.sha)}
					<a href={commit.url} target="_blank" rel="noreferrer">
						<span class="mono">{oneDay ? commit.date.slice(11) : day(commit.date)}</span>
						<span class="msg">{commit.message}</span>
						<span class="mono kind">{commit.kind}</span>
					</a>
				{/each}
				{#if run.count > run.commits.length}
					<a
						class="mono more"
						href="https://github.com/{run.repo}/commits?author={githubUser}"
						target="_blank"
						rel="noreferrer"
					>
						+ {run.count - run.commits.length} more on GitHub ↗
					</a>
				{/if}
			</div>
		</details>
	{/each}
</div>

<style>
	.head {
		display: flex;
		align-items: flex-start;
		justify-content: space-between;
		gap: 16px;
		padding-bottom: 14px;
	}
	.legend {
		display: flex;
		flex-wrap: wrap;
		gap: 6px 24px;
		margin: 0;
		padding: 0;
		list-style: none;
		font-size: 15px;
		font-weight: 500;
	}
	.legend li {
		display: flex;
		align-items: center;
		gap: 9px;
	}
	.legend i {
		width: 9px;
		height: 9px;
		border-radius: 50%;
	}
	.all {
		flex: none;
		padding: 6px 10px;
		border: 1px solid var(--soft);
		background: none;
		cursor: pointer;
	}
	.all:hover {
		border-color: var(--ink);
		color: var(--ink);
	}

	/* ---------- Lanes and dots ---------- */
	.graph {
		--step: 24px;
		position: relative;
		/* lets an opening run animate to its own height; browsers without it open at once */
		interpolate-size: allow-keywords;
	}
	.lane {
		position: absolute;
		top: 0;
		bottom: 0;
		left: calc(var(--lane) * var(--step) + 7px);
		width: 2px;
		opacity: 0.55;
	}
	details {
		position: relative;
		padding-left: calc(var(--lanes) * var(--step) + 14px);
	}
	summary {
		display: flex;
		align-items: center;
		gap: 16px;
		min-height: 54px;
		padding: 10px 0;
		border-bottom: 1px solid var(--soft);
		list-style: none;
		cursor: pointer;
	}
	summary::-webkit-details-marker {
		display: none;
	}
	summary::before {
		content: '';
		position: absolute;
		top: 19px;
		left: calc(var(--lane) * var(--step));
		width: 16px;
		height: 16px;
		border-radius: 50%;
		background: var(--colour);
		box-shadow: 0 0 0 4px var(--bg);
	}

	/* ---------- Run ---------- */
	.text {
		display: flex;
		flex: 1;
		align-items: baseline;
		gap: 14px;
		min-width: 0;
		font-size: 17px;
	}
	.latest {
		flex: 1;
		min-width: 0;
		overflow: hidden;
		color: var(--gray);
		text-overflow: ellipsis;
		white-space: nowrap;
	}
	.when {
		white-space: nowrap;
	}
	/* plus sign that turns into a minus */
	.sign {
		position: relative;
		flex: none;
		width: 26px;
		height: 26px;
		border: 1px solid var(--soft);
	}
	.sign::before,
	.sign::after {
		content: '';
		position: absolute;
		top: 11.5px;
		right: 7px;
		left: 7px;
		height: 1px;
		background: var(--ink);
	}
	.sign::after {
		transform: rotate(90deg);
		transition: transform 300ms var(--ease-out);
	}
	details[open] .sign::after {
		transform: none;
	}
	summary:hover .sign {
		background: var(--ink);
	}
	summary:hover .sign::before,
	summary:hover .sign::after {
		background: var(--bg);
	}

	/* ---------- Commits ---------- */
	.commits {
		padding: 8px 0 14px;
	}
	.commits a:not(.more) {
		display: grid;
		grid-template-columns: 60px minmax(0, 1fr) auto;
		align-items: baseline;
		gap: 12px;
		margin: 0 -10px;
		padding: 7px 10px;
		font-size: 16px;
		transition: background-color 200ms;
	}
	.commits a:not(.more):hover {
		background: var(--paper);
	}
	.commits a:hover .msg {
		color: var(--accent-text);
	}
	.msg {
		overflow: hidden;
		text-overflow: ellipsis;
		white-space: nowrap;
		transition: color 200ms;
	}
	.more {
		display: inline-block;
		padding: 8px 0 4px;
	}
	.more:hover {
		color: var(--ink);
	}

	@media (prefers-reduced-motion: no-preference) {
		details::details-content {
			height: 0;
			overflow: clip;
			overflow-clip-margin: 10px;
			transition:
				height 350ms var(--ease-out),
				content-visibility 350ms allow-discrete;
		}
		details[open]::details-content {
			height: auto;
		}
	}

	@media (max-width: 639px) {
		.graph {
			--step: 16px;
		}
		.text {
			flex-direction: column;
			gap: 3px;
			font-size: 16px;
		}
		.latest {
			white-space: normal;
		}
		.commits a:not(.more) {
			grid-template-columns: minmax(0, 1fr) auto;
		}
		.msg {
			order: -1;
			white-space: normal;
		}
		.kind {
			display: none;
		}
	}
</style>
