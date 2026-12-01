import type { Action } from 'svelte/action';
import { prefersReducedMotion } from '#lib/motion.ts';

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
