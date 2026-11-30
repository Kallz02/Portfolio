import type { Action } from 'svelte/action';

/**
 * Reveal an element when it scrolls into view. Pair with the `[data-reveal]` CSS in app.css.
 *
 *   <h2 use:reveal>…</h2>                      fade + rise
 *   <hr use:reveal={'line'} />                  rule draws left → right
 *   <div use:reveal={'grow'} style="--d:80ms">  bar grows left → right, delayed 80 ms
 *
 * Runs once per element: after it is revealed it stays visible.
 */
export const reveal: Action<HTMLElement, 'fade' | 'line' | 'grow' | undefined> = (
	node,
	kind = 'fade'
) => {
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
