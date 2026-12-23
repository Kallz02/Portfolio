<!--
	Headline stats: contributions, longest streak, most used language.
	The numbers count up each time they come into view (back to 0 once fully off screen), and glide
	to new values when live data arrives after they have counted.
-->
<script lang="ts">
	import { untrack } from 'svelte';
	import { reveal } from '#lib/actions/reveal.ts';
	import { prefersReducedMotion } from '#lib/motion.ts';

	let { total, streak, topLanguage }: { total: number; streak: number; topLanguage: string } =
		$props();

	// The server renders the final values; the count-up only starts in the browser.
	// svelte-ignore state_referenced_locally
	let shownTotal = $state(total);
	// svelte-ignore state_referenced_locally
	let shownStreak = $state(streak);

	let el = $state<HTMLDivElement>();
	let counted = false;
	let run = 0; // bumping it stops a count that is still running

	/** Animate the shown numbers from where they are to `toTotal` / `toStreak` over `duration` ms. */
	function countTo(toTotal: number, toStreak: number, duration: number) {
		const id = ++run;
		const t0 = shownTotal;
		const s0 = shownStreak;
		if (prefersReducedMotion() || duration === 0) {
			shownTotal = toTotal;
			shownStreak = toStreak;
			return;
		}
		const start = performance.now();
		const step = (now: number) => {
			if (id !== run) return;
			const p = Math.min(1, (now - start) / duration);
			const eased = 1 - Math.pow(1 - p, 3);
			shownTotal = Math.round(t0 + (toTotal - t0) * eased);
			shownStreak = Math.round(s0 + (toStreak - s0) * eased);
			if (p < 1) requestAnimationFrame(step);
		};
		requestAnimationFrame(step);
	}

	function reset() {
		run++;
		counted = false;
		shownTotal = 0;
		shownStreak = 0;
	}

	$effect(() => {
		if (!el || prefersReducedMotion()) return;
		reset();
		const io = new IntersectionObserver(([e]) => {
			if (e.isIntersecting && !counted) {
				counted = true;
				countTo(total, streak, 1200);
			} else if (!e.isIntersecting) {
				reset();
			}
		});
		io.observe(el);
		return () => io.disconnect();
	});

	// New numbers (live refresh): glide if already counted; otherwise the observer counts to them.
	$effect(() => {
		const [toTotal, toStreak] = [total, streak];
		untrack(() => {
			if (counted) countTo(toTotal, toStreak, 800);
			else if (prefersReducedMotion()) countTo(toTotal, toStreak, 0);
		});
	});
</script>

<div class="stats" bind:this={el}>
	<div class="stat" use:reveal style="--d: 0ms">
		<span class="value">{shownTotal.toLocaleString('en-US')}</span>
		<span class="mono">Contributions in the last year</span>
	</div>
	<div class="stat" use:reveal style="--d: 120ms">
		<span class="value">{shownStreak} days</span>
		<span class="mono">Longest streak</span>
	</div>
	<div class="stat" use:reveal style="--d: 240ms">
		<span class="value">{topLanguage}</span>
		<span class="mono">Most used language</span>
	</div>
</div>

<style>
	.stats {
		grid-column: 9 / 13;
		display: flex;
		flex-direction: column;
	}
	.stat {
		display: flex;
		flex-direction: column;
		gap: 4px;
		padding: 12px 0;
	}
	.stat:first-child {
		padding-top: 0;
	}
	.stat + .stat {
		border-top: 1px solid var(--soft);
	}
	.value {
		font-size: 44px;
		font-weight: 700;
		letter-spacing: -0.04em;
		line-height: 1;
		color: var(--ink);
	}

	@media (max-width: 1023px) {
		.stats {
			grid-column: 1 / -1;
			flex-direction: row;
			gap: 24px;
		}
		.stat {
			flex: 1;
			padding: 0;
		}
		.stat + .stat {
			border-top: 0;
		}
		.value {
			font-size: 34px;
		}
	}

	@media (max-width: 639px) {
		.stats {
			flex-wrap: wrap;
			gap: 14px 24px;
		}
		.stat {
			flex: 1 1 auto;
		}
		.value {
			font-size: 28px;
		}
	}
</style>
