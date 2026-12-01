<!--
	Language mix as one stacked bar with a label under each segment.
	Below 1024 px the segments get too narrow, so the labels become a legend with colour keys.
-->
<script lang="ts">
	import { reveal } from '#lib/actions/reveal.ts';
	import type { Activity } from '#lib/data/activity.ts';

	let { languages }: { languages: Activity['languages'] } = $props();

	// Segment colours, by rank. "Other" gets an outline instead.
	const COLOURS = ['var(--accent)', 'var(--ink)', 'var(--gray)', 'var(--soft)'];
	const segStyle = (i: number, name: string) =>
		name === 'Other'
			? 'background: transparent; border: 1px solid var(--ink);'
			: `background: ${COLOURS[i] ?? 'var(--soft)'};`;
</script>

<div class="segbar" use:reveal={'grow'}>
	{#each languages as lang, i (lang.name)}
		<div class="seg" style="flex: {lang.pct}; {segStyle(i, lang.name)}"></div>
	{/each}
</div>
<div class="seglabels" use:reveal style="--d: 500ms">
	{#each languages as lang, i (lang.name)}
		<div class="seglabel" style="--pct: {lang.pct}">
			<i class="swatch" style={segStyle(i, lang.name)}></i>
			<span class="mono">{lang.name} {lang.pct}%</span>
		</div>
	{/each}
</div>

<style>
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

	@media (max-width: 1023px) {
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
	}
</style>
