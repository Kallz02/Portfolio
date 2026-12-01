<!--
	Architecture diagram for projects that have `arch` (InstafakeDetect):
	three clients → one API → one model. Pure CSS connectors, no SVG.
-->
<script lang="ts">
	import { reveal } from '#lib/actions/reveal.ts';
	import type { Project } from '#lib/data/projects.ts';

	let { arch }: { arch: NonNullable<Project['arch']> } = $props();
</script>

<div class="arch">
	<p class="mono accent">Architecture</p>

	<div class="clients" use:reveal>
		{#each arch.clients as client (client.name)}
			<div class="client">
				<p class="name">{client.name}</p>
				<p class="mono note">{client.note}</p>
			</div>
		{/each}
	</div>

	<div class="connector" aria-hidden="true">
		<span class="tick"></span>
		<span class="tick"></span>
		<span class="tick"></span>
		<span class="arrow">↓</span>
	</div>

	<div class="api" use:reveal style="--d: 120ms">
		<p class="name">{arch.api.name}</p>
		<p class="mono note">{arch.api.note}</p>
	</div>

	<p class="down" aria-hidden="true">↓</p>

	<div class="model" use:reveal style="--d: 240ms">
		<p class="name">{arch.model.name}</p>
		<p class="mono note">{arch.model.note}</p>
	</div>
</div>

<style>
	.arch {
		--g: 20px; /* gap between client boxes; the connector uses it too */
		background: var(--paper);
		border: 1px solid var(--ink);
		padding: 20px 24px 28px;
	}
	.name {
		margin: 0;
		font-size: 15px;
		font-weight: 500;
		line-height: 1.3;
	}
	.note {
		margin: 2px 0 0;
		text-transform: none;
		overflow-wrap: anywhere; /* long hostnames wrap inside their box */
	}

	/* ---- three clients ---- */
	.clients {
		display: grid;
		grid-template-columns: repeat(3, minmax(0, 1fr));
		gap: var(--g);
		margin-top: 16px;
	}
	.client {
		border: 1px solid var(--ink);
		padding: 14px;
		min-width: 0;
	}

	/* ---- connectors ---- */
	.connector {
		position: relative;
		display: grid;
		grid-template-columns: repeat(3, minmax(0, 1fr));
		gap: var(--g);
		height: 70px;
	}
	.tick {
		position: relative;
		display: block;
	}
	/* vertical drop from each box centre down to the bus line */
	.tick::before {
		content: '';
		position: absolute;
		left: 50%;
		top: 0;
		width: 1px;
		height: 22px;
		background: var(--ink);
	}
	/* bus line: box 1 centre → box 3 centre */
	.tick::after {
		content: '';
		position: absolute;
		top: 21px;
		height: 1px;
		background: var(--ink);
		left: calc(-1 * var(--g));
		right: 0;
	}
	.tick:nth-child(1)::after {
		left: 50%;
	}
	.tick:nth-child(3)::after {
		right: 50%;
	}
	/* middle continues down from the bus to the API */
	.tick:nth-child(2)::before {
		height: 40px;
	}
	.arrow {
		position: absolute;
		left: 50%;
		top: 42px;
		transform: translateX(-50%);
		font-size: 15px;
		line-height: 1;
		color: var(--ink);
	}

	/* ---- API + model tiers ---- */
	.api,
	.model {
		width: 60%;
		margin-inline: auto;
		padding: 16px;
	}
	.api {
		background: var(--accent);
		color: var(--on-accent);
	}
	.api .name {
		font-size: 17px;
	}
	.api .note {
		color: var(--on-accent);
	}
	.model {
		background: var(--ink);
		color: var(--bg);
	}
	.model .name {
		font-size: 17px;
	}
	.model .note {
		color: var(--bg);
		opacity: 0.7;
	}
	.down {
		margin: 10px 0;
		text-align: center;
		font-size: 15px;
		line-height: 1;
		color: var(--ink);
	}

	@media (max-width: 639px) {
		.arch {
			--g: 10px;
			padding: 16px 14px 22px;
		}
		/* phones: clients stack, the bus becomes a single arrow */
		.clients {
			grid-template-columns: 1fr;
		}
		.client {
			padding: 10px 12px;
		}
		.connector {
			display: block;
			height: 40px;
		}
		.tick {
			display: none;
		}
		.arrow {
			top: 12px;
		}
		.api,
		.model {
			width: 100%;
		}
	}
</style>
