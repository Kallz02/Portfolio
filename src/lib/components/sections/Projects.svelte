<!--
	02 — Projects. Case tabs and the open case. A tool clicked in Capabilities filters the tabs;
	that state is shared through `projectView` (src/lib/state/projects.svelte.ts).
-->
<script lang="ts">
	import SectionHead from '#lib/components/SectionHead.svelte';
	import ProjectCase from '#lib/components/projects/ProjectCase.svelte';
	import ProjectFilterBar from '#lib/components/projects/ProjectFilterBar.svelte';
	import ProjectTabs from '#lib/components/projects/ProjectTabs.svelte';
</script>

<section id="projects">
	<div class="wrap">
		<SectionHead
			id="projects"
			note="Pick a case — or click a tool in Capabilities to filter this list."
		/>
		<ProjectFilterBar />
		<ProjectTabs />
		<hr class="rule heavy tabs-rule" />
		<ProjectCase />
	</div>
</section>

<style>
	section {
		padding-bottom: 110px;
	}
	.tabs-rule {
		margin-top: 30px;
		margin-bottom: 40px;
	}
</style>
