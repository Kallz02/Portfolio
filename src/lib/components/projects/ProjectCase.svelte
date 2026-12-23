<!--
	The open project (tab panel): case title, overview, what I did, links and stack on the left;
	the architecture diagram + client screenshots (or one large screenshot) on the right.
	Re-renders with an entrance each time the active project changes.
-->
<script lang="ts">
	import { fade, fly } from 'svelte/transition';
	import ProjectArch from '#lib/components/projects/ProjectArch.svelte';
	import { projects } from '#lib/data/projects.ts';
	import { ms } from '#lib/motion.ts';
	import { projectView } from '#lib/state/projects.svelte.ts';

	const project = $derived(projects[projectView.active]);
</script>

<!-- Nested transitions are `|global` so they also play when the {#key} block re-creates them. -->
{#key projectView.active}
	<div
		id="project-panel"
		class="panel grid12"
		role="tabpanel"
		aria-labelledby="project-tab-{projectView.active}"
		tabindex="0"
		in:fly={{ y: 16, duration: ms(400) }}
	>
		<div class="left">
			<p class="mono case">Case 0{projectView.active + 1} — {project.sector}</p>
			<h3 class="title">
				<span class="mask">
					<span in:fly={{ y: ms(40), duration: ms(600), delay: ms(60) }}>{project.name}</span>
				</span>
			</h3>
			<p class="overview">{project.overview}</p>

			<ul class="did">
				{#each project.did as step, i (step)}
					<li in:fly|global={{ y: ms(12), duration: ms(400), delay: ms(120 + i * 60) }}>
						<span class="did-num">0{i + 1}</span>
						<span>{step}</span>
					</li>
				{/each}
			</ul>

			<div class="links">
				{#each project.links as link (link.href)}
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

			<div class="stack" role="group" aria-label="Stack">
				{#each project.tools as tool, i (tool)}
					<span
						class="chip"
						class:on={tool === projectView.filter}
						in:fade|global={{ duration: ms(300), delay: ms(300 + i * 30) }}
					>
						{tool}
					</span>
				{/each}
			</div>
		</div>

		<div class="right">
			{#if project.arch}
				<ProjectArch arch={project.arch} />
				<div class="clients">
					{#each project.arch.clients as client, i (client.name)}
						<a class="client" href={client.href} target="_blank" rel="noreferrer">
							<img
								class="client-img"
								src={client.img}
								alt=""
								loading="lazy"
								in:fly|global={{ y: ms(24), duration: ms(600), delay: ms(150 + i * 80) }}
							/>
							<p class="client-name">{client.name}</p>
							<p class="mono client-note">{client.note}</p>
						</a>
					{/each}
				</div>
			{:else}
				<figure class="shot">
					<img
						class="shot-img"
						src={project.thumb}
						alt=""
						loading="lazy"
						in:fly|global={{ y: ms(24), duration: ms(600), delay: ms(150) }}
					/>
					<figcaption class="mono">{project.when} · {project.role}</figcaption>
				</figure>
			{/if}
		</div>
	</div>
{/key}

<style>
	.panel {
		align-items: start;
	}
	.left {
		grid-column: 1 / 7;
	}
	.right {
		grid-column: 7 / 13;
	}
	.case {
		margin: 0;
	}
	.title {
		font-size: clamp(48px, 6.1vw, 88px);
		font-weight: 700;
		letter-spacing: -0.05em;
		line-height: 0.95;
		margin: 14px 0 20px;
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
		border-top: 1px solid var(--soft);
	}
	.did li {
		display: flex;
		align-items: center;
		gap: 14px;
		min-height: 44px;
		padding: 8px 0;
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
		color: var(--gray);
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
		border: 1px solid var(--soft);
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
	.shot {
		margin: 0;
	}
	.shot-img {
		display: block;
		width: 100%;
		aspect-ratio: 16 / 10;
		object-fit: cover;
		object-position: top;
		border: 1px solid var(--soft);
	}
	.shot figcaption {
		margin-top: 10px;
		text-transform: none;
	}

	@media (max-width: 1023px) {
		.left,
		.right {
			grid-column: 1 / -1;
		}
		.right {
			margin-top: 40px;
		}
	}

	@media (max-width: 639px) {
		.clients {
			gap: 12px;
		}
		.client-name {
			font-size: 13px;
		}
		/* "This portfolio" must fit a 320 px phone */
		.title {
			font-size: min(48px, 14vw);
		}
	}
</style>
