<!--
	Section heading used by every numbered section:
	heavy rule, big accent number, big title, small note on the right (desktop) or below (mobile).
	Number and title come from `sections` in src/lib/data/profile.ts.
-->
<script lang="ts">
	import { reveal } from '#lib/actions/reveal.ts';
	import { sectionById, type SectionId } from '#lib/data/profile.ts';

	let { id, note = '' }: { id: SectionId; note?: string } = $props();

	const { num, label: title } = $derived(sectionById(id));
</script>

<header class="head">
	<hr class="rule heavy" use:reveal={'line'} />
	<div class="grid12 row">
		<span class="num"><span class="mask"><span use:reveal={'rise'}>{num}</span></span></span>
		<h2 class="title">
			<span class="mask"><span use:reveal={'rise'} style="--d: 90ms">{title}</span></span>
		</h2>
		{#if note}<p class="note" use:reveal style="--d: 160ms">{note}</p>{/if}
	</div>
</header>

<style>
	.head {
		margin-bottom: 64px;
	}
	.row {
		padding-top: 16px;
		align-items: start;
	}
	.num,
	.title {
		font-size: clamp(56px, 8.4vw, 120px);
		line-height: 0.9;
		font-weight: 700;
		letter-spacing: -0.05em;
		margin: 0;
	}
	.num {
		grid-column: 1 / 3;
		color: var(--accent-text);
		margin-left: -0.04em;
	}
	.title {
		grid-column: 3 / 10;
	}
	.note {
		grid-column: 10 / 13;
		margin: 10px 0 0;
		font-size: 15px;
		line-height: 1.4;
		color: var(--gray);
	}
	@media (max-width: 1023px) {
		.num {
			grid-column: 1 / 3;
		}
		.title {
			grid-column: 3 / 13;
		}
		.note {
			grid-column: 3 / 13;
			margin-top: 16px;
		}
	}
	@media (max-width: 639px) {
		.head {
			margin-bottom: 40px;
		}
		.num {
			grid-column: 1 / 4;
		}
		.title {
			grid-column: 4 / 13;
			/* "Capabilities" must fit the 9-column title slot on a 320 px phone */
			font-size: min(56px, 13vw);
		}
		.note {
			grid-column: 1 / 13;
		}
	}
</style>
