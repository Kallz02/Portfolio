/**
 * Who I am, how to reach me, and the page's section list.
 * Page copy lives in src/lib/data/ — one file per section; components never hard-code copy.
 */
import photo from '#lib/pics/IMG_4296.jpg';
import { githubUser } from './activity.ts';

const email = 'akshay@akshayk.dev';

export const profile = {
	first: 'Akshay',
	last: 'Kalathil',
	role: 'Full-stack developer',
	roleNote: 'Web, mobile, APIs',
	email,
	about:
		'Software engineer building mobile apps and backend services with Java, Kotlin and Spring Boot — currently at Signify, Bengaluru.',
	photo,
	photoAlt: 'Akshay Kalathil',
	resume: 'https://drive.google.com/file/d/132yDbr5WAJNLiVacQvRx0S4rXtEm4z2Z/view?usp=share_link',
	status: [
		{ label: 'Now', value: 'Asst. Application Software Engineer, Signify', live: true },
		{ label: 'Focus', value: 'Web · Mobile · APIs' },
		{ label: 'Stack', value: 'Java · Kotlin · Spring Boot' }
	],
	links: [
		{ label: 'Email', value: email, href: `mailto:${email}` },
		{
			label: 'LinkedIn',
			value: 'akshay-kalathil ↗',
			href: 'https://www.linkedin.com/in/akshay-kalathil/'
		},
		{ label: 'GitHub', value: `${githubUser} ↗`, href: `https://github.com/${githubUser}` },
		{
			label: 'Instagram',
			value: '_akshay_0_o_k ↗',
			href: 'https://www.instagram.com/_akshay_0_o_k/'
		},
		{ label: 'Writing', value: 'blog.akshayk.dev ↗', href: 'https://blog.akshayk.dev/' }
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
