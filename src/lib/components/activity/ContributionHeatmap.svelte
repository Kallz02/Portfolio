<!--
	GitHub-style contribution heatmap: 53–54 weeks × 7 days, month labels on top, Less → More legend.
	The cells fade in, week by week, each time the heatmap comes into view.
-->
<script lang="ts">
	import { reveal } from '#lib/actions/reveal.ts';

	let {
		weeks,
		asOf
	}: {
		/** Oldest week first, Sunday first; each day is a heat level 0–4. */
		weeks: number[][];
		/** 'YYYY-MM-DD' of the last cell. */
		asOf: string;
	} = $props();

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

	// The last week contains `asOf` (later days are empty padding), so the first cell is the Sunday
	// `count - 1` weeks before asOf's week. A month label sits on the week that contains the 1st.
	const monthLabels = $derived.by(() => {
		const count = weeks.length;
		const start = Date.parse(asOf) - (new Date(asOf).getUTCDay() + (count - 1) * 7) * DAY;
		const labels: { week: number; label: string }[] = [];
		let last = '';
		for (let w = 0; w < count; w++) {
			for (let d = 0; d < 7; d++) {
				const date = new Date(start + (w * 7 + d) * DAY);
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

	let scroller = $state<HTMLDivElement>();
	let inView = $state(false);

	$effect(() => {
		if (!scroller) return;
		// On narrow screens show the latest weeks first.
		scroller.scrollLeft = scroller.scrollWidth;
		// Fade the cells in each time the heatmap comes into view; reset once it is fully off screen.
		const io = new IntersectionObserver(([e]) => (inView = e.isIntersecting));
		io.observe(scroller);
		return () => io.disconnect();
	});
</script>

<div class="heat-col">
	<p class="mono">Contributions — last 12 months</p>

	<div class="heat" class:on={inView}>
		<div class="days" aria-hidden="true">
			<span style="grid-row: 2">Mon</span>
			<span style="grid-row: 4">Wed</span>
			<span style="grid-row: 6">Fri</span>
		</div>
		<div class="scroll" bind:this={scroller}>
			<div class="months" style="grid-template-columns: repeat({weeks.length}, var(--cell))">
				{#each monthLabels as m (m.week)}
					<span class="month" style="grid-column: {m.week + 1}">{m.label}</span>
				{/each}
			</div>
			<div class="grid">
				{#each weeks as week, w (w)}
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

<style>
	.heat-col {
		--cell: 13px;
		--gap: 3px;
		grid-column: 1 / 9;
		min-width: 0;
	}
	.heat-col > .mono {
		margin: 0 0 14px;
	}
	.heat {
		display: flex;
		gap: 6px;
		align-items: flex-start;
	}
	.days {
		flex: 0 0 28px;
		display: grid;
		grid-template-rows: repeat(7, var(--cell));
		row-gap: var(--gap);
		padding-top: 17px;
		font-family: var(--font-mono);
		font-size: 9px;
		letter-spacing: 0.04em;
		text-transform: uppercase;
		color: var(--gray);
		line-height: var(--cell);
	}
	.scroll {
		overflow-x: auto;
		padding-bottom: 4px;
		min-width: 0;
	}
	.months {
		display: grid;
		column-gap: var(--gap);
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
		grid-template-rows: repeat(7, var(--cell));
		grid-auto-columns: var(--cell);
		gap: var(--gap);
	}
	.cell {
		width: var(--cell);
		height: var(--cell);
		display: block;
		border-radius: 3px;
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
		border-radius: 3px;
	}

	@media (max-width: 1399px) {
		.heat-col {
			--cell: 12px;
			--gap: 2px;
		}
	}
	@media (max-width: 1023px) {
		.heat-col {
			grid-column: 1 / -1;
		}
	}
</style>
