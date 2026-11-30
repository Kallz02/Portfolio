/**
 * All page content lives here. Components read from this file and never hard-code copy.
 * Lines marked `SAMPLE` are placeholder copy or data waiting for real content (design open item H).
 */
import photo from '#lib/pics/IMG_4296.jpg';
import fin from '#lib/pics/pro/fin2.webp';
import tune from '#lib/pics/pro/tune.webp';
import zeal from '#lib/pics/pro/zeal.webp';
import lej from '#lib/pics/pro/lej1.webp';
import instaReact from '#lib/pics/instaReact-min.png';
import instang from '#lib/pics/instang-min.png';
import instadroid from '#lib/pics/instadroid-min.webp';
import websock from '#lib/pics/websock-min.webp';
import archShot from '#lib/pics/arch.webp';
import portShot from '#lib/pics/port.webp';

// ---------------------------------------------------------------------------
// Profile
// ---------------------------------------------------------------------------

export const profile = {
	first: 'Akshay',
	last: 'Kalathil',
	role: 'Full-stack developer',
	roleNote: 'Web, mobile, APIs',
	email: 'akshay@akshayk.dev',
	about:
		'Full-stack developer building web and mobile products with Next.js, Django and Node.js — currently at Fintract Global.',
	photo,
	photoAlt: 'Akshay Kalathil',
	resume: 'https://drive.google.com/file/d/132yDbr5WAJNLiVacQvRx0S4rXtEm4z2Z/view?usp=share_link',
	status: [
		{ label: 'Now', value: 'SDE at Fintract Global', live: true },
		{ label: 'Focus', value: 'Web · Mobile · APIs' },
		{ label: 'Stack', value: 'Next.js · Django · Node.js' }
	],
	links: [
		{ label: 'Email', value: 'akshay@akshayk.dev', href: 'mailto:akshay@akshayk.dev' },
		{
			label: 'LinkedIn',
			value: 'akshay-kalathil ↗',
			href: 'https://www.linkedin.com/in/akshay-kalathil/'
		},
		{ label: 'GitHub', value: 'Kallz02 ↗', href: 'https://github.com/Kallz02' },
		{
			label: 'Instagram',
			value: '_akshay_0_o_k ↗',
			href: 'https://www.instagram.com/_akshay_0_o_k/'
		},
		{ label: 'Writing', value: 'blog.akshayk.dev ↗', href: 'https://blog.akshayk.dev/' }
	],
	github: 'Kallz02'
};

/** Page sections in order. `id` is the element id and the URL hash. */
export const sections = [
	{ id: 'capabilities', num: '01', label: 'Capabilities' },
	{ id: 'projects', num: '02', label: 'Projects' },
	{ id: 'timeline', num: '03', label: 'Timeline' },
	{ id: 'activity', num: '04', label: 'Activity' },
	{ id: 'contact', num: '05', label: 'Contact' }
] as const;

// ---------------------------------------------------------------------------
// Capabilities
// ---------------------------------------------------------------------------

export const stack: { group: string; tools: string[] }[] = [
	{ group: 'Frontend', tools: ['Next.js', 'React', 'TypeScript', 'SvelteKit', 'Angular'] },
	{
		group: 'Backend',
		tools: ['Node.js', 'Django', 'Postgres', 'MySQL', 'MongoDB', 'Servlet', 'JSP']
	},
	{ group: 'Mobile', tools: ['Kotlin', 'Jetpack Compose', 'Java', 'Android Studio', 'XML'] },
	{
		group: 'Languages',
		tools: ['Python', 'JavaScript', 'Java', 'C/C++', 'Bash', 'Markdown']
	},
	{ group: 'Machine learning', tools: ['Python', 'scikit-learn', 'NumPy', 'Pandas'] },
	{
		group: 'Infra & tools',
		tools: ['Docker', 'Kubernetes', 'AWS', 'Azure', 'Linux', 'Git & GitHub', 'Scrapy']
	}
];

/** Tools used daily — shown bright; the rest are gray. SAMPLE */
export const dailyTools = new Set([
	'Next.js',
	'TypeScript',
	'Node.js',
	'Django',
	'MongoDB',
	'Docker',
	'Linux',
	'Python'
]);

