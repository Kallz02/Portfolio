<script lang="ts">
	import '../app.css';
	import type { Snippet } from 'svelte';

	let { children }: { children: Snippet } = $props();
</script>

<div class="columns-bg" aria-hidden="true">
	{#each { length: 12 }, i (i)}<span></span>{/each}
</div>

{@render children()}
