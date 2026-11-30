<script lang="ts">
	import { profile, sections } from '#lib/data/site.ts';

	const year = new Date().getFullYear();
	const navSections = sections.filter((s) => s.id !== 'contact');

	let active = $state<string>('');
	let progress = $state(0);
	let isLight = $state(false);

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

		const els = sections
			.map((s) => document.getElementById(s.id))
			.filter((el): el is HTMLElement => el !== null);
		// eslint-disable-next-line svelte/prefer-svelte-reactivity -- plain bookkeeping inside the observer, never rendered
		const visible = new Set<string>();
		const io = new IntersectionObserver(
			(entries) => {
				for (const e of entries) {
					if (e.isIntersecting) visible.add(e.target.id);
					else visible.delete(e.target.id);
				}
				const first = sections.find((s) => visible.has(s.id));
				if (first) active = first.id;
			},
			{ rootMargin: '-40% 0px -55% 0px' }
		);
		for (const el of els) io.observe(el);
		return () => io.disconnect();
	});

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
</script>

<header>
	<div class="wrap top">
		<div class="grid12 cells">
			<div class="cell">
				<span class="l1">{profile.first} {profile.last}</span>
				<span class="l2">Portfolio, {year}</span>
			</div>
			<div class="cell">
				<span class="l1">{profile.role}</span>
				<span class="l2">{profile.roleNote}</span>
			</div>
			<div class="cell">
				<span class="l1">Index</span>
				<span class="l2">
					{#each navSections as s, i (s.id)}{#if i}<span class="sep">,&nbsp;</span>{/if}<a
							href={'#' + s.id}
							class:active={active === s.id}
						>
							{s.label}
						</a>{/each}
				</span>
			</div>
			<div class="cell">
				<span class="l1">Contact</span>
				<span class="l2"><a href={'mailto:' + profile.email}>{profile.email}</a></span>
			</div>
		</div>

		<button
			type="button"
			class="theme"
			aria-label={isLight ? 'Switch to dark theme' : 'Switch to light theme'}
			onclick={toggleTheme}
		>
			<span class="icon" aria-hidden="true"></span>
		</button>
	</div>

	<div class="wrap bar">
		<div class="rule"></div>
		<div class="progress" style:transform="scaleX({progress})"></div>
	</div>
</header>

<style>
	header {
		position: sticky;
		top: 0;
		z-index: 50;
		background: var(--bg);
		min-height: 86px;
		display: flex;
		flex-direction: column;
	}

	.top,
	.bar {
		width: 100%; /* flex-column parent + auto margins would otherwise shrink .wrap to content */
	}
	.top {
		position: relative;
		flex: 1;
	}

	.cells {
		padding-top: 24px;
	}

	.cell {
		grid-column: span 3;
		display: flex;
		flex-direction: column;
		gap: 2px;
		font-size: 15px;
		line-height: 1.35;
	}

	.l1 {
		color: var(--ink);
		font-weight: 500;
	}

	.l2 {
		color: var(--gray);
		font-weight: 400;
	}

	.l2 a {
		transition: color 150ms;
	}
	.l2 a:hover,
	.l2 a.active {
		color: var(--accent-text);
	}
	.sep {
		color: var(--gray);
	}

	.theme {
		position: absolute;
		top: 22px;
		right: var(--margin);
		width: 44px;
		height: 44px;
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

	.bar {
		position: relative;
	}
	.rule {
		height: 2px;
		background: var(--ink);
	}
	.progress {
		position: absolute;
		inset: 0 0 auto 0;
		height: 2px;
		background: var(--accent);
		transform-origin: left;
		will-change: transform;
	}

	@media (max-width: 1023px) {
		header {
			min-height: 64px;
		}
		.cells {
			padding-top: 16px;
		}
		.cell:not(:first-child) {
			display: none;
		}
		.cell:first-child {
			grid-column: span 8;
		}
		.theme {
			top: 10px;
		}
	}
</style>
