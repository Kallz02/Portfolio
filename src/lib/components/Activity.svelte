<!--
	04 — Activity. Contribution heatmap, headline stats, language mix and recent commits.
	`data` comes from `+page.server.ts` (src/lib/server/github.ts) at build time; after load the
	section reloads the same data in the browser (src/lib/github.ts, no token, cached 1 h locally).
-->
<script lang="ts">
	import { prefersReducedMotion, reveal } from '#lib/actions/reveal.ts';
	import SectionHead from '#lib/components/SectionHead.svelte';
	import { profile, type Activity } from '#lib/data/site.ts';
	import { loadActivity } from '#lib/github.ts';

	let { data }: { data: Activity } = $props();

	/** Live data from the edge function; until it arrives (or if it fails) the build data shows. */
	let live = $state<Activity | null>(null);
	const a = $derived(live ?? data);

	const MONTHS = [
		'Jan',
		'Feb',
		'Mar',
		'Apr',
		'May',
		'Jun',
		'Jul',
		'Aug',
		'Sep',
		'Oct',
		'Nov',
		'Dec'
	];
	const DAY = 86_400_000;

	// Colours of the language bar, by order. "Other" gets an outline instead.
	const SEG_COLOURS = ['var(--accent)', 'var(--ink)', 'var(--gray)', 'var(--soft)'];
	const segStyle = (i: number, name: string) =>
		name === 'Other'
			? 'background: transparent; border: 1px solid var(--ink);'
			: `background: ${SEG_COLOURS[i] ?? 'var(--soft)'};`;

	const formatDate = (date: string) =>
		new Date(`${date}T00:00:00Z`).toLocaleDateString('en-GB', {
			day: '2-digit',
			month: 'short',
			year: 'numeric',
			timeZone: 'UTC'
		});

	// The last cell of the heatmap is `data.asOf` (build day), so cell (w, d) is that many days earlier.
	// A month label sits on the week that contains the 1st of that month.
	const monthLabels = $derived.by(() => {
		const count = a.weeks.length;
		const labels: { week: number; label: string }[] = [];
		let last = '';
		for (let w = 0; w < count; w++) {
			for (let d = 0; d < 7; d++) {
				const date = new Date(Date.parse(a.asOf) - (count * 7 - 1 - (w * 7 + d)) * DAY);
				if (date.getUTCDate() !== 1) continue;
				const label = MONTHS[date.getUTCMonth()];
				if (label !== last) {
					labels.push({ week: w, label });
					last = label;
				}
				break;
			}
		}
		return labels;
	});

	let heatEl = $state<HTMLDivElement | null>(null);
	let heatOn = $state(false);

	$effect(() => {
		if (!heatEl) return;
		heatEl.scrollLeft = heatEl.scrollWidth;
		// Fade the cells in each time the heatmap comes into view; reset once it is fully off screen.
		const io = new IntersectionObserver(([e]) => (heatOn = e.isIntersecting));
		io.observe(heatEl);
		return () => io.disconnect();
	});

	// Stats render their final value on the server; the count-up only starts on the client.
	// `data` is a prerendered load prop, so capturing it once is intended.
	let statsEl = $state<HTMLDivElement | null>(null);
	// svelte-ignore state_referenced_locally
	let total = $state(data.total);
	// svelte-ignore state_referenced_locally
	let streak = $state(data.longestStreak);

	/** Count the stats from (t0, s0) to the current values over `ms`. */
	let counted = false;
	let run = 0; // bumping it stops a tween that is still running
	function tween(t0: number, s0: number, ms: number) {
		const id = ++run;
		if (prefersReducedMotion()) {
			total = a.total;
			streak = a.longestStreak;
			return;
		}
		const start = performance.now();
		const tick = (now: number) => {
			if (id !== run) return;
			const p = Math.min(1, (now - start) / ms);
			const e = 1 - Math.pow(1 - p, 3);
			total = Math.round(t0 + (a.total - t0) * e);
			streak = Math.round(s0 + (a.longestStreak - s0) * e);
			if (p < 1) requestAnimationFrame(tick);
		};
		requestAnimationFrame(tick);
	}

	$effect(() => {
		if (!statsEl || prefersReducedMotion()) return;
		total = 0;
		streak = 0;
		// Count up each time the stats come into view; back to 0 once they are fully off screen.
		const io = new IntersectionObserver(([e]) => {
			if (e.isIntersecting && !counted) {
				counted = true;
				tween(0, 0, 1200);
			} else if (!e.isIntersecting) {
				run++;
				counted = false;
				total = 0;
				streak = 0;
			}
		});
		io.observe(statsEl);
		return () => io.disconnect();
	});

	// Live refresh in the browser. Cached in localStorage for an hour so reloads don't spend the
	// visitor's 60 GitHub API calls / hour; any failure keeps the build data.
	const CACHE_KEY = 'gh-activity';
	const readCache = (): Activity | null => {
		try {
			const c = JSON.parse(localStorage.getItem(CACHE_KEY) ?? 'null');
			return c && Date.now() - c.at < 3_600_000 ? c.data : null;
		} catch {
			return null;
		}
	};
	$effect(() => {
		const cached = readCache();
		(cached ? Promise.resolve(cached) : loadActivity(fetch))
			.then((fresh) => {
				if (fresh.source !== 'github') return;
				if (!cached) {
					try {
						localStorage.setItem(CACHE_KEY, JSON.stringify({ at: Date.now(), data: fresh }));
					} catch {
						// storage full or blocked: just skip the cache
					}
				}
				const t0 = total;
				const s0 = streak;
				live = fresh;
				// Already counted up: glide to the new numbers. Not yet: the observer counts to them.
				if (counted) tween(t0, s0, 800);
				else if (prefersReducedMotion()) tween(0, 0, 0);
			})
			.catch(() => {});
	});

	const note = $derived(
		a.source === 'github'
			? `Live from github.com/${profile.github} — what I have been building lately.`
			: 'Sample data — the GitHub API was unavailable when this page was built.'
	);
