<!--
	Language mix as one bar of separate rounded parts, with a colour-keyed legend under it.
-->
<script lang="ts">
	import { reveal } from '#lib/actions/reveal.ts';
	import type { Activity } from '#lib/data/activity.ts';
	import { languageColour } from '#lib/data/brands.ts';

	let { languages }: { languages: Activity['languages'] } = $props();
</script>

<div class="segbar" use:reveal={'grow'}>
	{#each languages as lang (lang.name)}
		<div class="seg" style="flex: {lang.pct}; background: {languageColour(lang.name)}"></div>
	{/each}
</div>
<ul use:reveal style="--d: 500ms">
	{#each languages as lang (lang.name)}
		<li><i style="background: {languageColour(lang.name)}"></i>{lang.name} {lang.pct}%</li>
	{/each}
</ul>

<style>
	.segbar {
		display: flex;
		gap: 4px;
		height: 14px;
		width: 100%;
		margin-top: 4px;
		transform-origin: left;
	}
	.seg {
		min-width: 14px;
		border-radius: 7px;
	}
	ul {
		display: flex;
		flex-wrap: wrap;
		gap: 10px 40px;
		margin: 20px 0 0;
		padding: 0;
		list-style: none;
		font-size: 15px;
		font-weight: 500;
	}
	li {
		display: flex;
		align-items: center;
		gap: 9px;
		white-space: nowrap;
	}
	i {
		width: 9px;
		height: 9px;
		border-radius: 50%;
	}

	@media (max-width: 639px) {
		ul {
			gap: 10px 24px;
		}
	}
</style>
