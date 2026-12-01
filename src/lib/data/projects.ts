/**
 * Projects: the case tabs, and which tools link to which project (Capabilities → Projects).
 * Lines marked `SAMPLE` are placeholder copy waiting for real content (design open item H).
 */
import instaReact from '#lib/pics/instaReact-min.png';
import instang from '#lib/pics/instang-min.png';
import instadroid from '#lib/pics/instadroid-min.webp';
import websock from '#lib/pics/websock-min.webp';
import archShot from '#lib/pics/arch.webp';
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
	/** InstafakeDetect only: architecture diagram + client screenshots. Other projects show `thumb` large. */
	arch?: {
		clients: { name: string; note: string; img: string; href: string }[];
		api: { name: string; note: string };
		model: { name: string; note: string };
	};
};

export const projects: Project[] = [
	{
		id: 'instafake',
		name: 'InstafakeDetect',
		sector: 'ML · Side project',
		role: 'Solo — model, API and clients',
		when: 'Side project',
		thumb: instaReact,
		overview:
			'A machine-learning API that flags fake Instagram accounts, with three clients built on top of it: React, Angular and an Android app.',
		did: [
			'Trained a classifier on public account features',
			'Served predictions through a REST API',
			'Built the React and Angular web clients',
			'Built the InstaDroid Android client'
		],
		tools: [
			'Python',
			'scikit-learn',
			'React',
			'Angular',
			'Kotlin',
			'Jetpack Compose',
			'Java',
			'Docker'
		],
		links: [
			{
				label: 'View on GitHub',
				href: 'https://github.com/Kallz02/InstaFakeDetectAPI',
				primary: true
			},
			{ label: 'Live demo', href: 'https://instareact.akshayk.dev/' },
			{ label: 'Angular client code', href: 'https://github.com/Kallz02/InstaAng' },
			{ label: 'Android client code', href: 'https://github.com/Kallz02/InstaDroid' }
		],
		arch: {
			clients: [
				{
					name: 'React client',
					note: 'instareact.akshayk.dev',
					img: instaReact,
					href: 'https://instareact.akshayk.dev/'
				},
				{
					name: 'Angular client',
					note: 'instang.akshayk.dev',
					img: instang,
					href: 'https://instang.akshayk.dev/'
				},
				{
					name: 'Android client',
					note: 'InstaDroid · demo video',
					img: instadroid,
					href: 'https://drive.google.com/file/d/1dg4ygBhyaDIAOZvBG0EKrM7pxbre2ZML/view?usp=sharing'
				}
			],
			api: { name: 'InstafakeDetect API', note: 'REST · predictions' },
			model: { name: 'ML model', note: 'scikit-learn classifier' }
		}
	},
	{
		id: 'wsball',
		name: 'WS Ball Game',
		sector: 'Realtime · Side project',
		role: 'Solo',
		when: 'Side project',
		thumb: websock,
		overview:
			'A small multiplayer game where players share one board in real time over WebSockets.', // SAMPLE
		did: [
			'Game loop and board state on a Node.js server', // SAMPLE
			'Real-time sync between players over WebSockets', // SAMPLE
			'Deployed with a public live build' // SAMPLE
		],
		tools: ['Node.js', 'JavaScript', 'WebSockets'],
		links: [
			{ label: 'Play live', href: 'https://wsbg.akshayk.dev/', primary: true },
			{ label: 'GitHub', href: 'https://github.com/Kallz02' }
		]
	},
	{
		id: 'arch',
		name: 'arch_setup.sh',
		sector: 'Tooling · Side project',
		role: 'Solo',
		when: 'Side project',
		thumb: archShot,
		overview: 'A script that sets up my Arch Linux dev environment from a fresh install.',
		did: [
			'Installs and configures my day-to-day dev tools', // SAMPLE
			'One command from a fresh Arch install to a working setup' // SAMPLE
		],
		tools: ['Linux', 'Bash'],
		links: [{ label: 'View on GitHub', href: 'https://github.com/Kallz02/arch', primary: true }]
	},
	{
		id: 'portfolio',
		name: 'This portfolio',
		sector: 'Web · Side project',
		role: 'Solo — design and build',
		when: '2026',
		thumb: portShot,
		overview:
			'This site: a Swiss-grid portfolio built with SvelteKit and Svelte 5, prerendered and deployed as static files.',
		did: [
			'Designed on a 12-column grid with an OLED dark theme',
			'Built with SvelteKit, Svelte 5 runes and Tailwind CSS 4',
			'GitHub activity loaded live in the browser, no token'
		],
		tools: ['SvelteKit', 'TypeScript', 'JavaScript', 'Git & GitHub'],
		links: [
			{ label: 'View on GitHub', href: 'https://github.com/Kallz02/Portfolio/', primary: true },
			{ label: 'akshayk.dev', href: 'https://akshayk.dev/' }
		]
	}
];

/** Index of the project the Projects section opens with. */
export const defaultProject = projects.findIndex((p) => p.id === 'instafake');

/**
 * Tool → indexes into `projects` that use it, most relevant first (the first one opens on click).
 * Derived from `projects[].tools`; `toolOrder` lets a tool prefer a project. SAMPLE mapping.
 */
const toolOrder: Record<string, string[]> = {
	Python: ['instafake']
};
export const toolProjects: Record<string, number[]> = {};
for (const { tools } of stack) {
	for (const tool of tools) {
		const hits = projects.flatMap((p, i) => (p.tools.includes(tool) ? [i] : []));
		const pref = toolOrder[tool];
		if (pref) hits.sort((a, b) => pref.indexOf(projects[a].id) - pref.indexOf(projects[b].id));
		if (hits.length) toolProjects[tool] = hits;
	}
}
