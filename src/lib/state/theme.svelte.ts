/**
 * Light / dark theme, shared by every ThemeToggle.
 * OLED dark is the default; src/app.html applies a saved `light` choice before first paint.
 */
export const theme = $state({ light: false });

/** Pick up the theme app.html applied. Browser only: call it from an effect. */
export function syncTheme() {
	theme.light = document.documentElement.classList.contains('light');
}

export function toggleTheme() {
	theme.light = !theme.light;
	document.documentElement.classList.toggle('light', theme.light);
	try {
		localStorage.setItem('theme', theme.light ? 'light' : 'dark');
	} catch {
		// storage may be blocked; the class change still works for this session
	}
	document
		.querySelector('meta[name="theme-color"]')
		?.setAttribute('content', theme.light ? '#eeede7' : '#000000');
}
