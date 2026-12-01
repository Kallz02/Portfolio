<!--
	Tablet / mobile timeline (< 1024 px): a chart wider than the screen in a sideways scroller,
	with a custom scroll indicator. Tapping a bar changes `sel`; the scroller follows the selection.
-->
<script lang="ts">
	import { axis, timeline } from '#lib/data/timeline.ts';
	import { prefersReducedMotion } from '#lib/motion.ts';
	import { axisLines, axisPercent, axisYears, dateRange, span } from '#lib/utils/timeline.ts';

	let { sel = $bindable() }: { sel: number } = $props();

	const YEAR_W = 84;
	const chartWidth = (axis.end - axis.start) * YEAR_W;
	const nowYear = new Date().getFullYear();

	/** Pixels from the chart's left edge for a decimal year. */
	const px = (year: number) => axisPercent(year) * 0.01 * chartWidth;

	const firstWord = (org: string) => org.split(' ')[0];

	let box = $state<HTMLDivElement>();
	/** Scroll position (0–1) and visible fraction (0–1) of the chart, for the indicator. */
	let progress = $state(0);
	let visible = $state(1);

	/** Bring the selected bar's start into view. */
	function scrollToSelected(behavior: ScrollBehavior = prefersReducedMotion() ? 'auto' : 'smooth') {
		if (!box || box.clientWidth === 0) return; // hidden on desktop
		const left = px(span(timeline[sel])[0]) - 16;
		box.scrollTo({ left: Math.max(0, left), behavior });
	}

	function onscroll() {
		if (!box) return;
		const max = box.scrollWidth - box.clientWidth;
		progress = max > 0 ? box.scrollLeft / max : 0;
		visible = box.scrollWidth > 0 ? box.clientWidth / box.scrollWidth : 1;
	}

	$effect(() => {
		scrollToSelected();
		onscroll();
	});

	$effect(() => {
		const onresize = () => {
			scrollToSelected('auto');
			onscroll();
		};
		window.addEventListener('resize', onresize);
		return () => window.removeEventListener('resize', onresize);
	});
</script>

<p class="mono hint">Swipe the chart sideways · tap a bar</p>
<div class="box" bind:this={box} {onscroll}>
	<div class="chart" style={`width: ${chartWidth}px`}>
		<div class="years" aria-hidden="true">
			{#each axisYears as year (year)}
				<span class="year" class:now={year === nowYear} style={`left: ${px(year)}px`}>
					{year}
				</span>
			{/each}
		</div>

		<div class="lines" aria-hidden="true">
			{#each axisLines as year (year)}
				<span class="vline" style={`left: ${px(year)}px`}></span>
			{/each}
		</div>

		<div class="rows">
			{#each timeline as e, i (e.org + e.start)}
				{@const [start, end] = span(e)}
				<button
					type="button"
					class="row"
					onclick={() => (sel = i)}
					aria-pressed={i === sel}
					aria-label={`${e.title}, ${e.org}, ${dateRange(e)}`}
				>
					<span
						class="bar"
						class:work={e.kind === 'work'}
						class:edu={e.kind === 'edu'}
						class:now={e.end === null}
						class:sel={i === sel}
						style={`left: ${px(start)}px; width: ${Math.max(14, px(end) - px(start))}px;`}
					>
						{#if e.end === null}
							<span class="label inside">{firstWord(e.org)}</span>
						{/if}
					</span>
					{#if e.end !== null}
						<span class="label" style={`left: ${px(end) + 8}px`}>{firstWord(e.org)}</span>
					{/if}
				</button>
			{/each}
		</div>
	</div>
</div>

<div class="track" aria-hidden="true">
	<div
		class="thumb"
		style={`width: calc(${visible} * 100%); left: calc(${progress} * (100% - ${visible} * 100%));`}
	></div>
</div>

<style>
	.hint {
		margin: 0 0 12px;
	}
	.box {
		overflow-x: auto;
		overflow-y: hidden;
		scroll-snap-type: x proximity;
		scrollbar-width: none; /* the custom indicator below replaces it */
		height: 380px;
		border: 1px solid var(--ink);
		background: var(--paper);
	}
	.chart {
		position: relative;
		height: 100%;
	}
	.years {
		position: relative;
		height: 44px;
	}
	.year {
		position: absolute;
		top: 14px;
		padding-left: 8px;
		font-size: 12px;
		font-weight: 700;
		line-height: 1;
		color: var(--ink);
	}
	.year.now {
		color: var(--accent-text);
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
	.rows {
		position: absolute;
		top: 44px;
		left: 0;
		right: 0;
	}
	.row {
		position: relative;
		display: block;
		width: 100%;
		height: 46px;
		padding: 0;
		border: 0;
		background: transparent;
		color: inherit;
		text-align: left;
		cursor: pointer;
	}
	.bar {
		position: absolute;
		top: 10px;
		height: 26px;
		box-sizing: border-box;
		display: flex;
		align-items: center;
		padding: 0 8px;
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
	.bar.sel {
		outline: 2px solid var(--accent);
		outline-offset: 3px;
	}
	.label {
		position: absolute;
		top: 50%;
		transform: translateY(-50%);
		font-size: 11px;
		font-weight: 700;
		line-height: 1;
		white-space: nowrap;
		color: var(--gray);
	}
	.label.inside {
		position: static;
		transform: none;
		color: var(--on-accent);
	}
	.track {
		position: relative;
		height: 3px;
		margin-top: 12px;
		background: var(--soft);
	}
	.thumb {
		position: absolute;
		top: -1px;
		height: 5px;
		min-width: 24px;
		background: var(--accent);
	}
</style>
