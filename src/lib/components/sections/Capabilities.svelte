<!--
	Capabilities — the tool wall. Bright tools are used daily, gray ones used before.
	Clicking a tool that has projects filters and opens the matching case in Projects.
-->
<script lang="ts">
	import { reveal } from '#lib/actions/reveal.ts';
	import SectionHead from '#lib/components/SectionHead.svelte';
	import { projects, toolProjects } from '#lib/data/projects.ts';
	import { dailyTools, stack } from '#lib/data/stack.ts';
	import { openTool } from '#lib/state/projects.svelte.ts';

	let hovered = $state<string | null>(null);

	/** Hint shown at the right of a group header when its hovered tool has projects. */
	function hint(tools: string[]): string {
		const tool = hovered;
		if (!tool || !tools.includes(tool)) return '';
		const hits = toolProjects[tool];
		if (!hits?.length) return '';
		const more = hits.length > 1 ? ` · +${hits.length - 1} more` : '';
		return `${tool} → opens ${projects[hits[0]].name}${more}`;
	}

	function ariaLabel(tool: string): string {
		const hits = toolProjects[tool] ?? [];
		const more = hits.length > 1 ? ` (${hits.length} projects)` : '';
		return `${tool} — open ${projects[hits[0]].name}${more}`;
	}
</script>

<section id="capabilities">
	<div class="wrap">
		<SectionHead
			id="capabilities"
			note="Bright = daily, gray = used before. Click a tool to open its project; the small number counts them."
		/>

		{#each stack as g, gi (g.group)}
			<hr class="rule" class:heavy={gi === 0} use:reveal={'line'} />

			<div class="ghead">
				<div class="gname">
					<span class="gnum" use:reveal style="--d: 60ms">1.{gi + 1}</span>
					<span class="mask">
						<span class="gtitle" use:reveal={'rise'}>{g.group}</span>
					</span>
				</div>
				<span class="hint mono" aria-live="polite">{hint(g.tools)}</span>
			</div>

			<div class="wall">
				{#each g.tools as tool, i (tool)}
					{@const hits = toolProjects[tool]}
					<span class="item" use:reveal style="--d: {i * 40}ms">
						{#if hits?.length}
							<button
								type="button"
								class="tbtn tool"
								class:bright={dailyTools.has(tool)}
								aria-label={ariaLabel(tool)}
								onmouseenter={() => (hovered = tool)}
								onmouseleave={() => (hovered = null)}
								onfocus={() => (hovered = tool)}
								onblur={() => (hovered = null)}
								onclick={() => openTool(tool)}
							>
								{tool}<sup>{hits.length}</sup>
							</button>
						{:else}
							<span class="tool" class:bright={dailyTools.has(tool)}>{tool}</span>
						{/if}
					</span>
				{/each}
			</div>
		{/each}

		<hr class="rule" />
	</div>
</section>

<style>
	section {
		padding-bottom: 110px;
	}

	.ghead {
		display: flex;
		align-items: baseline;
		justify-content: space-between;
		flex-wrap: wrap;
		gap: 8px 20px;
		padding-top: 16px;
	}
	.gname {
		display: flex;
		align-items: baseline;
		gap: 20px;
	}
	.gnum {
		display: inline-block; /* use:reveal animates its transform */
		font-family: var(--font-mono);
		font-size: 15px;
		color: var(--gray);
	}
	.gtitle {
		font-size: clamp(24px, 2.4vw, 34px);
		font-weight: 700;
		letter-spacing: -0.03em;
	}
	.hint {
		text-align: right;
		color: var(--ink);
	}

	.wall {
		display: flex;
		flex-wrap: wrap;
		column-gap: 26px;
		row-gap: 18px;
		margin-top: 24px;
		margin-bottom: 34px;
	}
	.item {
		display: inline-flex;
	}

	/* Reset the button, then apply the tool type scale. */
	.tbtn {
		background: none;
		border: 0;
		padding: 0;
		font: inherit;
		color: inherit;
		cursor: pointer;
		text-align: left;
	}
	.tool {
		font-size: clamp(32px, 4.2vw, 60px);
		font-weight: 700;
		letter-spacing: -0.04em;
		line-height: 1;
		color: var(--gray);
		white-space: nowrap;
	}
	.tool.bright {
		color: var(--ink);
	}
	.tbtn {
		transition:
			color 150ms,
			text-decoration-color 150ms;
	}
	.tbtn:hover,
	.tbtn:focus-visible {
		color: var(--accent-text);
		text-decoration: underline;
		text-decoration-thickness: 3px;
		text-underline-offset: 6px;
	}
	sup {
		font-family: var(--font-mono);
		font-size: 14px;
		font-weight: 400;
		letter-spacing: 0;
		vertical-align: top;
		margin-left: 5px;
		color: var(--accent-text);
	}

	@media (max-width: 639px) {
		section {
			padding-bottom: 80px;
		}
		/* it would wrap and push the tools down under the finger, so the tap would miss */
		.hint {
			display: none;
		}
	}
</style>
