<script lang="ts">
	import Header from '#lib/components/Header.svelte';
	import Hero from '#lib/components/Hero.svelte';
	import Capabilities from '#lib/components/Capabilities.svelte';
	import Projects from '#lib/components/Projects.svelte';
	import Timeline from '#lib/components/Timeline.svelte';
	import Activity from '#lib/components/Activity.svelte';
	import Contact from '#lib/components/Contact.svelte';
	import { siteDescription, siteTitle } from '#lib/config.js';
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
