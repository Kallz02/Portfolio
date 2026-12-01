<!--
	A labelled row in the Activity section: heavy rule, small label on the left, content on the right
	(content below the label on phones).
-->
<script lang="ts">
	import type { Snippet } from 'svelte';
	import { reveal } from '#lib/actions/reveal.ts';

	let { label, children }: { label: string; children: Snippet } = $props();
</script>

<div class="band">
	<hr class="rule heavy" use:reveal={'line'} />
	<div class="grid12 row">
		<p class="mono col-label">{label}</p>
		<div class="col-body">{@render children()}</div>
	</div>
</div>

<style>
	.band {
		margin-top: 60px;
	}
	.row {
		padding-top: 16px;
		align-items: start;
	}
	.col-label {
		grid-column: 1 / 3;
		margin: 0;
	}
	.col-body {
		grid-column: 3 / 13;
		min-width: 0;
	}

	@media (max-width: 639px) {
		.band {
			margin-top: 40px;
		}
		.col-label,
		.col-body {
			grid-column: 1 / -1;
		}
		.col-body {
			margin-top: 12px;
		}
	}
</style>
