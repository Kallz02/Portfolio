<!--
	Project tabs: one thumbnail per project in a row (a scroll strip below 1024 px).
	Arrow keys, Home and End move between tabs. Projects outside the active filter are dimmed.
-->
<script lang="ts">
	import { reveal } from '#lib/actions/reveal.ts';
	import { projects } from '#lib/data/projects.ts';
	import { prefersReducedMotion } from '#lib/motion.ts';
	import { matches, projectView } from '#lib/state/projects.svelte.ts';

	const list = $derived(matches());

	let tablist = $state<HTMLElement>();
	const tabs = () => tablist?.querySelectorAll<HTMLButtonElement>('[role="tab"]') ?? [];

	// Keep the active tab visible in the mobile scroll strip. Scrolls the strip only, never the page.
	$effect(() => {
		const tab = tabs()[projectView.active];
		if (!tablist || !tab || tablist.scrollWidth <= tablist.clientWidth) return;
		tablist.scrollTo({
			left: tab.offsetLeft,
			behavior: prefersReducedMotion() ? 'auto' : 'smooth'
		});
	});

	function onTabKey(event: KeyboardEvent, index: number) {
		const last = projects.length - 1;
		let next = -1;
		if (event.key === 'ArrowRight') next = index === last ? 0 : index + 1;
		else if (event.key === 'ArrowLeft') next = index === 0 ? last : index - 1;
		else if (event.key === 'Home') next = 0;
		else if (event.key === 'End') next = last;
		if (next < 0) return;
		event.preventDefault();
		projectView.active = next;
		tabs()[next]?.focus();
	}
</script>

<div
	class="tabs"
	role="tablist"
	aria-label="Projects"
	style="--n: {projects.length}"
	bind:this={tablist}
>
	{#each projects as p, i (p.id)}
		<button
			type="button"
			role="tab"
			id="project-tab-{i}"
			class="tab"
			class:active={i === projectView.active}
			class:dim={projectView.filter !== null && !list.includes(i)}
			aria-selected={i === projectView.active}
			aria-controls="project-panel"
			tabindex={i === projectView.active ? 0 : -1}
			onclick={() => (projectView.active = i)}
			onkeydown={(e) => onTabKey(e, i)}
		>
			<span class="thumb-wrap" use:reveal={'wipe'} style="--d: {i * 90}ms">
				<img class="thumb" src={p.thumb} alt="" loading="lazy" />
			</span>
			<span class="meta">
				<span class="num mono" class:on={i === projectView.active || list.includes(i)}>
					0{i + 1}
				</span>
				<span class="tab-name">{p.name}</span>
			</span>
		</button>
	{/each}
</div>

<style>
	.tabs {
		position: relative; /* tab.offsetLeft is measured from here */
		margin: 0;
		display: grid;
		grid-template-columns: repeat(var(--n), minmax(0, 1fr)); /* one row, however many projects */
		column-gap: var(--gutter);
	}
	.tab {
		display: block;
		background: none;
		border: 0;
		padding: 0;
		margin: 0;
		text-align: left;
		font: inherit;
		color: inherit;
		cursor: pointer;
		transition: opacity 250ms;
	}
	.tab.dim {
		opacity: 0.28;
	}
	.thumb-wrap {
		display: block;
	}
	.thumb {
		display: block;
		width: 100%;
		aspect-ratio: 21 / 11;
		object-fit: cover;
		object-position: top;
		border: 1px solid var(--soft);
		filter: grayscale(1);
		transition: filter 300ms;
	}
	.tab:hover .thumb,
	.tab:focus-visible .thumb {
		filter: grayscale(0);
	}
	.tab.active .thumb {
		filter: none;
		outline: 4px solid var(--accent);
		outline-offset: -4px;
	}
	.meta {
		display: flex;
		align-items: baseline;
		gap: 10px;
		margin-top: 10px;
	}
	.num {
		font-size: 11px;
	}
	.num.on {
		color: var(--accent-text);
	}
	.tab-name {
		font-size: 15px;
		font-weight: 500;
		color: var(--gray);
		line-height: 1.3;
	}
	.tab.active .tab-name {
		font-weight: 700;
		color: var(--ink);
	}

	@media (max-width: 1023px) {
		.tabs {
			display: flex;
			gap: 12px;
			overflow-x: auto;
			scroll-snap-type: x mandatory;
			padding-bottom: 4px;
		}
		.tab {
			flex: 0 0 180px;
			width: 180px;
			scroll-snap-align: start;
		}
	}
</style>
