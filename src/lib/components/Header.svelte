<!--
	Header — sticky running head (desktop) and compact bar + full-screen index (mobile).
	Scroll spy + progress line; theme toggle shared by both sizes.
-->
<script lang="ts">
	import { fade, fly } from 'svelte/transition';
	import { profile, sections } from '#lib/data/site.ts';
	import { prefersReducedMotion } from '#lib/actions/reveal.ts';

	/** Index of the section on screen, or -1 while the hero is on screen. */
	let active = $state(-1);
	let progress = $state(0);
	let isLight = $state(false);

	let open = $state(false);
	let menuBtn = $state<HTMLButtonElement>();
	let closeBtn = $state<HTMLButtonElement>();

	const total = String(sections.length).padStart(2, '0');

	$effect(() => {
		if (typeof document === 'undefined') return;
		isLight = document.documentElement.classList.contains('light');
	});

	$effect(() => {
		if (typeof window === 'undefined') return;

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

	$effect(() => {
		if (typeof window === 'undefined') return;

		// The hero (#top) is observed too: while it holds the band the header reads "Home".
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
		if (!target || typeof document === 'undefined') return;
		document
			.getElementById(target.id)
			?.scrollIntoView({ behavior: prefersReducedMotion() ? 'auto' : 'smooth' });
		history.replaceState(null, '', '#' + target.id);
	}

	function toggleTheme() {
		isLight = !isLight;
		document.documentElement.classList.toggle('light', isLight);
		try {
			localStorage.setItem('theme', isLight ? 'light' : 'dark');
		} catch {
			// storage may be blocked; the class change still works for this session
		}
		const meta = document.querySelector('meta[name="theme-color"]');
		if (meta) meta.setAttribute('content', isLight ? '#eeede7' : '#000000');
	}

	// Lock the page while the menu is open and move focus in / out of it.
	let wasOpen = false;
	$effect(() => {
		if (typeof document === 'undefined') return;
		if (open) {
			wasOpen = true;
			document.documentElement.style.overflow = 'hidden';
			closeBtn?.focus();
		} else {
			document.documentElement.style.overflow = '';
			if (wasOpen) {
				wasOpen = false;
				menuBtn?.focus();
			}
		}
		return () => {
			document.documentElement.style.overflow = '';
		};
	});

	$effect(() => {
		if (typeof window === 'undefined') return;
		const mq = matchMedia('(min-width: 1024px)');
		const onChange = () => {
			if (mq.matches) open = false;
		};
		mq.addEventListener('change', onChange);
		return () => mq.removeEventListener('change', onChange);
	});

	function onMenuKeydown(event: KeyboardEvent) {
		if (event.key === 'Escape' && open) {
			event.preventDefault();
			open = false;
		}
	}

	function onMenuNav(event: MouseEvent, i: number) {
		event.preventDefault();
		open = false;
		// unlock before scrolling: the lock effect runs after this update
		if (typeof document !== 'undefined') document.documentElement.style.overflow = '';
		go(i);
	}
</script>

<svelte:window onkeydown={onMenuKeydown} />

<header>
	<div class="wrap bar">
		<a class="brand" href="#top">AK</a>

		<div class="current">
			{#key active}
				<div class="current-in" in:fly={{ y: 12, duration: prefersReducedMotion() ? 0 : 250 }}>
					{#if active === -1}
						<span class="title">Home</span>
					{:else}
						<span class="num">{sections[active].num}</span>
						<span class="title">{sections[active].label}</span>
					{/if}
				</div>
			{/key}
		</div>

		<span class="mono accent mobile-current">
			{active > -1 ? `${sections[active].num} ${sections[active].label}` : 'Home'}
		</span>

		<div class="tools">
			<span class="mono counter">{active >= 0 ? sections[active].num : '—'} / {total}</span>
			<button
				type="button"
				class="arrow"
				aria-label="Previous section"
				disabled={active <= 0}
				onclick={() => go(active - 1)}
			>
				↑
			</button>
			<button
				type="button"
				class="arrow"
				aria-label="Next section"
				disabled={active === sections.length - 1}
				onclick={() => go(active + 1)}
			>
				↓
			</button>
			<button
				type="button"
				class="theme desktop-theme"
				aria-label={isLight ? 'Switch to dark theme' : 'Switch to light theme'}
				onclick={toggleTheme}
			>
				<span class="icon" aria-hidden="true"></span>
			</button>

			<button
				type="button"
				class="menu-btn"
				bind:this={menuBtn}
				aria-label="Open menu"
				aria-expanded={open}
				aria-controls="site-menu"
				onclick={() => (open = true)}
			>
				<span class="burger" aria-hidden="true"><span></span><span></span></span>
			</button>
		</div>
	</div>

	<div class="edge"><div class="progress" style:transform="scaleX({progress})"></div></div>

	{#if open}
		<div
			id="site-menu"
			class="menu"
			role="dialog"
			aria-modal="true"
			aria-label="Site index"
			transition:fade={{ duration: prefersReducedMotion() ? 0 : 200 }}
		>
			<div class="menu-top">
				<span class="brand">AK</span>
				<button
					type="button"
					class="menu-btn close"
					bind:this={closeBtn}
					aria-label="Close menu"
					onclick={() => (open = false)}
				>
					<span class="cross" aria-hidden="true"><span></span><span></span></span>
				</button>
			</div>

			<div class="menu-rule"></div>

			<nav class="menu-list" aria-label="Sections">
				{#each sections as s, i (s.id)}
					<a
						href={'#' + s.id}
						class="menu-row"
						in:fly={{
							y: 16,
							duration: prefersReducedMotion() ? 0 : 300,
							delay: prefersReducedMotion() ? 0 : i * 40
						}}
						onclick={(e) => onMenuNav(e, i)}
					>
						<span class="num">{s.num}</span>
						<span class="label" class:on={active === i}>{s.label}</span>
					</a>
				{/each}
			</nav>

			<span class="mono menu-label">Theme</span>
			<button
				type="button"
				class="theme menu-theme"
				aria-label={isLight ? 'Switch to dark theme' : 'Switch to light theme'}
				onclick={toggleTheme}
			>
				<span class="icon" aria-hidden="true"></span>
			</button>

			<span class="mono menu-label">Contact</span>
			<a class="menu-email" href={'mailto:' + profile.email}>{profile.email}</a>
		</div>
	{/if}
</header>

<style>
	header {
		position: sticky;
		top: 0;
		z-index: 50;
		height: 52px;
		background: var(--bg);
	}

	.bar {
		display: flex;
		align-items: center;
		height: 100%;
		gap: 24px;
	}

	.brand {
		font-size: 22px;
		font-weight: 700;
		letter-spacing: -0.04em;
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
	.theme.desktop-theme {
		display: none; /* .theme.desktop-theme: must outrank the later .theme { display: grid } */
	}

	@media (min-width: 1024px) {
		header {
			height: 60px;
		}

		.bar {
			gap: 0;
		}

		.brand {
			flex: 0 0 115px;
			width: 115px;
			font-size: 26px;
		}

		.current {
			display: block;
			min-width: 0;
		}

		.current-in {
			display: flex;
			align-items: center;
			gap: 12px;
			font-size: 26px;
			font-weight: 700;
			letter-spacing: -0.04em;
			white-space: nowrap;
		}

		.current-in .num {
			color: var(--accent-text);
		}

		.current-in .title {
			color: var(--ink);
		}

		.counter {
			display: block;
		}

		.arrow,
		.theme.desktop-theme {
			display: grid;
		}

		.mobile-current,
		header .menu-btn {
			display: none; /* header .menu-btn outranks the later .menu-btn { display: grid } */
		}
	}

	.arrow {
		width: 36px;
		height: 36px;
		padding: 0;
		place-items: center;
		border: 1.5px solid var(--ink);
		background: transparent;
		color: var(--ink);
		font-family: var(--font-sans);
		font-size: 15px;
		line-height: 1;
		cursor: pointer;
		transition:
			background-color 150ms,
			color 150ms,
			opacity 150ms;
	}

	.arrow:hover:not(:disabled) {
		background: var(--ink);
		color: var(--bg);
	}

	.arrow:disabled {
		opacity: 0.3;
		cursor: default;
	}

	/* ---------- Theme toggle ---------- */

	.theme {
		width: 36px;
		height: 36px;
		padding: 0;
		display: grid;
		place-items: center;
		background: transparent;
		border: 1.5px solid var(--ink);
		color: var(--ink);
		cursor: pointer;
		transition:
			background-color 150ms,
			color 150ms;
	}

	.theme:hover {
		background: var(--ink);
		color: var(--bg);
	}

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

	/* ---------- Mobile menu button ---------- */

	.menu-btn {
		width: 40px;
		height: 40px;
		padding: 0;
		display: grid;
		place-items: center;
		border: 1.5px solid var(--ink);
		background: transparent;
		color: var(--ink);
		cursor: pointer;
		transition: background-color 150ms;
	}

	.menu-btn:hover {
		background: var(--ink);
		color: var(--bg);
	}

	/* Icons: two-line burger and an X, drawn with 1.5 px bars in currentColor. */
	.burger,
	.cross {
		position: relative;
		display: block;
		width: 18px;
		height: 12px;
	}
	.burger span,
	.cross span {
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
	.cross span {
		top: 50%;
		margin-top: -0.75px;
	}
	.cross span:first-child {
		transform: rotate(45deg);
	}
	.cross span:last-child {
		transform: rotate(-45deg);
	}
	.menu-btn:hover .cross span:first-child {
		transform: rotate(135deg);
	}
	.menu-btn:hover .cross span:last-child {
		transform: rotate(45deg);
	}

	/* ---------- Bottom progress line ---------- */

	.edge {
		position: absolute;
		left: 0;
		right: 0;
		bottom: 0;
		height: 1px;
		background: var(--soft);
	}

	.progress {
		position: absolute;
		left: 0;
		right: 0;
		bottom: 0;
		height: 3px;
		background: var(--accent);
		transform-origin: left;
		will-change: transform;
	}

	/* ---------- Menu overlay ---------- */

	.menu {
		position: fixed;
		inset: 0;
		z-index: 60;
		background: var(--bg);
		overflow-y: auto;
		padding: 0 var(--margin) 40px;
	}

	.menu-top {
		height: 52px;
		display: flex;
		align-items: center;
	}

	.menu-top .brand {
		font-size: 22px;
	}

	.menu-top .close {
		margin-left: auto;
	}

	.menu-rule {
		height: 2px;
		background: var(--ink);
	}

	.menu-list {
		display: flex;
		flex-direction: column;
	}

	.menu-row {
		min-height: 84px;
		display: flex;
		align-items: center;
		gap: 24px;
		border-bottom: 1px solid var(--soft);
		font-size: clamp(36px, 12vw, 48px);
		font-weight: 700;
		letter-spacing: -0.04em;
		line-height: 1;
	}

	.menu-row .num {
		color: var(--accent-text);
	}

	.menu-row .label {
		color: var(--ink);
	}

	.menu-row .label.on {
		color: var(--accent-text);
	}

	.menu-label {
		display: block;
		margin-top: 32px;
	}

	.menu-theme {
		width: 44px;
		height: 44px;
		margin-top: 10px;
	}

	.menu-email {
		display: inline-block;
		margin-top: 10px;
		font-size: 20px;
		font-weight: 500;
		color: var(--ink);
		text-decoration: underline;
		text-underline-offset: 3px;
	}
</style>
