<script lang="ts">
	import { profile } from '#lib/data/site.ts';
	import { reveal } from '#lib/actions/reveal.ts';

	const year = new Date().getFullYear();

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

<section id="contact">
	<div class="wrap">
		<div class="inner">
			<span class="mono label">05 — Contact</span>

			<h2 use:reveal>Write me.</h2>

			<span class="glyph" aria-hidden="true">↗</span>

			<div class="grid12 emailrow">
				<div class="emailcell">
					<a class="email" href={'mailto:' + profile.email}>{profile.email}</a>
					<button type="button" class="copy" onclick={copyEmail}>
						{copied ? 'Copied' : 'Copy'}
					</button>
				</div>

				<ul class="links">
					{#each profile.links as link (link.label)}
						<li>
							<span class="link-label">{link.label}</span>
							<a
								class="link-value"
								href={link.href}
								target={link.href.startsWith('mailto:') ? undefined : '_blank'}
								rel={link.href.startsWith('mailto:') ? undefined : 'noreferrer'}
							>
								{link.value}
							</a>
						</li>
					{/each}
				</ul>
			</div>
		</div>
	</div>
</section>

<footer>
	<div class="wrap">
		<div class="grid12 footer-row">
			<span class="copyright">© {year} Akshay Kalathil</span>
			<span class="colophon">Set in Rethink Sans on a 12-column grid</span>
			<a class="totop" href="#top">Back to top ↑</a>
		</div>
	</div>
</footer>

<style>
	section {
		background: var(--accent);
		color: var(--on-accent);
		min-height: 620px;
	}

	.inner {
		position: relative;
		padding-top: 30px;
		padding-bottom: 80px;
	}

	.label {
		display: inline-block;
		color: var(--on-accent);
	}

	h2 {
		margin: 15px 0 0;
		font-size: clamp(72px, 18.6vw, 268px);
		font-weight: 700;
		letter-spacing: -0.06em;
		line-height: 0.84;
		color: var(--on-accent);
	}

	.glyph {
		position: absolute;
		top: 40px;
		right: 0;
		font-size: 220px;
		line-height: 1;
		font-weight: 300;
		color: var(--on-accent);
		transform-origin: 60% 60%;
		transition: transform 300ms var(--ease-out);
	}
	.inner:has(.email:hover) .glyph {
		transform: rotate(45deg);
	}

	.emailrow {
		margin-top: 64px;
		align-items: start;
	}

	.emailcell {
		grid-column: 1 / 10;
		display: flex;
		align-items: center;
		gap: 16px;
		flex-wrap: wrap;
	}

	.email {
		font-size: clamp(24px, 3.1vw, 44px);
		font-weight: 500;
		letter-spacing: -0.03em;
		text-decoration: underline;
		text-decoration-thickness: 2px;
		text-underline-offset: 6px;
		color: var(--on-accent);
	}

	.copy {
		font-family: var(--font-mono);
		font-size: 11px;
		letter-spacing: 0.06em;
		text-transform: uppercase;
		padding: 8px 10px;
		background: transparent;
		border: 1.5px solid var(--on-accent);
		color: var(--on-accent);
		cursor: pointer;
		transition:
			background-color 150ms,
			color 150ms;
	}
	.copy:hover {
		background: var(--on-accent);
		color: var(--accent);
	}

	.links {
		grid-column: 10 / 13;
		list-style: none;
		margin: 0;
		padding: 0;
		display: flex;
		flex-direction: column;
		gap: 30px;
	}
	.links li {
		display: flex;
		flex-direction: column;
		gap: 4px;
	}
	.link-label {
		font-size: 15px;
		opacity: 0.7;
	}
	.link-value {
		font-size: 15px;
		font-weight: 500;
		color: var(--on-accent);
		text-decoration: underline;
		text-decoration-thickness: 1px;
		text-underline-offset: 3px;
	}

	footer {
		background: var(--band);
		min-height: 72px;
		display: flex;
		align-items: center;
	}
	.footer-row {
		width: 100%;
		align-items: center;
		font-size: 13px;
	}
	.copyright {
		grid-column: 1 / 6;
		color: var(--band-ink);
	}
	.colophon {
		grid-column: 6 / 10;
		color: var(--gray);
	}
	.totop {
		grid-column: 10 / 13;
		justify-self: end;
		color: var(--band-ink);
		text-decoration: underline;
		text-decoration-thickness: 1px;
		text-underline-offset: 3px;
	}

	@media (max-width: 1023px) {
		.glyph {
			font-size: 140px;
		}
		.emailrow {
			margin-top: 48px;
		}
		.emailcell {
			grid-column: 1 / 8;
		}
		.links {
			grid-column: 8 / 13;
		}
	}

	@media (max-width: 639px) {
		.inner {
			padding-bottom: 56px;
		}
		.glyph {
			position: static;
			display: block;
			font-size: 96px;
			margin-top: 16px;
		}
		.emailrow {
			margin-top: 32px;
		}
		.emailcell {
			grid-column: 1 / -1;
		}
		.email {
			word-break: break-all;
		}
		.links {
			grid-column: 1 / -1;
			margin-top: 28px;
			gap: 20px;
		}
		.footer-row {
			row-gap: 6px;
			padding: 16px 0;
		}
		.copyright,
		.colophon,
		.totop {
			grid-column: 1 / -1;
			justify-self: start;
		}
	}
</style>
