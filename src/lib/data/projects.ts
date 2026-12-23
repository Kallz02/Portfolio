/**
 * Projects: the case tabs, and which tools link to which project (Capabilities → Projects).
 * Lines marked `SAMPLE` are placeholder copy waiting for real content (design open item H).
 */
import nfDesktop from '#lib/pics/neutrafi-desktop.webp';
import nfPhone from '#lib/pics/neutrafi-phone.webp';
import nfPlugin from '#lib/pics/neutrafi-plugin.webp';
import portShot from '#lib/pics/port.webp';
import { stack } from './stack.ts';

export type Project = {
	id: string;
	name: string;
	sector: string;
	role: string;
	when: string;
	thumb: string;
	overview: string;
	did: string[];
	/** Tools from `stack` (and a few extra) used in this project. Drives the Capabilities → Projects link. */
	tools: string[];
	links: { label: string; href: string; primary?: boolean }[];
	/** Neutrafi only: architecture diagram + client screenshots. Other projects show `thumb` large. */
	arch?: {
		clients: { name: string; note: string; img: string; href: string }[];
		hub: { name: string; note: string };
		base: { name: string; note: string };
	};
};

export const projects: Project[] = [
	{
		id: 'neutrafi',
		name: 'Neutrafi',
		sector: 'Audio · Open source',
		role: 'Solo — design and build',
		when: '2026 · Alpha',
		thumb: nfDesktop,
		overview:
			'An open-source, system-wide EQ with room and headphone correction for macOS, Windows and Linux. The phone app works as the measurement microphone. Now in alpha.',
		did: [
			'Audio core in Rust, desktop app in Tauri and React',
			'Room correction designed from a sine-sweep measurement',
			'Live system audio on macOS, Windows 11 and Linux',
			'The same correction inside a DAW as a CLAP, VST3 or AU plugin'
		],
		tools: ['Rust', 'TypeScript', 'React', 'Tauri', 'React Native', 'Swift', 'Kotlin'],
		links: [
			{ label: 'View on GitHub', href: 'https://github.com/neutrafi/neutrafi', primary: true },
			{ label: 'neutrafi.com', href: 'https://neutrafi.com/' },
			{ label: 'Docs', href: 'https://neutrafi.com/docs/guide/' }
		],
		arch: {
			clients: [
				{
					name: 'Desktop app',
					note: 'macOS · Windows · Linux',
					img: nfDesktop,
					href: 'https://neutrafi.com/'
				},
				{
					name: 'Phone app',
					note: 'Measurement mic',
					img: nfPhone,
					href: 'https://neutrafi.com/docs/guide/phone/'
				},
				{
					name: 'DAW plugin',
					note: 'CLAP · VST3 · AU',
					img: nfPlugin,
					href: 'https://neutrafi.com/docs/guide/plugin/'
				}
			],
			hub: { name: 'Correction Profile', note: 'EQ · room · headphones' },
			base: { name: 'Rust audio core', note: 'Core Audio · Windows 11 · PipeWire' }
		}
	},
	{
		id: 'portfolio',
		name: 'This portfolio',
		sector: 'Web · Side project',
		role: 'Solo — design and build',
		when: '2026',
		thumb: portShot,
		overview:
			'This site: a black and white portfolio on one long ridge landscape, built with SvelteKit and Svelte 5 and deployed as static files.',
		did: [
			'Designed on a 12-column grid with an OLED dark theme',
			'Built with SvelteKit, Svelte 5 runes and Tailwind CSS 4',
			'GitHub activity loaded live in the browser and refreshed every hour, no token'
		],
		tools: ['SvelteKit', 'TypeScript', 'JavaScript', 'Git & GitHub'],
		links: [
			{ label: 'View on GitHub', href: 'https://github.com/Kallz02/Portfolio/', primary: true },
			{ label: 'akshayk.dev', href: 'https://akshayk.dev/' }
		]
	}
];

/** Index of the project the Projects section opens with. */
export const defaultProject = projects.findIndex((p) => p.id === 'neutrafi');

/**
 * Tool → indexes into `projects` that use it, in `projects` order (the first one opens on click).
 * Derived from `projects[].tools`. SAMPLE mapping.
 */
export const toolProjects: Record<string, number[]> = {};
for (const { tools } of stack) {
	for (const tool of tools) {
		const hits = projects.flatMap((p, i) => (p.tools.includes(tool) ? [i] : []));
		if (hits.length) toolProjects[tool] = hits;
	}
}