// ---------------------------------------------------------------------------
// Projects
// ---------------------------------------------------------------------------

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
		clients: { name: string; note: string; img: string; href?: string }[];
		api: { name: string; note: string };
		model: { name: string; note: string };
	};
};

export const projects: Project[] = [
	{
		id: 'fintract',
		name: 'Fintract Global',
		sector: 'Fintech',
		role: 'SDE, Tech team',
		when: 'May 2023 — Present',
		thumb: fin,
		overview:
			'Fintract Global builds open banking products that help businesses accelerate growth, strengthen their market and grow transaction volume.',
		did: [
			'Product screens and flows in Next.js', // SAMPLE
			'Django services and REST APIs', // SAMPLE
			'Data models and queries in MongoDB', // SAMPLE
			'Releases, fixes and performance work' // SAMPLE
		],
		tools: [
			'Next.js',
			'TypeScript',
			'Node.js',
			'Django',
			'MongoDB',
			'Docker',
			'Kubernetes',
			'AWS',
			'Python'
		],
		links: [
			{ label: 'fintractglobal.com', href: 'https://fintractglobal.com', primary: true },
			{ label: 'Open banking', href: 'https://fintractglobal.com/openBanking' }
		]
	},
	{
		id: 'tuning',
		name: 'Tuning Thoughts',
		sector: 'Health',
		role: 'Full-stack developer',
		when: '2023',
		thumb: tune,
		overview:
			'Website and content platform for an alternative-medicine practice: classes, products, testimonials and interviews.',
		did: [
			'Content-driven React front end', // SAMPLE
			'Node.js API for classes and products', // SAMPLE
			'Responsive layouts', // SAMPLE
			'Deployment and handover' // SAMPLE
		],
		tools: ['React', 'Node.js'],
		links: [{ label: 'tuning-thoughts.com', href: 'https://tuning-thoughts.com', primary: true }]
	},
	{
		id: 'zealyug',
		name: 'Zealyug',
		sector: 'Hiring',
		role: 'Frontend intern',
		when: 'May — Jun 2023',
		thumb: zeal,
		overview: 'A hiring platform that matches candidates to roles through skill-based profiles.', // SAMPLE
		did: [
			'React screens for the hiring flow', // SAMPLE
			'State management with Redux', // SAMPLE
			'API integration with the Node.js backend' // SAMPLE
		],
		tools: ['React', 'Node.js'],
		links: [{ label: 'zealyug.com', href: 'https://zealyug.com', primary: true }]
	},
	{
		id: 'lejhro',
		name: 'Lejhro',
		sector: 'Technology',
		role: 'Full-stack intern',
		when: 'May — Aug 2023',
		thumb: lej,
		overview: 'Technology consulting company; I worked on its website and backend features.', // SAMPLE
		did: [
			'Company website in Next.js', // SAMPLE
			'Node.js backend features', // SAMPLE
			'Shipped to production' // SAMPLE
		],
		tools: ['Next.js', 'TypeScript', 'Node.js', 'Postgres'],
		links: [{ label: 'lejhro.com', href: 'https://lejhro.com', primary: true }]
	},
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
			'GitHub activity pulled in at build time'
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
	Python: ['instafake', 'fintract'],
	React: ['tuning', 'zealyug', 'instafake']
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

// ---------------------------------------------------------------------------
// Timeline
// ---------------------------------------------------------------------------

export type Entry = {
	org: string;
	orgLong?: string;
	title: string;
	kind: 'work' | 'edu';
	tag: string;
	/** 'YYYY-MM'. `end` is the last month (inclusive); `null` = current. */
	start: string;
	end: string | null;
	logo: string;
	facts: [string, string][];
	chips: string[];
	points: string[];
	link?: { label: string; href: string };
};

/** Oldest first — this is the row order in the chart. */
export const timeline: Entry[] = [
	{
		org: 'Chrysalis High',
		orgLong: 'Chrysalis High, Whitefield',
		title: 'Class 10 (CBSE)',
		kind: 'edu',
		tag: 'Education',
		start: '2017-07',
		end: '2018-03',
		logo: '/exp/ch.png',
		facts: [
			['Board', 'CBSE'],
			['Score', '82.8%']
		],
		chips: [],
		points: []
	},
	{
		org: 'Delhi Public School',
		orgLong: 'Delhi Public School, Whitefield',
		title: 'Class 12 (CBSE) · PCMC',
		kind: 'edu',
		tag: 'Education',
		start: '2018-05',
		end: '2020-03',
		logo: '/exp/dps.png',
		facts: [
			['Board', 'CBSE'],
			['Stream', 'PCMC'],
			['Score', '88.4%']
		],
		chips: ['Physics', 'Chemistry', 'Maths', 'Computer Science'],
		points: []
	},
	{
		org: 'VIT Vellore',
		title: 'Integrated M.Tech, Computer Science',
		kind: 'edu',
		tag: 'Education',
		start: '2020-08',
		end: '2025-06',
		logo: '/exp/vit.jpg',
		facts: [
			['Degree', 'Integrated M.Tech'],
			['Branch', 'Computer Science & Engineering'],
			['Score', 'CGPA 7.35 (tentative)']
		],
		chips: [],
		points: ['Coursework and projects in CS', 'Built InstafakeDetect during the programme'], // SAMPLE
		link: { label: 'vit.ac.in', href: 'https://vit.ac.in' }
	},
	{
		org: 'Formi',
		title: 'Marketing intern',
		kind: 'work',
		tag: 'Internship',
		start: '2022-04',
		end: '2022-07',
		logo: '/exp/formi.png',
		facts: [
			['Team', 'Marketing'],
			['Type', 'Internship'],
			['Domain', 'Growth']
		],
		chips: ['Growth', 'Content'],
		points: ['Campaign and content work', 'Growth experiments'] // SAMPLE
	},
	{
		org: 'Zealyug',
		title: 'Frontend intern',
		kind: 'work',
		tag: 'Internship',
		start: '2023-05',
		end: '2023-06',
		logo: '/exp/zeal.jpeg',
		facts: [
			['Team', 'Frontend'],
			['Type', 'Internship'],
			['Domain', 'Hiring platform']
		],
		chips: ['React', 'Redux', 'Node.js', 'MongoDB'],
		points: ['React screens for the hiring flow', 'State management with Redux', 'API integration'], // SAMPLE
		link: { label: 'zealyug.com', href: 'https://zealyug.com' }
	},
	{
		org: 'Lejhro',
		title: 'Full-stack intern',
		kind: 'work',
		tag: 'Internship',
		start: '2023-05',
		end: '2023-08',
		logo: '/exp/lej.png',
		facts: [
			['Team', 'Engineering'],
			['Type', 'Internship'],
			['Domain', 'Technology consulting']
		],
		chips: ['Next.js', 'Node.js'],
		points: ['Company website in Next.js', 'Node.js backend features', 'Shipped to production'], // SAMPLE
		link: { label: 'lejhro.com', href: 'https://lejhro.com' }
	},
	{
		org: 'Fintract Global',
		title: 'SDE, Tech team',
		kind: 'work',
		tag: 'Full-time',
		start: '2023-05',
		end: null,
		logo: '/exp/fg.jpg',
		facts: [
			['Team', 'Tech team'],
			['Type', 'Full-time'],
			['Domain', 'Fintech · open banking']
		],
		chips: ['Next.js', 'Django', 'Node.js', 'MongoDB'],
		points: [
			'Product screens and flows in Next.js',
			'Django services and REST APIs',
			'Data models in MongoDB'
		], // SAMPLE
		link: { label: 'fintractglobal.com', href: 'https://fintractglobal.com' }
	}
];

/** Diamonds on the year strip. `at` is 'YYYY-MM'. */
export const milestones = [
	{ at: '2018-04', label: 'Class 10' },
	{ at: '2020-04', label: 'Class 12' },
	{ at: '2023-05', label: 'First job' },
	{ at: '2025-07', label: 'M.Tech' }
];

/** First and last year shown on the timeline axis (end is exclusive). */
export const axis = { start: 2017, end: Math.max(2027, new Date().getFullYear() + 1) };

/** 'YYYY-MM' (or null = today) → decimal year, e.g. '2023-05' → 2023.33. */
export function toYear(ym: string | null): number {
	const d = ym
		? { y: +ym.slice(0, 4), m: +ym.slice(5, 7) }
		: { y: new Date().getFullYear(), m: new Date().getMonth() + 1 };
	return d.y + (d.m - 1) / 12;
}

/** Bar position on the axis: [start, end) in decimal years. */
export function span(e: Entry): [number, number] {
	return [toYear(e.start), toYear(e.end) + 1 / 12];
}

const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

/** 'May 2023 — Present', 'May — Aug 2023', '2018 — 2020' (education shows years only). */
export function dateRange(e: Entry): string {
	const fmt = (ym: string) => `${MONTHS[+ym.slice(5, 7) - 1]} ${ym.slice(0, 4)}`;
	if (e.kind === 'edu') return `${e.start.slice(0, 4)} — ${(e.end ?? 'Present').slice(0, 4)}`;
	if (!e.end) return `${fmt(e.start)} — Present`;
	if (e.start.slice(0, 4) === e.end.slice(0, 4))
		return `${MONTHS[+e.start.slice(5, 7) - 1]} — ${fmt(e.end)}`;
	return `${fmt(e.start)} — ${fmt(e.end)}`;
}

/** '3 yrs 7 mos', '4 mos'. Counts both the start and end month. */
export function duration(e: Entry): string {
	const end = e.end ?? new Date().toISOString().slice(0, 7);
	const months =
		(+end.slice(0, 4) - +e.start.slice(0, 4)) * 12 + (+end.slice(5, 7) - +e.start.slice(5, 7)) + 1;
	const y = Math.floor(months / 12);
	const m = months % 12;
	return [y ? `${y} yr${y > 1 ? 's' : ''}` : '', m ? `${m} mo${m > 1 ? 's' : ''}` : '']
		.filter(Boolean)
		.join(' ');
}

// ---------------------------------------------------------------------------
// Activity — fallback used when the GitHub API is unavailable at build time
// ---------------------------------------------------------------------------

export type Activity = {
	source: 'github' | 'sample';
	/** 'YYYY-MM-DD' of the last heatmap cell (build day). */
	asOf: string;
	/** 53 weeks × 7 days, each 0–4 (heat level), oldest week first, Sunday first. */
	weeks: number[][];
	total: number;
	longestStreak: number;
	topLanguage: string;
	languages: { name: string; pct: number }[];
	recent: { sha: string; date: string; repo: string; message: string; url: string }[];
};

function sampleWeeks(): number[][] {
	let seed = 11;
	const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
	return Array.from({ length: 53 }, () =>
		Array.from({ length: 7 }, () => Math.min(4, Math.floor(rnd() * rnd() * 6)))
	);
}

export const sampleActivity: Activity = {
	source: 'sample',
	asOf: new Date().toISOString().slice(0, 10),
	weeks: sampleWeeks(),
	total: 1248,
	longestStreak: 23,
	topLanguage: 'TypeScript',
	languages: [
		{ name: 'TypeScript', pct: 38 },
		{ name: 'Python', pct: 24 },
		{ name: 'JavaScript', pct: 18 },
		{ name: 'Kotlin', pct: 12 },
		{ name: 'Other', pct: 8 }
	],
	recent: [
		{
			sha: 'fe8cbcb',
			date: '2026-11-29',
			repo: 'Kallz02/Portfolio',
			message: 'Upgrade to Tailwind CSS 4 and drop material-tailwind',
			url: 'https://github.com/Kallz02/Portfolio'
		},
		{
			sha: '7a233d6',
			date: '2026-11-29',
			repo: 'Kallz02/Portfolio',
			message: 'Remove blog and email backend, upgrade to Svelte 5 + SvelteKit 3',
			url: 'https://github.com/Kallz02/Portfolio'
		},
		{
			sha: 'ef67291',
			date: '2024-06-04',
			repo: 'Kallz02/Portfolio',
			message: 'Fix responsiveness and new post errors',
			url: 'https://github.com/Kallz02/Portfolio'
		},
		{
			sha: '7c16323',
			date: '2024-02-24',
			repo: 'Kallz02/Portfolio',
			message: 'Some changes',
			url: 'https://github.com/Kallz02/Portfolio'
		}
	]
};
