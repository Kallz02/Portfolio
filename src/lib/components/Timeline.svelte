<!--
	Timeline — horizontal work/education bars on a year axis.
	Desktop (>= 1024 px): chart on the left, sticky detail panel on the right.
	Tablet/mobile (< 1024 px): scrollable chart + detail card.
-->
<script lang="ts">
	import { tick } from 'svelte';
	import { axis, dateRange, milestones, span, timeline, toYear } from '#lib/data/site.ts';
	import { prefersReducedMotion, reveal } from '#lib/actions/reveal.ts';
	import SectionHead from '#lib/components/SectionHead.svelte';
	import TimelineDetail from '#lib/components/TimelineDetail.svelte';

	let sel = $state(timeline.length - 1);

	let rows = $state<HTMLButtonElement[]>([]);
	let mobileBox = $state<HTMLDivElement | null>(null);
	let progress = $state(0);
	let visible = $state(1);

	const years = Array.from({ length: axis.end - axis.start }, (_, i) => axis.start + i);
	const boundaries = [...years, axis.end];
	const nowYear = new Date().getFullYear();

	const YEAR_W = 84;
	const mobileWidth = (axis.end - axis.start) * YEAR_W;

	/** Percent across the chart. */
	const x = (year: number) => ((year - axis.start) / (axis.end - axis.start)) * 100;

	const selSpan = $derived(span(timeline[sel]));

	const firstWord = (org: string) => org.split(' ')[0];

	function select(next: number) {
		sel = Math.min(timeline.length - 1, Math.max(0, next));
	}

	async function onkeydown(event: KeyboardEvent) {
		if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
		event.preventDefault();
		const next = Math.min(
			timeline.length - 1,
			Math.max(0, sel + (event.key === 'ArrowRight' ? 1 : -1))
		);
		if (next === sel) return;
		sel = next;
		await tick();
		rows[next]?.focus();
	}

	function scrollMobile(behavior?: ScrollBehavior) {
		const entry = timeline[sel];
		const box = mobileBox;
		if (!box || box.clientWidth === 0) return;
		const start = span(entry)[0];
		const left = x(start) * 0.01 * mobileWidth - 16;
		box.scrollTo({
			left: Math.max(0, left),
			behavior: behavior ?? (prefersReducedMotion() ? 'auto' : 'smooth')
		});
	}

	function onscroll() {
		const box = mobileBox;
		if (!box) return;
		const max = box.scrollWidth - box.clientWidth;
		progress = max > 0 ? box.scrollLeft / max : 0;
		visible = box.scrollWidth > 0 ? box.clientWidth / box.scrollWidth : 1;
	}

	$effect(() => {
		scrollMobile();
		onscroll();
	});

	$effect(() => {
		const onresize = () => {
			scrollMobile('auto');
			onscroll();
		};
		window.addEventListener('resize', onresize);
		return () => window.removeEventListener('resize', onresize);
	});
</script>

