<!--
	05 — Contact. Big "Write me." on the last ridge picture, the email with a copy button, and all links.
-->
<script lang="ts">
	import { reveal } from '#lib/actions/reveal.ts';
	import { profile, sectionById } from '#lib/data/profile.ts';

	const section = sectionById('contact');

	// "Write me." split into per-character reveal steps, grouped per word so a word never breaks mid-way.
	const words: { c: string; i: number }[][] = [];
	{
		let i = 0;
		for (const word of 'Write me.'.split(' ')) {
			words.push([...word].map((c) => ({ c, i: i++ })));
			i += 1; // the space between words keeps its place in the stagger
		}
	}

	let copied = $state(false);
	let timer: ReturnType<typeof setTimeout> | undefined;

	async function copyEmail() {
		try {
			await navigator.clipboard.writeText(profile.email);
			copied = true;
			clearTimeout(timer);
			timer = setTimeout(() => (copied = false), 1500);
		} catch {
			// clipboard can be blocked (insecure context or permission); leave the button unchanged
		}
	}
</script>

<section id={section.id}>
	<div class="wrap">
		<div class="inner">
			<span class="mono label">{section.num} — {section.label}</span>

			<h2 aria-label="Write me.">
				{#each words as chars, w (w)}
					<span class="word">
						{#each chars as { c, i } (i)}
							<span class="mask" aria-hidden="true">
								<span use:reveal={'rise'} style="--d: {i * 35}ms">{c}</span>
							</span>
						{/each}
					</span>
				{/each}
			</h2>

			<span class="glyph-wrap" aria-hidden="true" use:reveal={'pop'} style="--d: 400ms">
				<span class="glyph">↗</span>
			</span>

			<div class="emailrow" use:reveal style="--d: 200ms">
				<a class="email" href={'mailto:' + profile.email}>{profile.email}</a>
				<button type="button" class="copy" onclick={copyEmail}>
					{copied ? 'Copied' : 'Copy'}
				</button>
			</div>

			<ul class="links">
				{#each profile.links as link, i (link.label)}
					<li use:reveal style="--d: {300 + i * 70}ms">
						<a
							href={link.href}
							aria-label="{link.label}: {link.value}"
							target={link.href.startsWith('mailto:') ? undefined : '_blank'}
							rel={link.href.startsWith('mailto:') ? undefined : 'noreferrer'}
						>
							<svg viewBox="0 0 24 24" aria-hidden="true" style="fill: {link.icon.colour}">
								<path d={link.icon.path} />
							</svg>
							{link.value}
						</a>
					</li>
				{/each}
			</ul>
		</div>
	</div>
</section>

<style>
	.inner {
		position: relative;
		padding-top: 30px;
		padding-bottom: 40px;
	}

	.label {
		display: inline-block;
		color: var(--ink);
	}

	h2 {
		margin: 24px 0 0 -0.02em;
		display: flex;
		flex-wrap: wrap;
		align-items: baseline;
		font-size: clamp(120px, 17.5vw, 268px);
		font-weight: 700;
		letter-spacing: -0.06em;
		line-height: 0.88;
		color: var(--ink);
	}
	.word {
		display: inline-flex;
	}
	.word + .word {
		margin-left: 0.2em;
	}

	.glyph-wrap {
		position: absolute;
		top: 64px;
		right: 0;
		display: block;
	}
	.glyph {
		display: block;
		font-size: clamp(130px, 14vw, 220px);
		line-height: 1;
		font-weight: 300;
		color: var(--ink);
		transform-origin: 60% 60%;
		transition: transform 300ms var(--ease-out);
	}
	.inner:has(.email:hover) .glyph {
		transform: rotate(45deg);
	}

	.emailrow {
		margin-top: 64px;
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 16px 20px;
	}

	.email {
		font-size: clamp(24px, 3.1vw, 44px);
		font-weight: 500;
		letter-spacing: -0.03em;
		color: var(--ink);
		text-decoration: underline;
		text-decoration-thickness: 2px;
		text-underline-offset: 8px;
	}

	.copy {
		font-family: var(--font-mono);
		font-size: 11px;
		letter-spacing: 0.06em;
		text-transform: uppercase;
		padding: 8px 10px;
		background: transparent;
		border: 1px solid var(--ink);
		color: var(--ink);
		cursor: pointer;
		transition:
			background-color 150ms,
			color 150ms;
	}
	.copy:hover {
		background: var(--ink);
		color: var(--bg);
	}

	/* the gap above the links leaves the mountains in view */
	.links {
		margin: clamp(150px, 17vw, 260px) 0 0;
		padding: 0;
		list-style: none;
		display: flex;
		flex-wrap: wrap;
		gap: 10px;
	}
	.links a {
		display: flex;
		align-items: center;
		gap: 10px;
		padding: 12px 15px;
		font-size: 15px;
		font-weight: 500;
		background: var(--paper);
		border: 1px solid var(--soft);
		border-radius: 12px;
		transition: border-color 200ms;
	}
	.links a:hover {
		border-color: var(--ink);
	}
	.links svg {
		width: 18px;
		height: 18px;
		flex: none;
	}

	@media (max-width: 1023px) {
		h2 {
			font-size: 20vw;
		}
		.glyph-wrap {
			top: 48px;
		}
		.glyph {
			font-size: 15vw;
		}
		.emailrow {
			margin-top: 48px;
		}
	}

	@media (max-width: 639px) {
		h2 {
			font-size: 29vw;
		}
		/* "Write me." breaks into two lines; the arrow sits beside the second */
		.word + .word {
			margin-left: 0;
		}
		.glyph-wrap {
			top: calc(72px + 0.95 * 29vw);
		}
		.glyph {
			font-size: 24vw;
		}
		.emailrow {
			margin-top: 36px;
		}
	}
</style>