</script>

<section id="activity">
	<div class="wrap">
		<SectionHead num="04" title="Activity" {note} />

		<div class="grid12 top">
			<div class="heat-col">
				<p class="mono">Contributions — last 12 months</p>

				<div class="heat" class:on={heatOn}>
					<div class="days" aria-hidden="true">
						<span style="grid-row: 2">Mon</span>
						<span style="grid-row: 4">Wed</span>
						<span style="grid-row: 6">Fri</span>
					</div>
					<div class="scroll" bind:this={heatEl}>
						<div class="months" style="grid-template-columns: repeat({a.weeks.length}, 12px)">
							{#each monthLabels as m (m.week)}
								<span class="month" style="grid-column: {m.week + 1}">{m.label}</span>
							{/each}
						</div>
						<div class="grid">
							{#each a.weeks as week, w (w)}
								{#each week as level, d (d)}
									<span
										class="cell"
										style="--w: {w}; background: var(--heat-{level})"
										title={`level ${level}`}
									></span>
								{/each}
							{/each}
						</div>
					</div>
				</div>

				<div class="legend mono" use:reveal style="--d: 400ms">
					<span>Less</span>
					{#each [0, 1, 2, 3, 4] as level (level)}
						<span class="key" style="background: var(--heat-{level})"></span>
					{/each}
					<span>More</span>
				</div>
			</div>

			<div class="stats" bind:this={statsEl}>
				<div class="stat" use:reveal style="--d: 0ms">
					<span class="value accent-value">{total.toLocaleString('en-US')}</span>
					<span class="mono">Contributions in the last year</span>
				</div>
				<div class="stat" use:reveal style="--d: 120ms">
					<span class="value">{streak} days</span>
					<span class="mono">Longest streak</span>
				</div>
				<div class="stat" use:reveal style="--d: 240ms">
					<span class="value">{a.topLanguage}</span>
					<span class="mono">Most used language</span>
				</div>
			</div>
		</div>

		<div class="band">
			<hr class="rule heavy" use:reveal={'line'} />
			<div class="grid12 row">
				<p class="mono col-label">Languages</p>
				<div class="col-body">
					<div class="segbar" use:reveal={'grow'}>
						{#each a.languages as lang, i (lang.name)}
							<div class="seg" style="flex: {lang.pct}; {segStyle(i, lang.name)}"></div>
						{/each}
					</div>
					<div class="seglabels" use:reveal style="--d: 500ms">
						{#each a.languages as lang, i (lang.name)}
							<div class="seglabel" style="--pct: {lang.pct}">
								<i class="swatch" style={segStyle(i, lang.name)}></i>
								<span class="mono">{lang.name} {lang.pct}%</span>
							</div>
						{/each}
					</div>
				</div>
			</div>
		</div>

		<div class="band">
			<hr class="rule heavy" use:reveal={'line'} />
			<div class="grid12 row">
				<p class="mono col-label">Recent</p>
				<div class="col-body">
					{#each a.recent as commit, i (commit.url)}
						<a
							class="commit"
							href={commit.url}
							target="_blank"
							rel="noreferrer"
							use:reveal
							style="--d: {i * 60}ms"
						>
							<span class="date mono">{formatDate(commit.date)}</span>
							<span class="repo">{commit.repo}</span>
							<span class="msg">{commit.message}</span>
							<span class="kind mono accent">Commit</span>
						</a>
					{/each}
				</div>
			</div>
		</div>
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
	.heat-col {
		grid-column: 1 / 9;
		min-width: 0;
	}
	.heat-col > .mono {
		margin: 0 0 14px;
	}

	/* ---------- Heatmap ---------- */
	.heat {
		display: flex;
		gap: 6px;
		align-items: flex-start;
	}
	.days {
		flex: 0 0 28px;
		display: grid;
		grid-template-rows: repeat(7, 12px);
		row-gap: 2px;
		padding-top: 17px;
		font-family: var(--font-mono);
		font-size: 9px;
		letter-spacing: 0.04em;
		text-transform: uppercase;
		color: var(--gray);
		line-height: 12px;
	}
	.scroll {
		overflow-x: auto;
		padding-bottom: 4px;
		min-width: 0;
	}
	.months {
		display: grid;
		column-gap: 2px;
		height: 17px;
		font-family: var(--font-mono);
		font-size: 9px;
		letter-spacing: 0.04em;
		color: var(--gray);
	}
	.month {
		white-space: nowrap;
		line-height: 13px;
	}
	.grid {
		display: grid;
		grid-auto-flow: column;
		grid-template-rows: repeat(7, 12px);
		grid-auto-columns: 12px;
		gap: 2px;
	}
	.cell {
		width: 12px;
		height: 12px;
		display: block;
	}
	@media (prefers-reduced-motion: no-preference) {
		.heat.on .cell {
			animation: cell-in 420ms var(--ease-out) both;
			animation-delay: calc(var(--w) * 12ms);
		}
	}
	@keyframes cell-in {
		from {
			opacity: 0;
		}
	}

	.legend {
		display: flex;
		align-items: center;
		gap: 5px;
		margin-top: 12px;
		font-size: 9px;
	}
	.key {
		width: 11px;
		height: 11px;
		display: block;
	}

	/* ---------- Stats ---------- */
	.stats {
		grid-column: 9 / 13;
		display: flex;
		flex-direction: column;
		gap: 22px;
	}
	.stat {
		display: flex;
		flex-direction: column;
		gap: 4px;
	}
	.value {
		font-size: 44px;
		font-weight: 700;
		letter-spacing: -0.04em;
		line-height: 1;
		color: var(--ink);
	}
	.accent-value {
		color: var(--accent-text);
	}

	/* ---------- Languages + recent ---------- */
	.band {
		margin-top: 60px;
	}
	.row {
		padding-top: 16px;
		align-items: start;
	}
	.col-label {
		grid-column: 1 / 3;
		margin: 0;
	}
	.col-body {
		grid-column: 3 / 13;
		min-width: 0;
	}
	.segbar {
		display: flex;
		height: 22px;
		width: 100%;
		transform-origin: left;
	}
	.seg {
		min-width: 2px;
		box-sizing: border-box;
	}
	.seglabels {
		display: flex;
		margin-top: 8px;
	}
	.seglabel {
		flex: var(--pct);
		min-width: 0;
		padding-right: 10px;
	}
	.swatch {
		display: none;
		width: 8px;
		height: 8px;
		flex: none;
	}
	.seglabel .mono {
		display: block;
		white-space: nowrap;
		overflow: hidden;
		text-overflow: ellipsis;
		font-size: 10px;
	}

	.commit {
		display: grid;
		grid-template-columns: 120px 220px 1fr 80px;
		align-items: center;
		gap: 16px;
		min-height: 54px;
		padding: 8px 10px;
		border-top: 1px solid var(--soft);
		transition: background-color 200ms;
	}
	.commit:first-child {
		border-top-color: var(--ink);
	}
	.commit:hover {
		background: var(--paper);
	}
	.commit:hover .msg {
		color: var(--accent-text);
	}
	.date {
		font-size: 11px;
	}
	.repo {
		font-size: 16px;
		font-weight: 700;
		white-space: nowrap;
		overflow: hidden;
		text-overflow: ellipsis;
	}
	.msg {
		font-size: 16px;
		color: var(--ink);
		white-space: nowrap;
		overflow: hidden;
		text-overflow: ellipsis;
		transition: color 200ms;
	}
	.kind {
		text-align: right;
	}

	/* ---------- Breakpoints ---------- */
	@media (max-width: 1023px) {
		.top {
			row-gap: 32px;
		}
		.heat-col {
			grid-column: 1 / -1;
		}
		.stats {
			grid-column: 1 / -1;
			flex-direction: row;
			gap: 24px;
		}
		.stat {
			flex: 1;
		}
		.value {
			font-size: 34px;
		}
		.col-label {
			grid-column: 1 / 3;
		}
		.col-body {
			grid-column: 3 / 13;
		}
		/* Segments get too narrow for their labels: show a wrapped legend with colour keys instead. */
		.seglabels {
			flex-wrap: wrap;
			gap: 8px 16px;
		}
		.seglabel {
			flex: none;
			display: flex;
			align-items: center;
			gap: 6px;
			padding-right: 0;
		}
		.swatch {
			display: block;
		}
		/* Too narrow for the 4-column commit row: date + repo, message below. */
		.commit {
			grid-template-columns: auto 1fr;
			row-gap: 4px;
			padding: 10px 0;
		}
		.date {
			grid-column: 1;
		}
		.repo {
			grid-column: 2;
			text-align: right;
		}
		.msg {
			grid-column: 1 / -1;
			white-space: normal;
		}
		.kind {
			display: none;
		}
	}

	@media (max-width: 639px) {
		section {
			padding-bottom: 80px;
		}
		.band {
			margin-top: 40px;
		}
		.col-label,
		.col-body {
			grid-column: 1 / -1;
		}
		.col-body {
			margin-top: 12px;
		}
		.value {
			font-size: 28px;
		}
		.stats {
			flex-wrap: wrap;
			gap: 14px 24px;
		}
		.stat {
			flex: 1 1 auto;
		}
	}
</style>
