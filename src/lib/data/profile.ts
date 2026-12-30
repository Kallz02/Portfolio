/**
 * Who I am, how to reach me, and the page's section list.
 * Page copy lives in src/lib/data/ — one file per section; components never hard-code copy.
 */
import photo from '#lib/pics/IMG_4296.jpg';
import { githubUser } from './activity.ts';
import { icons } from './brands.ts';

const email = 'akshay@akshayk.dev';

export const profile = {
	first: 'Akshay',
	last: 'Kalathil',
	role: 'Software Engineer',
	place: 'Bengaluru',
	email,
	about:
		'Software engineer building apps and backend services with Rust, Go, TypeScript, Flutter, Java, Kotlin and Spring Boot — currently at Signify, Bengaluru.',
	photo,
	photoAlt: 'Akshay Kalathil',
	status: [
		{ label: 'Now', value: 'Asst. Application Software Engineer, Signify', live: true },
		{ label: 'Focus', value: 'Web · Mobile · APIs' },
		{
			label: 'Stack',
			value:
				'Rust\u00a0· Go\u00a0· TypeScript\u00a0· Flutter\u00a0· Java\u00a0· Kotlin\u00a0· Spring Boot'
		}
	],
	links: [
		{ label: 'Email', value: email, href: `mailto:${email}`, icon: icons.gmail },
		{
			label: 'LinkedIn',
			value: 'akshay-kalathil',
			href: 'https://www.linkedin.com/in/akshay-kalathil/',
			icon: icons.linkedin
		},
		{
			label: 'GitHub',
			value: githubUser,
			href: `https://github.com/${githubUser}`,
			icon: icons.github
		},
		{
			label: 'Instagram',
			value: '_akshay_0_o_k',
			href: 'https://www.instagram.com/_akshay_0_o_k/',
			icon: icons.instagram
		},
		{
			label: 'Writing',
			value: 'blog.akshayk.dev',
			href: 'https://blog.akshayk.dev/',
			icon: icons.rss
		}
	],
	github: githubUser
};

/** Page sections in order. `id` is the element id and the URL hash. */
export const sections = [
	{ id: 'capabilities', num: '01', label: 'Capabilities' },
	{ id: 'projects', num: '02', label: 'Projects' },
	{ id: 'timeline', num: '03', label: 'Timeline' },
	{ id: 'activity', num: '04', label: 'Activity' },
	{ id: 'contact', num: '05', label: 'Contact' }
] as const;

export type Section = (typeof sections)[number];
export type SectionId = Section['id'];

export const sectionById = (id: SectionId): Section => sections.find((s) => s.id === id)!;
