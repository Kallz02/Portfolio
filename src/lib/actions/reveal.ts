import type { Action } from 'svelte/action';

/**
 * Reveal an element when it scrolls into view. Pair with the `[data-reveal]` CSS in app.css.
 *
 *   <h2 use:reveal>…</h2>                      fade + rise
 *   <hr use:reveal={'line'} />                  rule draws left → right
 *   <div use:reveal={'grow'} style="--d:80ms">  bar grows left → right, delayed 80 ms
 *   <span class="mask"><span use:reveal={'rise'}>Title</span></span>
 *                                               text slides up out of a clipping mask
 *   <img use:reveal={'wipe'} />                 image uncovers bottom → top
 *   <span use:reveal={'pop'} />                 small mark scales in (diamonds, dots)
 *
 * Runs once per element: after it is revealed it stays visible.
 */
export type RevealKind = 'fade' | 'line' | 'grow' | 'rise' | 'wipe' | 'pop';

export const reveal: Action<HTMLElement, RevealKind | undefined> = (node, kind = 'fade') => {
	node.dataset.reveal = kind === 'fade' ? '' : kind;
	const io = new IntersectionObserver(
		(entries) => {
			for (const e of entries) {
				if (e.isIntersecting) {
					node.classList.add('is-in');
					io.disconnect();
				}
			}
		},
		{ rootMargin: '0px 0px -10% 0px', threshold: 0.05 }
	);
	io.observe(node);
	return { destroy: () => io.disconnect() };
};

/** True when the visitor asked for reduced motion. Safe to call during SSR (returns false). */
export const prefersReducedMotion = () =>
	typeof matchMedia !== 'undefined' && matchMedia('(prefers-reduced-motion: reduce)').matches;

/**
 * Hero-only depth: moves the element down by `speed` × scrollY while the hero is on screen,
 * so it scrolls away slower than the page. No-op with reduced motion.
 *
 *   <h1 use:parallax={0.18}>…</h1>
 */
export const parallax: Action<HTMLElement, number | undefined> = (node, speed = 0.15) => {
	if (prefersReducedMotion()) return;
	let frame = 0;
	const update = () => {
		frame = 0;
		const y = Math.min(window.scrollY, window.innerHeight * 1.5) * speed;
		node.style.transform = `translate3d(0, ${y.toFixed(1)}px, 0)`;
	};
	const onScroll = () => {
		if (!frame) frame = requestAnimationFrame(update);
	};
	update();
	window.addEventListener('scroll', onScroll, { passive: true });
	return {
		destroy() {
			window.removeEventListener('scroll', onScroll);
			cancelAnimationFrame(frame);
		}
	};
};
