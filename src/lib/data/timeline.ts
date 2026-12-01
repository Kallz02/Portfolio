/**
 * Timeline: work and education entries, and the milestones on the year strip.
 * Lines marked `SAMPLE` are placeholder copy waiting for real content (design open item H).
 * Date maths and formatting live in src/lib/utils/timeline.ts.
 */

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
			['Score', 'CGPA 8.05']
		],
		chips: [],
		points: ['Coursework and projects in CS', 'Built InstafakeDetect during the programme'], // SAMPLE
		link: { label: 'vit.ac.in', href: 'https://vit.ac.in' }
	},
	{
		org: 'Signify',
		title: 'Development Intern',
		kind: 'work',
		tag: 'Internship',
		start: '2024-07',
		end: '2025-06',
		logo: '/exp/signify.jpg',
		facts: [
			['Type', 'Internship'],
			['Location', 'Bengaluru · On-site']
		],
		chips: [],
		points: [],
		link: { label: 'signify.com', href: 'https://www.signify.com' }
	},
	{
		org: 'Signify',
		title: 'Assistant Application Software Engineer',
		kind: 'work',
		tag: 'Full-time',
		start: '2025-06',
		end: null,
		logo: '/exp/signify.jpg',
		facts: [
			['Type', 'Full-time'],
			['Location', 'Bengaluru · On-site']
		],
		chips: ['Java', 'Linux', 'Kotlin', 'Swift', 'Flutter', 'Jenkins', 'Spring Boot', 'Mobile apps'],
		points: [],
		link: { label: 'signify.com', href: 'https://www.signify.com' }
	}
];

/** Diamonds on the year strip. `at` is 'YYYY-MM'. */
export const milestones = [
	{ at: '2018-04', label: 'Class 10' },
	{ at: '2020-04', label: 'Class 12' },
	{ at: '2024-07', label: 'First job' },
	{ at: '2025-07', label: 'M.Tech' }
];

/** First and last year shown on the timeline axis (end is exclusive). */
export const axis = { start: 2017, end: Math.max(2027, new Date().getFullYear() + 1) };
