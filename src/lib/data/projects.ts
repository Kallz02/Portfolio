/**
 * Projects: the case tabs, and which tools link to which project (Capabilities → Projects).
 * Lines marked `SAMPLE` are placeholder copy waiting for real content (design open item H).
 */
import nfDesktop from '#lib/pics/neutrafi-desktop.webp';
import nfPhone from '#lib/pics/neutrafi-phone.webp';
import nfPlugin from '#lib/pics/neutrafi-plugin.webp';
import portShot from '#lib/pics/port.webp';
import ssExtension from '#lib/pics/scrosync-extension.webp';
import ssPhone from '#lib/pics/scrosync-phone.webp';
import ssWeb from '#lib/pics/scrosync-web.webp';
import syDesktop from '#lib/pics/syncter-desktop.webp';
import syPhone from '#lib/pics/syncter-phone.webp';
import syWeb from '#lib/pics/syncter-web.webp';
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
	/** Architecture diagram + client screenshots (exactly three clients). Projects without it show `thumb` large. */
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
		tools: [
			'Rust',
			'TypeScript',
			'React',
			'Tauri',
			'React Native',
			'Expo',
			'Swift',
			'Kotlin',
			'Next.js',
			'Tailwind CSS',
			'Cloudflare',
			'GitHub Actions'
		],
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
		id: 'syncter',
		name: 'Syncter',
		sector: 'Backup · Open source',
		role: 'Solo — design and build',
		when: '2026 · Pre-release',
		thumb: syDesktop,
		overview:
			'End-to-end encrypted backup and folder sync for storage you already own: a folder, a NAS, Google Drive, OneDrive, Dropbox or any S3 bucket. Built on restic and rclone. Now in pre-release.',
		did: [
			'Backup engine in Go, shared by the apps and a command line',
			'One Flutter app for desktop, phone and web, with the engine as WebAssembly in the browser',
			'Files encrypted on the device; only what changed is uploaded',
			'Two-way folder sync with conflict review, and backups as a drive in the file manager'
		],
		tools: [
			'Flutter',
			'Dart',
			'Go',
			'WebAssembly',
			'TypeScript',
			'Next.js',
			'Tailwind CSS',
			'Docker',
			'Kubernetes',
			'Cloudflare',
			'GitHub Actions'
		],
		links: [
			{ label: 'View on GitHub', href: 'https://github.com/SyncterOrg/Syncter', primary: true },
			{ label: 'syncter.com', href: 'https://syncter.com/' },
			{ label: 'Docs', href: 'https://syncter.com/docs/guide/' }
		],
		arch: {
			clients: [
				{
					name: 'Desktop app',
					note: 'macOS · Windows · Linux',
					img: syDesktop,
					href: 'https://syncter.com/'
				},
				{
					name: 'Phone app',
					note: 'iOS · Android',
					img: syPhone,
					href: 'https://syncter.com/docs/guide/getting-started/'
				},
				{
					name: 'Web app',
					note: 'Cloud storage only',
					img: syWeb,
					href: 'https://syncter.com/docs/guide/set-up-a-backup/'
				}
			],
			hub: { name: 'Go engine', note: 'restic · rclone · encryption' },
			base: { name: 'Your storage', note: 'Folder · NAS · Drive · Dropbox · S3' }
		}
	},
	{
		id: 'scrosync',
		name: 'ScroSync',
		sector: 'Media · Open source',
		role: 'Solo — design and build',
		when: '2026',
		thumb: ssWeb,
		overview:
			'One watch history for every screen. ScroSync puts what you watch on streaming services, media servers and players in one library, and keeps the services you link in step.',
		did: [
			'One Expo app for iPhone, Android and web',
			'Browser extension that reads streaming services on the device, so sign-ins never leave it',
			'Spring Boot and Postgres server, hosted or self-hosted with Docker',
			'Two-way sync with Plex, Jellyfin, Trakt and more, with an end-to-end encrypted mode'
		],
		tools: [
			'TypeScript',
			'React',
			'React Native',
			'Expo',
			'Next.js',
			'Tailwind CSS',
			'Java',
			'Spring Boot',
			'Postgres',
			'Docker',
			'Cloudflare',
			'GitHub Actions'
		],
		links: [
			{ label: 'View on GitHub', href: 'https://github.com/ScroSync/ScroSync', primary: true },
			{ label: 'scrosync.com', href: 'https://scrosync.com/' },
			{ label: 'Docs', href: 'https://scrosync.com/docs' }
		],
		arch: {
			clients: [
				{
					name: 'Phone app',
					note: 'iPhone · Android',
					img: ssPhone,
					href: 'https://scrosync.com/docs/guide/connect-on-a-phone'
				},
				{
					name: 'Web app',
					note: 'Same library, any browser',
					img: ssWeb,
					href: 'https://scrosync.com/'
				},
				{
					name: 'Browser extension',
					note: 'Chrome · Firefox · Safari',
					img: ssExtension,
					href: 'https://scrosync.com/docs/guide/connect-on-a-computer'
				}
			],
			hub: { name: 'Sync server', note: 'Spring Boot · Postgres' },
			base: { name: 'Linked services', note: 'Plex · Jellyfin · Trakt · Stremio' }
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
		tools: ['SvelteKit', 'TypeScript', 'JavaScript', 'Tailwind CSS', 'Cloudflare', 'Git & GitHub'],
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
