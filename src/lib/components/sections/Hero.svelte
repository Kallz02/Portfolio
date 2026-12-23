<!--
	Hero — name, role, about + buttons, portrait and the status strip, all on the first ridge picture.
	The entrance (word rise, wipes, fades) is CSS keyframes and replays each time the hero returns.
-->
<script lang="ts">
	import { profile } from '#lib/data/profile.ts';

	const github = `https://github.com/${profile.github}`;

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
		<div class="grid12 intro">
			<h1>
				<span class="line"><span class="word" style="--d: 0ms">{profile.first}</span></span>
				<span class="line"><span class="word" style="--d: 120ms">{profile.last}</span></span>
			</h1>

			<p class="role">{profile.role} <span>{profile.place}</span></p>

			<div class="about">
				<p class="about-copy">{profile.about}</p>
				<div class="buttons">
					<a class="btn primary" href={'mailto:' + profile.email}>Email me →</a>
					<a class="btn secondary" href={github} target="_blank" rel="noreferrer">GitHub ↗</a>
				</div>
			</div>

			<div class="portrait">
				<img src={profile.photo} alt={profile.photoAlt} width="440" height="290" />
			</div>
		</div>

		<div class="status">
			{#each profile.status as s, i (s.label)}
				<div class="status-cell" style="--i: {i}">
					<span class="mono">{s.label}</span>
					<span class="value">
						{#if s.live}<span class="dot" aria-hidden="true"></span>{/if}{s.value}
					</span>
				</div>
			{/each}
			<div class="status-cell" style="--i: {profile.status.length}">
				<span class="mono">GitHub</span>
				<span class="value">
					<a class="github" href={github} target="_blank" rel="noreferrer">{profile.github} ↗</a>
				</span>
			</div>
		</div>
	</div>
</section>

<style>
	section {
		padding-bottom: 110px;
	}
	/* small labels sit on the darkest ridges here */
	:global(html.light) section {
		--gray: #444444;
	}

	/* ---------- Name, role, about, portrait ---------- */
	.intro {
		grid-template-rows: auto auto;
		align-items: start;
	}

	h1 {
		grid-column: 1 / 10;
		grid-row: 1;
		margin: 10px 0 0 -0.03em;
		font-size: clamp(120px, 17.5vw, 268px);
		font-weight: 700;
		letter-spacing: -0.06em;
		line-height: 0.88;
		white-space: nowrap;
		color: var(--ink);
	}

	.line {
		display: block;
		overflow: hidden;
		/* room for descenders (the y in Akshay) inside the clip, without changing line spacing */
		padding-bottom: 0.14em;
		margin-bottom: -0.14em;
		/* and for the first letter, which the tight tracking pulls out of the box */
		padding-left: 0.02em;
		margin-left: -0.02em;
	}

	.word {
		display: block;
	}

	.role {
		grid-column: 10 / 13;
		grid-row: 1;
		margin: 32px 0 0;
		font-size: clamp(22px, 2.1vw, 30px);
		font-weight: 500;
		line-height: 1.2;
		letter-spacing: -0.03em;
	}
	.role span {
		display: block;
		margin-top: 4px;
		font-size: 20px;
		letter-spacing: -0.02em;
	}

	.about {
		position: relative;
		grid-column: 1 / 7;
		grid-row: 2;
		margin-top: 56px;
	}
	/* Holds the mist back behind the text (dark theme only: --shade is clear in light). */
	.about::before {
		content: '';
		position: absolute;
		inset: -70px -90px -60px;
		z-index: -1;
		background: radial-gradient(closest-side, var(--shade) 45%, transparent);
	}
	.about-copy {
		margin: 0;
		font-size: clamp(20px, 2.1vw, 30px);
		font-weight: 500;
		line-height: 1.22;
		letter-spacing: -0.03em;
		color: var(--ink);
	}
	.buttons {
		margin-top: 28px;
		display: flex;
		flex-wrap: wrap;
		gap: 12px;
	}

	.portrait {
		grid-column: 9 / 13;
		grid-row: 1 / 3;
		align-self: end;
		overflow: hidden;
		border: 1px solid var(--soft);
	}
	.portrait img {
		width: 100%;
		aspect-ratio: 440 / 290;
		height: auto;
		object-fit: cover;
		object-position: 62% 30%;
		transition: transform 600ms var(--ease-out);
	}
	.portrait:hover img {
		transform: scale(1.03);
	}

	/* ---------- Status row ---------- */
	.status {
		display: grid;
		grid-template-columns: repeat(4, minmax(0, 1fr));
		column-gap: var(--gutter);
		margin-top: 40px;
		padding-top: 18px;
		border-top: 1px solid var(--soft);
	}
	.status-cell {
		display: flex;
		flex-direction: column;
		gap: 4px;
		min-height: 60px;
	}
	.status-cell + .status-cell {
		border-left: 1px solid var(--soft);
		padding-left: 12px;
	}
	.value {
		font-size: 17px;
		font-weight: 500;
		line-height: 1.35;
		color: var(--ink);
	}
	.dot {
		display: inline-block;
		width: 10px;
		height: 10px;
		margin-right: 10px;
		border-radius: 50%;
		background: var(--accent);
	}
	.github {
		text-decoration: underline;
		text-decoration-thickness: 1px;
		text-underline-offset: 5px;
	}
	.github:hover {
		text-decoration-thickness: 2px;
	}

	/* ---------- Entrance ---------- */
	@media (prefers-reduced-motion: no-preference) {
		.word {
			animation: rise 900ms var(--ease-out) both;
			animation-delay: var(--d, 0ms);
		}
		.role {
			animation: fade-rise 600ms var(--ease-out) both;
			animation-delay: 350ms;
		}
		.about-copy {
			animation: fade-rise 600ms var(--ease-out) both;
			animation-delay: 450ms;
		}
		.buttons {
			animation: fade-rise 600ms var(--ease-out) both;
			animation-delay: 600ms;
		}
		.portrait {
			animation: portrait-wipe 1200ms var(--ease-out) both;
			animation-delay: 300ms;
		}
		.status-cell {
			animation: fade-rise 600ms var(--ease-out) both;
			animation-delay: calc(700ms + var(--i, 0) * 80ms);
		}
		.dot {
			animation: pulse 2s ease-in-out infinite;
		}
		.out .word,
		.out .role,
		.out .about-copy,
		.out .buttons,
		.out .portrait,
		.out .status-cell {
			animation: none;
		}
	}
	@keyframes rise {
		from {
			transform: translateY(100%);
		}
	}
	@keyframes fade-rise {
		from {
			opacity: 0;
			transform: translateY(12px);
		}
	}
	@keyframes portrait-wipe {
		from {
			clip-path: inset(100% 0 0 0);
		}
		to {
			clip-path: inset(0 0 0 0);
		}
	}
	@keyframes pulse {
		50% {
			opacity: 0.35;
		}
	}

	/* ---------- Tablet: the name takes the width, about and portrait share the next row ---------- */
	@media (max-width: 1023px) {
		h1 {
			grid-column: 1 / -1;
			font-size: 25vw;
		}
		.role {
			grid-column: 1 / -1;
			grid-row: 2;
			margin-top: 28px;
		}
		.role span {
			display: inline;
			margin-left: 10px;
			font-size: inherit;
			color: var(--gray);
		}
		.about {
			grid-column: 1 / 8;
			grid-row: 3;
			margin-top: 28px;
		}
		.portrait {
			grid-column: 8 / 13;
			grid-row: 3;
			align-self: start;
			margin-top: 34px;
		}
		.status {
			grid-template-columns: repeat(2, minmax(0, 1fr));
			row-gap: 20px;
		}
		.status-cell:nth-child(3) {
			border-left: 0;
			padding-left: 0;
		}
	}

	/* ---------- Phone: one column, the status strip becomes a list ---------- */
	@media (max-width: 639px) {
		section {
			padding-bottom: 80px;
		}
		h1 {
			margin-top: 8px;
			font-size: 29vw;
		}
		.role {
			margin-top: 20px;
			font-size: 19px;
		}
		.role span {
			margin-left: 6px;
		}
		.about,
		.portrait {
			grid-column: 1 / -1;
		}
		.about {
			margin-top: 14px;
		}
		.about::before {
			inset: -70px -20px -40px;
		}
		.portrait {
			grid-row: 4;
			margin-top: 36px;
		}
		.status {
			grid-template-columns: 1fr;
			row-gap: 0;
			margin-top: 28px;
			padding-top: 0;
			border-top: 0;
		}
		.status-cell,
		.status-cell + .status-cell {
			flex-direction: row;
			align-items: baseline;
			gap: 0;
			min-height: 0;
			padding: 12px 0;
			border-left: 0;
			border-top: 1px solid var(--soft);
		}
		.status-cell .mono {
			flex: 0 0 76px;
		}
		.value {
			font-size: 16px;
		}
	}
</style>
