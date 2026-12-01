<!-- Page footer: copyright and a link back to the top. -->
<script lang="ts">
	import { profile } from '#lib/data/profile.ts';

	const year = new Date().getFullYear();
</script>

<footer>
	<div class="wrap">
		<div class="grid12 footer-row">
			<span class="copyright">© {year} {profile.first} {profile.last}</span>
			<a class="totop draw" href="#top">Back to top ↑</a>
		</div>
	</div>
</footer>

<style>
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
		grid-column: 1 / 7;
		color: var(--band-ink);
	}
	.totop {
		grid-column: 7 / 13;
		justify-self: end;
		color: var(--band-ink);
	}

	@media (max-width: 639px) {
		.footer-row {
			padding: 16px 0;
		}
	}
</style>
