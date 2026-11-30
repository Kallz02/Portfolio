<!--
	Projects — six case tabs (thumbnail row) and the selected case panel.
	Filter state is shared with Capabilities via `projectView` (src/lib/state/projects.svelte.ts).
-->
<script lang="ts">
	import { fade, fly } from 'svelte/transition';
	import SectionHead from '#lib/components/SectionHead.svelte';
	import ProjectArch from '#lib/components/ProjectArch.svelte';
	import { projects } from '#lib/data/site.ts';
	import { prefersReducedMotion, reveal } from '#lib/actions/reveal.ts';
	import { projectView, matches, stepMatch, clearFilter } from '#lib/state/projects.svelte.ts';

	// Panel transitions: no motion at all when the visitor asked for reduced motion.
	const rm = prefersReducedMotion();
	const d = (ms: number) => (rm ? 0 : ms);

	const list = $derived(matches());
	const current = $derived(projects[projectView.active]);

	let tablist: HTMLElement | undefined = $state();

	// Keep the active tab visible in the mobile scroll strip. Scrolls the strip only, never the page.
	$effect(() => {
		const tab = tablist?.querySelectorAll<HTMLElement>('[role="tab"]')[projectView.active];
		if (!tablist || !tab || tablist.scrollWidth <= tablist.clientWidth) return;
		tablist.scrollTo({
			left: tab.offsetLeft,
			behavior: prefersReducedMotion() ? 'auto' : 'smooth'
		});
	});

	function onKey(event: KeyboardEvent, index: number) {
		const last = projects.length - 1;
		let next = -1;
		if (event.key === 'ArrowRight') next = index === last ? 0 : index + 1;
		else if (event.key === 'ArrowLeft') next = index === 0 ? last : index - 1;
		else if (event.key === 'Home') next = 0;
		else if (event.key === 'End') next = last;
		if (next < 0) return;
		event.preventDefault();
		projectView.active = next;
		tablist?.querySelectorAll<HTMLButtonElement>('[role="tab"]')[next]?.focus();
	}
</script>

