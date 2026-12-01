import { prefersReducedMotion } from '#lib/motion.ts';

/** Scroll to the element with `id` and show `#id` in the URL without adding a history entry. */
export function scrollToId(id: string) {
	document
		.getElementById(id)
		?.scrollIntoView({ behavior: prefersReducedMotion() ? 'auto' : 'smooth' });
	history.replaceState(history.state, '', `#${id}`);
}
