<script lang="ts">
	import Footer from '#lib/components/layout/Footer.svelte';
	import Header from '#lib/components/layout/Header.svelte';
	import Activity from '#lib/components/sections/Activity.svelte';
	import Capabilities from '#lib/components/sections/Capabilities.svelte';
	import Contact from '#lib/components/sections/Contact.svelte';
	import Hero from '#lib/components/sections/Hero.svelte';
	import Projects from '#lib/components/sections/Projects.svelte';
	import Timeline from '#lib/components/sections/Timeline.svelte';
	import { siteDescription, siteTitle } from '#lib/config.ts';
	import type { PageProps } from './$types';

	let { data }: PageProps = $props();
</script>

<svelte:head>
	<title>{siteTitle}</title>
	<meta name="description" content={siteDescription} />
</svelte:head>

<a class="skip" href="#main">Skip to content</a>
<Header />
<main id="main">
	<Hero />
	<div class="veil">
		<Capabilities />
		<Projects />
		<Timeline />
		<Activity data={data.activity} />
	</div>
	<Contact />
</main>
<Footer />

<style>
	.skip {
		position: absolute;
		left: -9999px;
		top: 8px;
		z-index: 100;
		padding: 8px 12px;
		background: var(--accent);
		color: var(--on-accent);
	}
	.skip:focus {
		left: 8px;
	}

	/* The landscape is at full strength behind the hero and Contact and steps back in between. */
	.veil {
		position: relative;
	}
	.veil::before {
		content: '';
		position: absolute;
		inset: -270px 0 -60px; /* reaches up behind the hero's status row */
		z-index: -1;
		pointer-events: none;
		background: linear-gradient(
			transparent,
			var(--veil) 130px,
			var(--veil) calc(100% - 240px),
			transparent
		);
	}
	@media (max-width: 1023px) {
		.veil::before {
			top: -400px;
		}
	}
</style>
