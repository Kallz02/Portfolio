<!--
	03 — Timeline. Work and education as bars on a year axis, plus a detail card for the selection.
	Desktop (≥ 1024 px): chart on the left, sticky detail panel on the right.
	Tablet / mobile (< 1024 px): sideways-scrolling chart with the detail card below.
-->
<script lang="ts">
	import SectionHead from '#lib/components/SectionHead.svelte';
	import TimelineChart from '#lib/components/timeline/TimelineChart.svelte';
	import TimelineDetail from '#lib/components/timeline/TimelineDetail.svelte';
	import TimelineScroller from '#lib/components/timeline/TimelineScroller.svelte';
	import { timeline } from '#lib/data/timeline.ts';

	/** Index of the selected entry. Starts on the latest one. */
	let sel = $state(timeline.length - 1);

	const select = (i: number) => (sel = Math.min(timeline.length - 1, Math.max(0, i)));
</script>

{#snippet detail()}
	<TimelineDetail
		entry={timeline[sel]}
		index={sel}
		count={timeline.length}
		onprev={() => select(sel - 1)}
		onnext={() => select(sel + 1)}
	/>
{/snippet}

<section id="timeline">
	<div class="wrap">
		<SectionHead
			id="timeline"
			note="Click any bar — work or education — and its full details open on the right."
		/>

		<div class="desk grid12">
			<TimelineChart bind:sel />
			<div class="panelcol">{@render detail()}</div>
		</div>

		<div class="mob">
			<TimelineScroller bind:sel />
			<div class="mobdetail">{@render detail()}</div>
		</div>
	</div>
</section>

<style>
	section {
		padding-bottom: 110px;
	}
	.panelcol {
		grid-column: 9 / 13;
		align-self: start;
		position: sticky;
		top: 110px;
	}
	.mob {
		display: none;
	}
	.mobdetail {
		margin-top: 20px;
	}

	@media (max-width: 1023px) {
		.desk {
			display: none;
		}
		.mob {
			display: block;
		}
	}
</style>