<section id="projects">
	<div class="wrap">
		<SectionHead
			num="02"
			title="Projects"
			note="Pick a case — or click a tool in Capabilities to filter this list."
		/>

		{#if projectView.filter}
			<div class="bar" transition:fly={{ y: -8, duration: 250 }}>
				<span class="mono">Built with</span>
				<button
					type="button"
					class="chip on"
					onclick={clearFilter}
					aria-label="Clear filter {projectView.filter}"
				>
					{projectView.filter}&nbsp;&nbsp;×
				</button>
				<span class="mono">{list.length} of {projects.length} projects</span>
				<button
					type="button"
					class="step"
					onclick={() => stepMatch(-1)}
					aria-label="Previous match"
				>
					←
				</button>
				<button type="button" class="step" onclick={() => stepMatch(1)} aria-label="Next match">
					→
				</button>
				<button type="button" class="mono clear" onclick={clearFilter}>Clear filter ×</button>
			</div>
		{/if}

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
					onkeydown={(e) => onKey(e, i)}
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

		<hr class="rule heavy tabs-rule" />

		{#key projectView.active}
			<div
				id="project-panel"
				class="panel grid12"
				role="tabpanel"
				aria-labelledby="project-tab-{projectView.active}"
				tabindex="0"
				in:fly={{ y: 16, duration: 400 }}
			>
				<div class="left">
					<p class="mono accent">Case 0{projectView.active + 1} — {current.sector}</p>
					<h3 class="title">
						<span class="mask">
							<span in:fly={{ y: d(40), duration: d(600), delay: d(60) }}>{current.name}</span>
						</span>
					</h3>
					<p class="overview">{current.overview}</p>

					<ul class="did">
						{#each current.did as step, i (step)}
							<li in:fly|global={{ y: d(12), duration: d(400), delay: d(120 + i * 60) }}>
								<span class="did-num">0{i + 1}</span>
								<span>{step}</span>
							</li>
						{/each}
					</ul>

					<div class="links">
						{#each current.links as link (link.href)}
							<a
								class="btn {link.primary ? 'primary' : 'secondary'}"
								href={link.href}
								target="_blank"
								rel="noreferrer"
							>
								{link.label}&nbsp;&nbsp;↗
							</a>
						{/each}
					</div>

					<div class="stack">
						<span class="mono">Stack</span>
						{#each current.tools as tool, i (tool)}
							<span
								class="chip"
								class:on={tool === projectView.filter}
								in:fade|global={{ duration: d(300), delay: d(300 + i * 30) }}
							>
								{tool}
							</span>
						{/each}
					</div>
				</div>

				<div class="right">
					{#if current.arch}
						<ProjectArch arch={current.arch} />
						<div class="clients">
							{#each current.arch.clients as client, i (client.name)}
								{#if client.href}
									<a class="client" href={client.href} target="_blank" rel="noreferrer">
										<img
											class="client-img"
											src={client.img}
											alt=""
											loading="lazy"
											in:fly|global={{ y: d(24), duration: d(600), delay: d(150 + i * 80) }}
										/>
										<p class="client-name">{client.name}</p>
										<p class="mono client-note">{client.note}</p>
									</a>
								{:else}
									<div class="client">
										<img
											class="client-img"
											src={client.img}
											alt=""
											loading="lazy"
											in:fly|global={{ y: d(24), duration: d(600), delay: d(150 + i * 80) }}
										/>
										<p class="client-name">{client.name}</p>
										<p class="mono client-note">{client.note}</p>
									</div>
								{/if}
							{/each}
						</div>
					{:else}
						<figure class="shot">
							<img
								class="shot-img"
								src={current.thumb}
								alt=""
								loading="lazy"
								in:fly|global={{ y: d(24), duration: d(600), delay: d(150) }}
							/>
							<figcaption class="mono">{current.when} · {current.role}</figcaption>
						</figure>
					{/if}
				</div>
			</div>
		{/key}
	</div>
</section>

<style>
	section {
		padding-bottom: 110px;
	}

	/* ---- filter bar ---- */
	.bar {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 14px;
		margin-bottom: 24px;
	}
	.step {
		width: 36px;
		height: 36px;
		display: grid;
		place-items: center;
		background: transparent;
		border: 1.5px solid var(--ink);
		color: var(--ink);
		font: inherit;
		font-size: 15px;
		cursor: pointer;
		transition:
			background-color 150ms,
			color 150ms;
	}
	.step:hover {
		background: var(--ink);
		color: var(--bg);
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

	/* ---- tabs ---- */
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
	.tabs-rule {
		margin-top: 30px;
		margin-bottom: 40px;
	}

	/* ---- case panel ---- */
	.panel {
		align-items: start;
	}
	.left {
		grid-column: 1 / 7;
	}
	.right {
		grid-column: 7 / 13;
	}
	.title {
		font-size: clamp(48px, 7.2vw, 104px);
		font-weight: 700;
		letter-spacing: -0.06em;
		line-height: 0.88;
		margin: 24px 0;
	}
	.overview {
		margin: 0;
		font-size: 19px;
		line-height: 1.45;
		color: var(--ink);
	}
	.did {
		list-style: none;
		margin: 24px 0 0;
		padding: 0;
		border-top: 1px solid var(--ink);
	}
	.did li {
		display: flex;
		align-items: center;
		gap: 14px;
		min-height: 44px;
		font-size: 17px;
		font-weight: 500;
		line-height: 1.3;
	}
	.did li + li {
		border-top: 1px solid var(--soft);
	}
	.did-num {
		font-family: var(--font-mono);
		font-size: 17px;
		color: var(--accent-text);
	}
	.links {
		display: flex;
		flex-wrap: wrap;
		gap: 12px;
		margin-top: 28px;
	}
	.stack {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 8px;
		margin-top: 28px;
	}

	/* ---- right column ---- */
	.clients {
		display: grid;
		grid-template-columns: repeat(3, minmax(0, 1fr));
		gap: 20px;
		margin-top: 20px;
	}
	.client {
		display: block;
		min-width: 0;
	}
	.client-img {
		display: block;
		width: 100%;
		aspect-ratio: 16 / 9;
		object-fit: cover;
		object-position: top;
		border: 1px solid var(--ink);
	}
	.client-name {
		margin: 10px 0 0;
		font-size: 15px;
		font-weight: 500;
	}
	.client-note {
		margin: 2px 0 0;
		text-transform: none;
		overflow-wrap: anywhere; /* long hostnames wrap inside their column */
	}
	@media (max-width: 639px) {
		.clients {
			gap: 12px;
		}
		.client-name {
			font-size: 13px;
		}
		/* "InstafakeDetect" must fit a 320 px phone */
		.title {
			font-size: min(48px, 14vw);
		}
	}
	.shot {
		margin: 0;
	}
	.shot-img {
		display: block;
		width: 100%;
		aspect-ratio: 16 / 10;
		object-fit: cover;
		object-position: top;
		border: 1px solid var(--ink);
	}
	.shot figcaption {
		margin-top: 10px;
		text-transform: none;
	}

	@media (max-width: 1023px) {
		.tabs {
			display: flex;
			column-gap: 12px;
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
		.left,
		.right {
			grid-column: 1 / -1;
		}
		.right {
			margin-top: 40px;
		}
	}
</style>
