<!--
	Full-screen section index for phones and tablets (< 1024 px), opened from the header's menu button.
	Locks page scroll while open, moves focus in and back out, closes on Escape or a section tap.
-->
<script lang="ts">
	import { fade, fly } from 'svelte/transition';
	import Mark from '#lib/components/layout/Mark.svelte';
	import ThemeToggle from '#lib/components/layout/ThemeToggle.svelte';
	import { profile, sections } from '#lib/data/profile.ts';
	import { ms } from '#lib/motion.ts';
	import { scrollToId } from '#lib/scroll.ts';

	let {
		open = $bindable(),
		active,
		trigger
	}: {
		open: boolean;
		/** Index of the section on screen (highlighted), or -1. */
		active: number;
		/** The button that opens the menu; focus returns to it on close. */
		trigger?: HTMLElement;
	} = $props();

	let closeBtn = $state<HTMLButtonElement>();

	// Lock the page while the menu is open and move focus in / out of it.
	let wasOpen = false;
	$effect(() => {
		if (open) {
			wasOpen = true;
			document.documentElement.style.overflow = 'hidden';
			closeBtn?.focus();
		} else {
			document.documentElement.style.overflow = '';
			if (wasOpen) {
				wasOpen = false;
				// a plain focus() would stop the smooth scroll to the chosen section
				trigger?.focus({ preventScroll: true });
			}
		}
		return () => {
			document.documentElement.style.overflow = '';
		};
	});

	// Growing past the breakpoint hides the menu button, so close the menu too.
	$effect(() => {
		const mq = matchMedia('(min-width: 1024px)');
		const onChange = () => {
			if (mq.matches) open = false;
		};
		mq.addEventListener('change', onChange);
		return () => mq.removeEventListener('change', onChange);
	});

	function onkeydown(event: KeyboardEvent) {
		if (event.key === 'Escape' && open) {
			event.preventDefault();
			open = false;
		}
	}

	function goTo(event: MouseEvent, id: string) {
		event.preventDefault();
		open = false;
		// unlock before scrolling: the lock effect runs after this update
		document.documentElement.style.overflow = '';
		scrollToId(id);
	}
</script>

<svelte:window {onkeydown} />

{#if open}
	<div
		id="site-menu"
		class="menu"
		role="dialog"
		aria-modal="true"
		aria-label="Site index"
		transition:fade={{ duration: ms(200) }}
	>
		<div class="menu-top">
			<span class="brand"><Mark /></span>
			<button
				type="button"
				class="icon-btn close"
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
					in:fly={{ y: 16, duration: ms(300), delay: ms(i * 40) }}
					onclick={(e) => goTo(e, s.id)}
				>
					<span class="num">{s.num}</span>
					<span class="label" class:on={active === i}>{s.label}</span>
				</a>
			{/each}
		</nav>

		<span class="mono menu-label">Theme</span>
		<div class="menu-theme"><ThemeToggle /></div>

		<span class="mono menu-label">Contact</span>
		<a class="menu-email" href={'mailto:' + profile.email}>{profile.email}</a>
	</div>
{/if}

<style>
	.menu {
		position: fixed;
		inset: 0;
		z-index: 60;
		background: var(--bg);
		overflow-y: auto;
		padding: 0 var(--margin) 40px;
	}

	.menu-top {
		height: var(--header-h);
		display: flex;
		align-items: center;
	}

	.brand {
		font-size: 24px;
		color: var(--ink);
	}

	/* X icon: two 1.5 px bars in currentColor that turn a further 90° on hover. */
	.close {
		--size: 40px;
		margin-left: auto;
	}
	.cross {
		position: relative;
		display: block;
		width: 18px;
		height: 12px;
	}
	.cross span {
		position: absolute;
		left: 0;
		top: 50%;
		width: 100%;
		height: 1.5px;
		margin-top: -0.75px;
		background: currentColor;
		transition: transform 250ms var(--ease-out);
	}
	.cross span:first-child {
		transform: rotate(45deg);
	}
	.cross span:last-child {
		transform: rotate(-45deg);
	}
	.close:hover .cross span:first-child {
		transform: rotate(135deg);
	}
	.close:hover .cross span:last-child {
		transform: rotate(45deg);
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
		color: var(--gray);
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
		--size: 44px;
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
