/** Capabilities: the tool wall, grouped. */

export const stack: { group: string; tools: string[] }[] = [
	{
		group: 'Frontend',
		tools: ['TypeScript', 'React', 'Next.js', 'SvelteKit', 'Tailwind CSS', 'Angular']
	},
	{
		group: 'Backend',
		tools: ['Spring Boot', 'Node.js', 'Django', 'Postgres', 'MySQL', 'MongoDB', 'Servlet', 'JSP']
	},
	{
		group: 'Mobile & desktop',
		tools: [
			'Kotlin',
			'Swift',
			'Flutter',
			'React Native',
			'Expo',
			'Tauri',
			'Jetpack Compose',
			'Java',
			'Android Studio',
			'XML'
		]
	},
	{
		group: 'Languages',
		tools: [
			'Rust',
			'Go',
			'Dart',
			'Python',
			'JavaScript',
			'Java',
			'WebAssembly',
			'C/C++',
			'Bash',
			'Markdown'
		]
	},
	{ group: 'Machine learning', tools: ['Python', 'scikit-learn', 'NumPy', 'Pandas'] },
	{
		group: 'Infra & tools',
		tools: [
			'Linux',
			'Jenkins',
			'Docker',
			'Kubernetes',
			'AWS',
			'Azure',
			'Cloudflare',
			'Git & GitHub',
			'GitHub Actions',
			'Scrapy'
		]
	}
];

/** Tools used daily — shown bright; the rest are gray. From the current Signify role's LinkedIn tags and the main tools of Neutrafi, Syncter and ScroSync. */
export const dailyTools = new Set([
	'Java',
	'Kotlin',
	'Swift',
	'Flutter',
	'Spring Boot',
	'Jenkins',
	'Linux',
	'TypeScript',
	'React',
	'React Native',
	'Tauri',
	'Rust',
	'Go',
	'Dart',
	'Git & GitHub'
]);
