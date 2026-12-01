<!--
	Desktop timeline chart (≥ 1024 px): year strip with milestones, one bar per entry.
	Click a bar or use ← → to change the selection (`sel`, bound by the Timeline section).
-->
<script lang="ts">
	import { tick } from 'svelte';
	import { reveal } from '#lib/actions/reveal.ts';
	import { milestones, timeline } from '#lib/data/timeline.ts';
	import {
		axisLines,
		axisPercent,
		axisYears,
		dateRange,
		span,
		toYear
	} from '#lib/utils/timeline.ts';

	let { sel = $bindable() }: { sel: number } = $props();

	/** Percent across the chart for a decimal year. */
	const x = axisPercent;

	let rows = $state<HTMLButtonElement[]>([]);
	const selSpan = $derived(span(timeline[sel]));

	// ← → move the selection to the previous / next row and keep keyboard focus on it.
	async function onkeydown(event: KeyboardEvent) {
		if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
		event.preventDefault();
		const next = sel + (event.key === 'ArrowRight' ? 1 : -1);
		if (next < 0 || next >= timeline.length) return;
		sel = next;
		await tick();
		rows[next]?.focus();
	}
</script>

<div class="chart">
	<div class="plot">
		<div class="lines" aria-hidden="true">
			{#each axisLines as year (year)}
				<span class="vline" style={`left: ${x(year)}%`}></span>
			{/each}
		</div>

		<div class="years" style={`grid-template-columns: repeat(${axisYears.length}, 1fr)`}>
			{#each axisYears as year, i (year)}
				<div
					class="yr"
					class:on={selSpan[0] < year + 1 && selSpan[1] > year}
					use:reveal
					style="--d: {i * 40}ms"
				>
					{year}
				</div>
			{/each}
		</div>

		<div class="axis">
			{#each milestones as m, i (m.at)}
				<button type="button" class="ms" aria-label={m.label} style={`left: ${x(toYear(m.at))}%`}>
					<span class="pop-wrap" use:reveal={'pop'} style="--d: {700 + i * 120}ms">
						<span class="diamond" aria-hidden="true"></span>
					</span>
					<span class="tip">{m.label}</span>
				</button>
			{/each}
		</div>

		<div class="rows">
			{#each timeline as e, i (e.org + e.start)}
				{@const [start, end] = span(e)}
				{@const width = x(end) - x(start)}
				{@const outside = width < 12}
				<button
					type="button"
					class="row"
					class:sel={i === sel}
					bind:this={rows[i]}
					onclick={() => (sel = i)}
					{onkeydown}
					aria-pressed={i === sel}
					aria-label={`${e.title}, ${e.org}, ${dateRange(e)}`}
				>
					<img
						class="logo"
						src={e.logo}
						alt=""
						width="30"
						height="30"
						loading="lazy"
						use:reveal
						style={`left: calc(${x(start)}% - 38px); --d: ${i * 60}ms`}
					/>
					<div
						class="bar"
						class:work={e.kind === 'work'}
						class:edu={e.kind === 'edu'}
						class:now={e.end === null}
						class:outside
						use:reveal={'grow'}
						style={`left: ${x(start)}%; width: max(14px, ${width}%); --d: ${i * 60}ms;`}
					>
						<span class="label">{e.org}</span>
					</div>
					{#if i === sel}
						<span
							class="dash"
							aria-hidden="true"
							style={`left: calc(${x(start)}% + max(14px, ${width}%));`}
						></span>
					{/if}
				</button>
			{/each}
		</div>

		<p class="mono hint" use:reveal style="--d: 600ms">
			● Click a bar for details · ← → keys move between entries · ◆ Milestones on the year strip
		</p>
	</div>
</div>

<style>
	.chart {
		grid-column: 1 / 9;
		padding-left: 48px;
		min-width: 0;
	}
	.plot {
		position: relative;
	}
	.lines {
		position: absolute;
		inset: 0;
		pointer-events: none;
	}
	.vline {
		position: absolute;
		top: 0;
		bottom: 0;
		width: 1px;
		background: var(--soft);
	}

	/* ---- year strip ---- */
	.years {
		position: relative;
		display: grid;
		height: 60px;
	}
	.yr {
		font-size: 22px;
		font-weight: 700;
		letter-spacing: -0.04em;
		line-height: 1;
		padding: 18px 0 0 8px;
		color: var(--ink);
		transition:
			background-color 300ms,
			color 300ms;
	}
	.yr.on {
		background: var(--accent);
		color: var(--on-accent);
	}
	/* `use:reveal` owns the .yr transition, so keep the fill transition alongside it. */
	@media (prefers-reduced-motion: no-preference) {
		:global(html.js) .yr {
			transition:
				opacity 700ms var(--ease-out),
				transform 700ms var(--ease-out),
				background-color 300ms,
				color 300ms;
			transition-delay: var(--d, 0ms), var(--d, 0ms), 0ms, 0ms;
		}
	}

	/* ---- milestones ---- */
	.axis {
		position: relative;
		height: 2px;
		background: var(--ink);
	}
	.ms {
		padding: 0;
		border: 0;
		background: none;
		cursor: default;
		position: absolute;
		top: -6px;
		width: 14px;
		height: 14px;
		margin-left: -7px;
	}
	.diamond {
		display: block;
		width: 14px;
		height: 14px;
		background: var(--ink);
		transform: rotate(45deg);
	}
	/* pop reveal lives on the wrapper: the diamond's own transform is the rotation. */
	.pop-wrap {
		display: block;
		width: 14px;
		height: 14px;
	}
	.tip {
		position: absolute;
		bottom: calc(100% + 8px);
		left: 50%;
		transform: translateX(-50%);
		padding: 4px 6px;
		font-family: var(--font-mono);
		font-size: 10px;
		line-height: 1.2;
		letter-spacing: 0.06em;
		text-transform: uppercase;
		white-space: nowrap;
		color: var(--ink);
		background: var(--bg);
		border: 1px solid var(--soft);
		opacity: 0;
		pointer-events: none;
		transition: opacity 150ms;
	}
	.ms:hover .tip,
	.ms:focus-visible .tip {
		opacity: 1;
	}

	/* ---- bars ---- */
	.rows {
		position: relative;
		margin-top: 24px;
		display: flex;
		flex-direction: column;
		gap: 16px;
	}
	.row {
		position: relative;
		display: block;
		width: 100%;
		height: 42px;
		padding: 0;
		border: 0;
		background: transparent;
		color: inherit;
		text-align: left;
		cursor: pointer;
	}
	.logo {
		position: absolute;
		top: 6px; /* (row 42 - logo 30) / 2; no transform: use:reveal owns it */
		width: 30px;
		height: 30px;
		object-fit: contain;
		background: #fff;
		filter: grayscale(1);
	}
	.bar {
		position: absolute;
		top: 6px; /* (row 42 - bar 30) / 2; no transform: use:reveal 'grow' owns it */
		height: 30px;
		box-sizing: border-box;
		display: flex;
		align-items: center;
		padding: 0 12px;
		transition: opacity 150ms;
	}
	.bar.work {
		background: var(--ink);
	}
	.bar.edu {
		background: transparent;
		border: 1.5px solid var(--ink);
	}
	.bar.now {
		background: var(--accent);
		border-color: var(--accent);
	}
	.label {
		font-size: 14px;
		line-height: 1;
		white-space: nowrap;
		overflow: hidden;
		text-overflow: ellipsis;
	}
	.bar.work .label {
		color: var(--bg);
	}
	.bar.edu .label {
		color: var(--ink);
	}
	.bar.now .label {
		color: var(--on-accent);
	}
	/* Bars too short for their label put it to the right instead. */
	.bar.outside {
		padding: 0;
	}
	.bar.outside .label {
		position: absolute;
		left: calc(100% + 10px);
		color: var(--gray);
	}
	.row:hover .bar {
		opacity: 0.85;
	}
	.row.sel .bar {
		outline: 3px solid var(--accent);
		outline-offset: 4px;
	}
	.row.sel .label {
		font-weight: 700;
	}
	.row.sel .bar.outside .label {
		color: var(--ink);
	}
	.dash {
		position: absolute;
		top: 50%;
		right: 0;
		height: 0;
		border-top: 1px dashed var(--accent);
		pointer-events: none;
	}
	.hint {
		position: relative;
		margin: 26px 0 0;
	}
</style>
