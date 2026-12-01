<!--
	Theme switch: a half-filled square. Every instance shares `theme` (src/lib/state/theme.svelte.ts).
	Size it from the parent with the --size custom property (default 36 px).
-->
<script lang="ts">
	import { syncTheme, theme, toggleTheme } from '#lib/state/theme.svelte.ts';

	$effect(syncTheme);
</script>

<button
	type="button"
	class="icon-btn"
	aria-label={theme.light ? 'Switch to dark theme' : 'Switch to light theme'}
	onclick={toggleTheme}
>
	<span class="icon" aria-hidden="true"></span>
</button>

<style>
	.icon {
		position: relative;
		width: 20px;
		height: 20px;
		border: 1.5px solid currentColor;
	}

	.icon::before {
		content: '';
		position: absolute;
		inset: 0 auto 0 0;
		width: 50%;
		background: currentColor;
	}
</style>
