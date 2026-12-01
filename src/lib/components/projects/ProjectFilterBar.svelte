<!--
	"Built with <tool>" bar above the project tabs, shown while a Capabilities filter is on:
	the active filter, how many projects match, step through the matches, clear.
-->
<script lang="ts">
	import { fly } from 'svelte/transition';
	import { projects } from '#lib/data/projects.ts';
	import { ms } from '#lib/motion.ts';
	import { clearFilter, matches, projectView, stepMatch } from '#lib/state/projects.svelte.ts';
</script>

{#if projectView.filter}
	<div class="bar" transition:fly={{ y: -8, duration: ms(250) }}>
		<span class="mono">Built with</span>
		<button
			type="button"
			class="chip on"
			onclick={clearFilter}
			aria-label="Clear filter {projectView.filter}"
		>
			{projectView.filter}&nbsp;&nbsp;×
		</button>
		<span class="mono">{matches().length} of {projects.length} projects</span>
		<button
			type="button"
			class="icon-btn"
			onclick={() => stepMatch(-1)}
			aria-label="Previous match"
		>
			←
		</button>
		<button type="button" class="icon-btn" onclick={() => stepMatch(1)} aria-label="Next match">
			→
		</button>
		<button type="button" class="mono clear" onclick={clearFilter}>Clear filter ×</button>
	</div>
{/if}

<style>
	.bar {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 14px;
		margin-bottom: 24px;
	}
	.clear {
		margin-left: auto;
		background: none;
		border: 0;
		padding: 0;
		cursor: pointer;
	}
	.clear:hover {
		color: var(--accent-text);
	}
</style>
