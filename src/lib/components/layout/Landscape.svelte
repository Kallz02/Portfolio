<!--
	The landscape behind the whole page: one picture on the first screen, one at the foot, and a
	tile that repeats without a seam in between, so it fits a page of any height.
	Pictures: src/lib/pics/ridges, made by ak-brand/source/site_scenes.py (name "web").
-->
<script lang="ts">
	import { parallax } from '#lib/actions/parallax.ts';
</script>

<div class="landscape" aria-hidden="true">
	<div class="loop"></div>
	<div class="top" use:parallax={0.12}></div>
	<div class="foot"></div>
</div>

<style>
	.landscape {
		position: absolute;
		inset: 0;
		z-index: -1;
		overflow: hidden;
		pointer-events: none;
		container-type: inline-size;
	}
	.landscape > div {
		--w: max(100cqw, 1440px); /* the pictures never get narrower than this; the sides are cut */
		--h: calc(var(--w) * 0.625);
		position: absolute;
		left: calc(50% - var(--w) / 2);
		width: var(--w);
		background-size: 100% auto;
	}
	.top {
		top: 0;
		height: var(--h);
		background-image: url('../../pics/ridges/top-dark.webp');
		mask-image: linear-gradient(#000 88%, transparent);
	}
	.loop {
		top: calc(var(--h) * 0.88);
		bottom: calc(var(--h) * 0.8);
		background-image: url('../../pics/ridges/loop-dark.webp');
	}
	.foot {
		bottom: 0;
		height: var(--h);
		background-image: url('../../pics/ridges/foot-dark.webp');
		mask-image: linear-gradient(transparent, #000 20%);
	}
	:global(html.light) .top {
		background-image: url('../../pics/ridges/top-light.webp');
	}
	:global(html.light) .loop {
		background-image: url('../../pics/ridges/loop-light.webp');
	}
	:global(html.light) .foot {
		background-image: url('../../pics/ridges/foot-light.webp');
	}

	@media (max-width: 639px) {
		.landscape > div {
			--w: 1180px;
		}
	}
</style>
