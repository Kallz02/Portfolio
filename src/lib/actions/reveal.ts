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
 * Plays every time: an element resets once it has fully left the screen and animates again when
 * it comes back, from whichever side it re-enters (`data-from="top"` when scrolling up).
 */
export type RevealKind = 'fade' | 'line' | 'grow' | 'rise' | 'wipe' | 'pop';

// Two observers shared by every revealed element: one shows (10 % bottom margin, so things animate
// just after they peek in), one hides only once an element is completely off screen.
// A 'rise' element sits translated inside its .mask, so the mask is what gets observed. A 'wipe'
// element starts fully clipped, which counts as not visible, so its parent is observed instead.
const owner = new WeakMap<Element, HTMLElement>();
let showIO: IntersectionObserver | undefined;
let hideIO: IntersectionObserver | undefined;

function observers(): IntersectionObserver[] {
	showIO ??= new IntersectionObserver(
		(entries) => {
			for (const e of entries) if (e.isIntersecting) owner.get(e.target)?.classList.add('is-in');
		},
		{ rootMargin: '0px 0px -10% 0px', threshold: 0.05 }
	);
	hideIO ??= new IntersectionObserver((entries) => {
		for (const e of entries) {
			const el = owner.get(e.target);
			if (!el || e.isIntersecting) continue;
			el.classList.remove('is-in');
			el.dataset.from = e.boundingClientRect.bottom <= 0 ? 'top' : 'bottom';
		}
	});
	return [showIO, hideIO];
}

export const reveal: Action<HTMLElement, RevealKind | undefined> = (node, kind = 'fade') => {
	node.dataset.reveal = kind === 'fade' ? '' : kind;
	const target =
		(kind === 'rise' || kind === 'wipe') && node.parentElement ? node.parentElement : node;
	owner.set(target, node);
	const ios = observers();
	for (const io of ios) io.observe(target);
	return {
		destroy() {
			for (const io of ios) io.unobserve(target);
			owner.delete(target);
		}
	};
};