<section id="timeline">
	<div class="wrap">
		<SectionHead
			num="03"
			title="Timeline"
			note="Click any bar — work or education — and its full details open on the right."
		/>

		<!-- Desktop chart + panel -->
		<div class="desk grid12">
			<div class="chart">
				<div class="plot">
					<div class="lines" aria-hidden="true">
						{#each boundaries as year (year)}
							<span class="vline" style={`left: ${x(year)}%`}></span>
						{/each}
					</div>

					<div class="years" style={`grid-template-columns: repeat(${years.length}, 1fr)`}>
						{#each years as year, i (year)}
							<div
								class="yr yr-cell"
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
							<button
								type="button"
								class="ms"
								aria-label={m.label}
								style={`left: ${x(toYear(m.at))}%`}
							>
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
						● Click a bar for details · ← → keys move between entries · ◆ Milestones on the year
						strip
					</p>
				</div>
			</div>

			<div class="panelcol">
				<TimelineDetail
					entry={timeline[sel]}
					index={sel}
					count={timeline.length}
					onprev={() => select(sel - 1)}
					onnext={() => select(sel + 1)}
				/>
			</div>
		</div>

		<!-- Tablet / mobile chart + card -->
		<div class="mob">
			<p class="mono mobhint">Swipe the chart sideways · tap a bar</p>
			<div class="mobbox" bind:this={mobileBox} {onscroll}>
				<div class="mobchart" style={`width: ${mobileWidth}px`}>
					<div class="mobyears" aria-hidden="true">
						{#each years as year (year)}
							<span
								class="mobyear"
								class:now={year === nowYear}
								style={`left: ${((year - axis.start) / (axis.end - axis.start)) * mobileWidth}px`}
							>
								{year}
							</span>
						{/each}
					</div>

					<div class="moblines" aria-hidden="true">
						{#each boundaries as year (year)}
							<span
								class="vline"
								style={`left: ${((year - axis.start) / (axis.end - axis.start)) * mobileWidth}px`}
							></span>
						{/each}
					</div>

					<div class="mobrows">
						{#each timeline as e, i (e.org + e.start)}
							{@const [start, end] = span(e)}
							<button
								type="button"
								class="mobrow"
								onclick={() => (sel = i)}
								aria-pressed={i === sel}
								aria-label={`${e.title}, ${e.org}, ${dateRange(e)}`}
							>
								<span
									class="mobbar"
									class:work={e.kind === 'work'}
									class:edu={e.kind === 'edu'}
									class:now={e.end === null}
									class:sel={i === sel}
									style={`left: ${x(start) * 0.01 * mobileWidth}px; width: ${Math.max(14, (x(end) - x(start)) * 0.01 * mobileWidth)}px;`}
								>
									{#if e.end === null}
										<span class="moblabel inside">{firstWord(e.org)}</span>
									{/if}
								</span>
								{#if e.end !== null}
									<span class="moblabel" style={`left: ${x(end) * 0.01 * mobileWidth + 8}px`}>
										{firstWord(e.org)}
									</span>
								{/if}
							</button>
						{/each}
					</div>
				</div>
			</div>

			<div class="mobtrack" aria-hidden="true">
				<div
					class="mobthumb"
					style={`--p: ${progress}; --v: ${visible}; width: calc(var(--v) * 100%); left: calc(var(--p) * (100% - var(--v) * 100%));`}
				></div>
			</div>

			<div class="mobdetail">
				<TimelineDetail
					entry={timeline[sel]}
					index={sel}
					count={timeline.length}
					onprev={() => select(sel - 1)}
					onnext={() => select(sel + 1)}
				/>
			</div>
		</div>
	</div>
</section>

<style>
	section {
		padding-bottom: 110px;
	}

	/* ---------- Desktop ---------- */
	.chart {
		grid-column: 1 / 9;
		padding-left: 48px;
		min-width: 0;
	}
	.panelcol {
		grid-column: 9 / 13;
		align-self: start;
		position: sticky;
		top: 110px;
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
		.yr.yr-cell {
			transition:
				opacity 700ms var(--ease-out),
				transform 700ms var(--ease-out),
				background-color 300ms,
				color 300ms;
			transition-delay: var(--d, 0ms), var(--d, 0ms), 0ms, 0ms;
		}
	}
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
	.mob {
		display: none;
	}

	/* ---------- Tablet / mobile ---------- */
	@media (max-width: 1023px) {
		.desk {
			display: none;
		}
		.mob {
			display: block;
		}
		.mobhint {
			margin: 0 0 12px;
		}
		.mobbox {
			overflow-x: auto;
			overflow-y: hidden;
			scroll-snap-type: x proximity;
			scrollbar-width: none; /* the custom indicator below replaces it */
			height: 380px;
			border: 1px solid var(--ink);
			background: var(--paper);
		}
		.mobchart {
			position: relative;
			height: 100%;
		}
		.mobyears {
			position: relative;
			height: 44px;
		}
		.mobyear {
			position: absolute;
			top: 14px;
			padding-left: 8px;
			font-size: 12px;
			font-weight: 700;
			line-height: 1;
			color: var(--ink);
		}
		.mobyear.now {
			color: var(--accent-text);
		}
		.moblines {
			position: absolute;
			top: 0;
			bottom: 0;
			left: 0;
			right: 0;
			pointer-events: none;
		}
		.mobrows {
			position: absolute;
			top: 44px;
			left: 0;
			right: 0;
		}
		.mobrow {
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
		.mobbar {
			position: absolute;
			top: 10px;
			height: 26px;
			box-sizing: border-box;
			display: flex;
			align-items: center;
			padding: 0 8px;
		}
		.mobbar.work {
			background: var(--ink);
		}
		.mobbar.edu {
			background: transparent;
			border: 1.5px solid var(--ink);
		}
		.mobbar.now {
			background: var(--accent);
			border-color: var(--accent);
		}
		.mobbar.sel {
			outline: 2px solid var(--accent);
			outline-offset: 3px;
		}
		.moblabel {
			position: absolute;
			top: 50%;
			transform: translateY(-50%);
			font-size: 11px;
			font-weight: 700;
			line-height: 1;
			white-space: nowrap;
			color: var(--gray);
		}
		.moblabel.inside {
			position: static;
			transform: none;
			color: var(--on-accent);
		}
		.mobtrack {
			position: relative;
			height: 3px;
			margin-top: 12px;
			background: var(--soft);
		}
		.mobthumb {
			position: absolute;
			top: -1px;
			height: 5px;
			min-width: 24px;
			background: var(--accent);
		}
		.mobdetail {
			margin-top: 20px;
		}
	}
</style>
