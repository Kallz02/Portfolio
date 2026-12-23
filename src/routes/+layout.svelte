<script lang="ts">
	import '../app.css';
	import type { Snippet } from 'svelte';
	import Landscape from '#lib/components/layout/Landscape.svelte';

	let { children }: { children: Snippet } = $props();
</script>

<div class="page">
	<Landscape />
	{@render children()}
</div>

<style>
	.page {
		position: relative;
		isolation: isolate; /* keeps the landscape (z-index -1) above the page colour */
	}
</style>
