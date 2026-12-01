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
	<Capabilities />
	<Projects />
	<Timeline />
	<Activity data={data.activity} />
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
</style>
