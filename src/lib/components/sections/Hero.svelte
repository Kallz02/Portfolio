<!--
	Hero — the big name, section index, about + buttons, portrait and the status strip.
	The entrance (word rise, wipes, fades) is CSS keyframes and replays each time the hero returns.
-->
<script lang="ts">
	import { parallax } from '#lib/actions/parallax.ts';
	import { profile, sections } from '#lib/data/profile.ts';

	// Replay the entrance each time the hero comes back on screen: while it is fully off screen
	// `out` sets `animation: none`, and removing it restarts the keyframes.
	let out = $state(false);
	let section = $state<HTMLElement>();
	$effect(() => {
		if (!section) return;
		const io = new IntersectionObserver(([e]) => (out = !e.isIntersecting));
		io.observe(section);
		return () => io.disconnect();
	});
</script>

<section id="top" class:out bind:this={section}>
	<div class="wrap">
		<div class="nameblock">
			<h1 use:parallax={0.18}>
				<span class="line"><span class="word" style="--d: 0ms">{profile.first}</span></span>
				<span class="line"><span class="word" style="--d: 120ms">{profile.last}</span></span>
			</h1>

			<a
				class="scroll"
				href="#capabilities"
				aria-label="Scroll to Capabilities"
				use:parallax={0.32}
			>
				<span class="scroll-in">
					<span class="scroll-label">(Scroll)</span>
					<span class="scroll-arrow" aria-hidden="true">↓</span>
				</span>
			</a>
		</div>

		<div class="gap-40"></div>
		<hr class="rule" />

		<div class="grid12 intro">
			<div class="index">
				<span class="mono">Index</span>
				<nav aria-label="Sections">
					<ul>
						{#each sections as s, i (s.id)}
							<li style="--i: {i}">
								<a href={'#' + s.id}>
									<span class="num">{s.num}</span>
									<span class="label">{s.label}</span>
								</a>
							</li>
						{/each}
					</ul>
				</nav>
			</div>

			<div class="about">
				<span class="mono">About</span>
				<p class="about-copy">{profile.about}</p>
				<div class="buttons">
					<a class="btn primary" href={'mailto:' + profile.email}>Email me →</a>
					<a class="btn secondary" href={profile.resume} target="_blank" rel="noreferrer">
						Résumé ↓
					</a>
				</div>
			</div>

			<div class="portrait">
				<div class="portrait-box">
					<img src={profile.photo} alt={profile.photoAlt} width="640" height="300" />
				</div>
				<span class="mono caption">Fig. 1 — {profile.first} {profile.last}</span>
			</div>
		</div>

		<div class="gap-48"></div>
		<hr class="rule heavy" />

		<div class="grid12 status">
			{#each profile.status as s, i (s.label)}
				<div class="status-cell" style="--i: {i}">
					<span class="mono">{s.label}</span>
					<span class="value">
						{#if s.live}<span class="dot" aria-hidden="true">●</span>{/if}{s.value}
					</span>
				</div>
			{/each}
			<div class="status-cell" style="--i: {profile.status.length}">
				<span class="mono">Résumé</span>
				<span class="value">
					<a class="download draw" href={profile.resume} target="_blank" rel="noreferrer">
						Download PDF ↓
					</a>
				</span>
			</div>
		</div>

		<hr class="rule" />
		<div class="bottom"></div>
	</div>
</section>

<style>
	section {
		padding-top: 0;
	}

	/* ---------- Name block ---------- */
	.nameblock {
		position: relative;
		/* parallax pushes the name down; clip it at the block's bottom so it sinks behind the rule */
		clip-path: inset(-200px -100vw 0 -100vw);
		padding-top: 10px;
	}

	h1 {
		margin: 0;
		font-size: clamp(72px, 18.6vw, 268px);
		font-weight: 700;
		letter-spacing: -0.06em;
		line-height: 0.84;
		color: var(--ink);
		margin-left: -0.03em;
	}

	.line {
		display: block;
		overflow: hidden;
		/* room for descenders (the y in Akshay) inside the clip, without changing line spacing */
		padding-bottom: 0.14em;
		margin-bottom: -0.14em;
	}

	.word {
		display: block;
	}

	@media (prefers-reduced-motion: no-preference) {
		.word {
			animation: rise 900ms var(--ease-out) both;
			animation-delay: var(--d, 0ms);
		}
		@keyframes rise {
			from {
				transform: translateY(100%);
			}
			to {
				transform: translateY(0);
			}
		}
	}

	.scroll {
		position: absolute;
		top: 32px;
		right: 0;
		width: 210px;
		height: 210px;
		background: var(--accent);
		color: var(--on-accent);
		display: block;
		overflow: hidden;
	}
	.scroll-in {
		position: absolute;
		inset: 0;
		display: block;
	}
	@media (prefers-reduced-motion: no-preference) {
		.scroll-in {
			animation: scroll-in 800ms var(--ease-out) both;
			animation-delay: 350ms;
		}
		@keyframes scroll-in {
			from {
				opacity: 0;
				transform: translateX(40px);
			}
			to {
				opacity: 1;
				transform: translateX(0);
			}
		}
	}
	.scroll-label {
		position: absolute;
		top: 16px;
		left: 16px;
		font-family: var(--font-mono);
		font-size: 11px;
		line-height: 16px;
		letter-spacing: 0.06em;
		text-transform: uppercase;
		color: var(--on-accent);
	}
	.scroll-arrow {
		position: absolute;
		left: 16px;
		top: 70px;
		font-size: 120px;
		line-height: 1;
		font-weight: 300;
		color: var(--on-accent);
	}
	@media (prefers-reduced-motion: no-preference) {
		.scroll-arrow {
			animation: bob 2s ease-in-out infinite;
		}
		@keyframes bob {
			0%,
			100% {
				transform: translateY(0);
			}
			50% {
				transform: translateY(10px);
			}
		}
	}

	/* ---------- Spacing ---------- */
	.gap-40 {
		height: 40px;
	}
	.gap-48 {
		height: 48px;
	}
	.bottom {
		height: 110px;
	}

	/* ---------- Intro row ---------- */
	.intro {
		padding-top: 20px;
		align-items: start;
	}

	.index {
		grid-column: 1 / 4;
	}
	.index nav {
		margin-top: 12px;
	}
	.index ul {
		list-style: none;
		margin: 0;
		padding: 0;
	}
	.index li {
		line-height: 34px;
	}
	@media (prefers-reduced-motion: no-preference) {
		.index li {
			animation: fade-rise 600ms var(--ease-out) both;
			animation-delay: calc(500ms + var(--i, 0) * 70ms);
		}
	}
	.index a {
		display: inline-flex;
		align-items: baseline;
		gap: 0.55em;
		font-size: 20px;
		font-weight: 500;
		color: var(--ink);
	}
	.index .num {
		color: var(--accent-text);
	}
	.index .label {
		display: inline-block;
		transition: transform 200ms var(--ease-out);
	}
	.index a:hover .label {
		transform: translateX(6px);
	}

	.about {
		grid-column: 4 / 9;
		display: flex;
		flex-direction: column;
		align-items: flex-start;
	}
	.about-copy {
		margin: 12px 0 0;
		font-size: clamp(22px, 2.4vw, 34px);
		font-weight: 500;
		line-height: 1.18;
		letter-spacing: -0.03em;
		color: var(--ink);
	}
	.buttons {
		margin-top: 28px;
		display: flex;
		flex-wrap: wrap;
		gap: 12px;
	}
	@media (prefers-reduced-motion: no-preference) {
		.about-copy {
			animation: fade-rise 600ms var(--ease-out) both;
			animation-delay: 450ms;
		}
		.buttons {
			animation: fade-rise 600ms var(--ease-out) both;
			animation-delay: 600ms;
		}
		@keyframes fade-rise {
			from {
				opacity: 0;
				transform: translateY(12px);
			}
			to {
				opacity: 1;
				transform: translateY(0);
			}
		}
	}

	.portrait {
		grid-column: 9 / 13;
	}
	.portrait-box {
		overflow: hidden;
		border: 1px solid var(--soft);
	}
	.portrait img {
		width: 100%;
		height: 300px;
		object-fit: cover;
		object-position: 62% 30%;
		transition: transform 600ms var(--ease-out);
	}
	.portrait:hover img {
		transform: scale(1.03);
	}
	@media (prefers-reduced-motion: no-preference) {
		.portrait-box {
			animation: portrait-wipe 1200ms var(--ease-out) both;
			animation-delay: 300ms;
		}
		@keyframes portrait-wipe {
			from {
				clip-path: inset(100% 0 0 0);
			}
			to {
				clip-path: inset(0 0 0 0);
			}
		}
	}
	.caption {
		display: block;
		margin-top: 12px;
	}

	/* ---------- Status row ---------- */
	.status {
		min-height: 84px;
	}
	.status-cell {
		grid-column: span 3;
		padding-top: 18px;
		display: flex;
		flex-direction: column;
		min-height: 84px;
	}
	.status-cell + .status-cell {
		border-left: 1px solid var(--soft);
		padding-left: 12px;
	}
	@media (prefers-reduced-motion: no-preference) {
		.status-cell {
			animation: fade-rise 600ms var(--ease-out) both;
			animation-delay: calc(700ms + var(--i, 0) * 80ms);
		}
	}
	.value {
		margin-top: 4px;
		font-size: 18px;
		font-weight: 500;
		color: var(--ink);
	}
	.dot {
		color: var(--accent-text);
		margin-right: 6px;
	}
	@media (prefers-reduced-motion: no-preference) {
		.dot {
			animation: pulse 2s ease-in-out infinite;
		}
		@keyframes pulse {
			0%,
			100% {
				opacity: 1;
			}
			50% {
				opacity: 0.35;
			}
		}
	}
	.download {
		color: var(--ink);
	}

	/* ---------- Tablet ---------- */
	@media (max-width: 1023px) {
		.scroll {
			display: none;
		}
		.index {
			grid-column: 1 / 5;
		}
		.about {
			grid-column: 5 / 13;
		}
		.portrait {
			grid-column: 1 / 13;
			margin-top: 32px;
		}
		.portrait img {
			height: 320px;
		}
	}

	/* ---------- Mobile ---------- */
	@media (max-width: 639px) {
		.index,
		.about,
		.portrait {
			grid-column: 1 / -1;
		}
		/* phone: lead with About + photo; the section index comes last */
		.about {
			order: 1;
		}
		.portrait {
			order: 2;
			margin-top: 28px;
		}
		.index {
			order: 3;
			margin-top: 36px;
		}
		.portrait img {
			height: 260px;
		}
		.status {
			display: grid;
			grid-template-columns: repeat(2, minmax(0, 1fr));
			column-gap: var(--gutter);
			row-gap: 16px;
			padding: 18px 0;
			min-height: 0;
		}
		.status-cell {
			grid-column: auto;
			padding-top: 0;
			min-height: 0;
		}
		.status-cell + .status-cell {
			border-left: 0;
			padding-left: 0;
		}
	}
	.out .word,
	.out .scroll-in,
	.out .index li,
	.out .about-copy,
	.out .buttons,
	.out .portrait-box,
	.out .status-cell {
		animation: none;
	}
</style>
