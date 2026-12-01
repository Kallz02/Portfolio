/** Capabilities: the tool wall, grouped. */

export const stack: { group: string; tools: string[] }[] = [
	{ group: 'Frontend', tools: ['Next.js', 'React', 'TypeScript', 'SvelteKit', 'Angular'] },
	{
		group: 'Backend',
		tools: ['Spring Boot', 'Node.js', 'Django', 'Postgres', 'MySQL', 'MongoDB', 'Servlet', 'JSP']
	},
	{
		group: 'Mobile',
		tools: ['Kotlin', 'Swift', 'Flutter', 'Jetpack Compose', 'Java', 'Android Studio', 'XML']
	},
	{
		group: 'Languages',
		tools: ['Python', 'JavaScript', 'Java', 'C/C++', 'Bash', 'Markdown']
	},
	{ group: 'Machine learning', tools: ['Python', 'scikit-learn', 'NumPy', 'Pandas'] },
	{
		group: 'Infra & tools',
		tools: ['Linux', 'Jenkins', 'Docker', 'Kubernetes', 'AWS', 'Azure', 'Git & GitHub', 'Scrapy']
	}
];

/** Tools used daily — shown bright; the rest are gray. Taken from the current Signify role's LinkedIn tags. */
export const dailyTools = new Set([
	'Java',
	'Kotlin',
	'Swift',
	'Flutter',
	'Spring Boot',
	'Jenkins',
	'Linux'
]);
