/** True when the visitor asked for reduced motion. Safe to call during SSR (returns false). */
export const prefersReducedMotion = () =>
	typeof matchMedia !== 'undefined' && matchMedia('(prefers-reduced-motion: reduce)').matches;

/**
 * A transition duration or delay in ms — or 0 when the visitor asked for reduced motion.
 *
 *   in:fly={{ y: 16, duration: ms(400), delay: ms(i * 60) }}
 */
export const ms = (value: number) => (prefersReducedMotion() ? 0 : value);
