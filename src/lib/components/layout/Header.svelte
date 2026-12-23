<!--
	Header — sticky running head (desktop ≥ 1024 px) and compact bar + full-screen menu (mobile).
	Scroll spy names the section on screen; the progress line at the bottom tracks the whole page.
-->
<script lang="ts">
	import { fly } from 'svelte/transition';
	import Mark from '#lib/components/layout/Mark.svelte';
	import MobileMenu from '#lib/components/layout/MobileMenu.svelte';
	import ThemeToggle from '#lib/components/layout/ThemeToggle.svelte';
	import { sections } from '#lib/data/profile.ts';
	import { ms } from '#lib/motion.ts';
	import { scrollToId } from '#lib/scroll.ts';

	/** Index of the section on screen, or -1 while the hero is on screen ("Home"). */
	let active = $state(-1);
	let progress = $state(0);
	let menuOpen = $state(false);
	let menuBtn = $state<HTMLButtonElement>();

	const total = String(sections.length).padStart(2, '0');

	// Page scroll progress (0–1), updated at most once per frame.
	$effect(() => {
		let frame = 0;
		const update = () => {
			frame = 0;
			const max = document.documentElement.scrollHeight - window.innerHeight;
			progress = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
		};
		const onScroll = () => {
			if (!frame) frame = requestAnimationFrame(update);
		};

		update();
		window.addEventListener('scroll', onScroll, { passive: true });
		window.addEventListener('resize', onScroll);
		return () => {
			window.removeEventListener('scroll', onScroll);
			window.removeEventListener('resize', onScroll);
			if (frame) cancelAnimationFrame(frame);
		};
	});

	// Scroll spy. The hero (#top) is observed too: while it is on screen the header reads "Home".
	$effect(() => {
		const els = ['top', ...sections.map((s) => s.id)]
			.map((id) => document.getElementById(id))
			.filter((el): el is HTMLElement => el !== null);
		// eslint-disable-next-line svelte/prefer-svelte-reactivity -- plain bookkeeping inside the observer, never rendered
		const visible = new Set<string>();
		const io = new IntersectionObserver(
			(entries) => {
				for (const e of entries) {
					if (e.isIntersecting) visible.add(e.target.id);
					else visible.delete(e.target.id);
				}
				const index = sections.findIndex((s) => visible.has(s.id));
				if (visible.has('top') || window.scrollY < 200) active = -1;
				else if (index >= 0) active = index;
			},
			{ rootMargin: '-40% 0px -55% 0px' }
		);
		for (const el of els) io.observe(el);
		return () => io.disconnect();
	});

	function go(i: number) {
		const target = sections[i];
		if (target) scrollToId(target.id);
	}
</script>

<header class:scrolled={progress > 0}>
	<div class="wrap bar">
		<a class="brand" href="#top" aria-label="AK, back to top"><Mark /></a>

		<div class="current">
			{#key active}
				<div class="current-in" in:fly={{ y: 12, duration: ms(250) }}>
					{#if active === -1}
						<span class="title">Home</span>
					{:else}
						<span class="num">{sections[active].num}</span>
						<span class="title">{sections[active].label}</span>
					{/if}
				</div>
			{/key}
		</div>

		<span class="mono mobile-current">
			{active > -1 ? `${sections[active].num} ${sections[active].label}` : 'Home'}
		</span>

		<div class="tools">
			<span class="mono counter">{active >= 0 ? sections[active].num : '—'} / {total}</span>
			<button
				type="button"
				class="icon-btn arrow"
				aria-label="Previous section"
				disabled={active <= 0}
				onclick={() => go(active - 1)}
			>
				↑
			</button>
			<button
				type="button"
				class="icon-btn arrow"
				aria-label="Next section"
				disabled={active === sections.length - 1}
				onclick={() => go(active + 1)}
			>
				↓
			</button>
			<span class="desktop-theme"><ThemeToggle /></span>

			<button
				type="button"
				class="icon-btn menu-btn"
				bind:this={menuBtn}
				aria-label="Open menu"
				aria-expanded={menuOpen}
				aria-controls="site-menu"
				onclick={() => (menuOpen = true)}
			>
				<span class="burger" aria-hidden="true"><span></span><span></span></span>
			</button>
		</div>
	</div>

	<div class="edge"><div class="progress" style:transform="scaleX({progress})"></div></div>

	<MobileMenu bind:open={menuOpen} {active} trigger={menuBtn} />
</header>

<style>
	header {
		position: sticky;
		top: 0;
		z-index: 50;
		height: var(--header-h);
	}

	/* Clear over the first screen, frosted once the page scrolls. On a pseudo-element: a blur on the
	   header itself would trap the full-screen menu inside it. */
	header::before {
		content: '';
		position: absolute;
		inset: 0;
		z-index: -1;
		background: color-mix(in srgb, var(--bg) 72%, transparent);
		backdrop-filter: blur(16px);
		opacity: 0;
		transition: opacity 250ms;
	}
	.scrolled::before {
		opacity: 1;
	}

	.bar {
		display: flex;
		align-items: center;
		height: 100%;
		gap: 24px;
	}

	.brand {
		font-size: 24px;
		color: var(--ink);
	}

	.tools {
		margin-left: auto;
		display: flex;
		align-items: center;
		gap: 8px;
	}

	/* ---------- Desktop running head ---------- */

	.current,
	.counter,
	.arrow,
	.desktop-theme {
		display: none;
	}

	@media (min-width: 1024px) {
		.bar {
			gap: 0;
		}

		.brand {
			flex: 0 0 60px;
			font-size: 26px;
		}

		.current {
			display: block;
			min-width: 0;
		}

		.current-in {
			display: flex;
			align-items: center;
			gap: 10px;
			font-size: 20px;
			font-weight: 600;
			letter-spacing: -0.03em;
			white-space: nowrap;
		}

		.current-in .num {
			color: var(--gray);
		}

		.current-in .title {
			color: var(--ink);
		}

		.counter {
			display: block;
			margin-right: 28px;
		}

		.arrow {
			display: grid;
		}

		.desktop-theme {
			display: contents;
		}

		.mobile-current,
		.menu-btn {
			display: none;
		}
	}

	/* ---------- Mobile menu button: two-line burger ---------- */

	.menu-btn {
		--size: 40px;
	}
	.burger {
		position: relative;
		display: block;
		width: 18px;
		height: 12px;
	}
	.burger span {
		position: absolute;
		left: 0;
		width: 100%;
		height: 1.5px;
		background: currentColor;
		transition: transform 250ms var(--ease-out);
	}
	.burger span:first-child {
		top: 2px;
	}
	.burger span:last-child {
		bottom: 2px;
		width: 66%;
	}
	.menu-btn:hover .burger span:last-child {
		transform: scaleX(1.5);
		transform-origin: left;
	}

	/* ---------- Bottom progress line ---------- */

	.edge {
		position: absolute;
		left: 0;
		right: 0;
		bottom: 0;
	}

	.progress {
		position: absolute;
		left: 0;
		right: 0;
		bottom: 0;
		height: 2px;
		background: var(--accent);
		transform-origin: left;
		will-change: transform;
	}
</style>
