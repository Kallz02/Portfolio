<!--
	Detail card for one timeline entry. Used twice: the sticky desktop panel and the mobile card.
-->
<script lang="ts">
	import { fade } from 'svelte/transition';
	import { dateRange, duration } from '#lib/data/site.ts';
	import type { Entry } from '#lib/data/site.ts';

	let {
		entry,
		index,
		count,
		onprev,
		onnext
	}: {
		entry: Entry;
		index: number;
		count: number;
		onprev: () => void;
		onnext: () => void;
	} = $props();
</script>

{#key entry}
	<article class="panel" in:fade={{ duration: 250 }}>
		<div class="head">
			<img class="logo" src={entry.logo} alt="" width="52" height="52" />
			<span class="chip on tag">{entry.tag}</span>
			<div class="nav">
				<span class="mono count">{index + 1} / {count}</span>
				<button
					type="button"
					class="navbtn"
					onclick={onprev}
					disabled={index === 0}
					aria-label="Previous entry"
				>
					←
				</button>
				<button
					type="button"
					class="navbtn filled"
					onclick={onnext}
					disabled={index === count - 1}
					aria-label="Next entry"
				>
					→
				</button>
			</div>
			<span class="mono accent range">{dateRange(entry)} · {duration(entry)}</span>
		</div>

		<h3 class="title">{entry.title}</h3>
		<p class="org">{entry.orgLong ?? entry.org}</p>

		{#if entry.facts.length}
			<dl class="facts">
				{#each entry.facts as [label, value] (label)}
					<div class="fact">
						<dt class="mono">{label}</dt>
						<dd>{value}</dd>
					</div>
				{/each}
			</dl>
		{/if}

		{#if entry.chips.length}
			<div class="chips">
				{#each entry.chips as chip (chip)}
					<span class="chip">{chip}</span>
				{/each}
			</div>
		{/if}

		{#if entry.points.length}
			<p class="mono accent blocklabel">{entry.kind === 'edu' ? 'Highlights' : 'What I did'}</p>
			<ol class="points">
				{#each entry.points as point, i (point)}
					<li>
						<span class="n">{String(i + 1).padStart(2, '0')}</span>
						<span>{point}</span>
					</li>
				{/each}
			</ol>
		{/if}

		{#if entry.link}
			<a class="link" href={entry.link.href} target="_blank" rel="noreferrer">
				{entry.link.label} ↗
			</a>
		{/if}
	</article>
{/key}

<style>
	.panel {
		background: var(--paper);
		border: 1.5px solid var(--ink);
		border-top: 6px solid var(--accent);
		padding: 24px;
	}
	.head {
		display: grid;
		grid-template-columns: 52px minmax(0, 1fr) auto;
		column-gap: 14px;
		row-gap: 8px;
		align-items: center;
	}
	.logo {
		grid-column: 1;
		grid-row: 1 / 3;
		align-self: start;
		width: 52px;
		height: 52px;
		object-fit: contain;
		background: #fff;
	}
	.tag {
		white-space: nowrap;
		grid-column: 2;
		grid-row: 1;
		justify-self: start;
	}
	.nav {
		grid-column: 3;
		grid-row: 1;
		display: flex;
		align-items: center;
		gap: 8px;
	}
	.count {
		margin-right: 4px;
		white-space: nowrap;
	}
	.navbtn {
		width: 44px;
		height: 44px;
		display: inline-flex;
		align-items: center;
		justify-content: center;
		padding: 0;
		font-size: 16px;
		line-height: 1;
		border: 1.5px solid var(--ink);
		background: transparent;
		color: var(--ink);
		cursor: pointer;
		transition:
			background-color 150ms,
			color 150ms,
			opacity 150ms;
	}
	.navbtn.filled {
		background: var(--ink);
		color: var(--bg);
	}
	.navbtn:disabled {
		opacity: 0.3;
		cursor: default;
	}
	.navbtn:not(:disabled):hover {
		background: var(--accent);
		border-color: var(--accent);
		color: var(--on-accent);
	}
	.range {
		grid-column: 2 / 4;
		grid-row: 2;
		white-space: nowrap;
		overflow: hidden;
		text-overflow: ellipsis;
	}
	.title {
		font-size: 26px;
		line-height: 1.1;
		font-weight: 700;
		letter-spacing: -0.02em;
		margin: 20px 0 0;
	}
	.org {
		font-size: 17px;
		color: var(--gray);
		margin: 6px 0 0;
	}
	.facts {
		margin: 20px 0 0;
		border-bottom: 1px solid var(--soft);
	}
	.fact {
		display: grid;
		grid-template-columns: 110px minmax(0, 1fr);
		align-items: center;
		min-height: 46px;
		border-top: 1px solid var(--soft);
		gap: 10px;
	}
	.fact dt,
	.fact dd {
		margin: 0;
	}
	.fact dd {
		font-size: 15px;
		font-weight: 500;
	}
	.chips {
		display: flex;
		flex-wrap: wrap;
		gap: 8px;
		margin-top: 20px;
	}
	.blocklabel {
		margin: 28px 0 10px;
	}
	.points {
		list-style: none;
		margin: 0;
		padding: 0;
		display: flex;
		flex-direction: column;
		gap: 8px;
	}
	.points li {
		display: flex;
		gap: 14px;
		font-size: 15px;
		line-height: 1.35;
	}
	.points .n {
		color: var(--accent-text);
	}
	.link {
		display: inline-block;
		margin-top: 24px;
		font-size: 15px;
		font-weight: 500;
		color: var(--accent-text);
	}
	.link:hover {
		text-decoration: underline;
		text-underline-offset: 4px;
	}
	@media (max-width: 639px) {
		.panel {
			padding: 20px;
		}
		.head {
			grid-template-columns: 44px minmax(0, 1fr) auto;
		}
		.logo {
			width: 44px;
			height: 44px;
		}
		.navbtn {
			width: 40px;
			height: 40px;
		}
	}
	@media (max-width: 639px) {
		.panel {
			padding: 18px;
		}
		.navbtn {
			width: 36px;
			height: 36px;
		}
	}
</style>
