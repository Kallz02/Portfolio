import { defaultProject, toolProjects } from '#lib/data/site.ts';
import { prefersReducedMotion } from '#lib/actions/reveal.ts';

/**
 * Shared state between Capabilities and Projects.
 *   active — index into `projects` of the open case
 *   filter — tool name from Capabilities, or null; matching projects stay lit, others dim
 */
export const projectView = $state({ active: defaultProject, filter: null as string | null });

/** Projects matching the current filter (all indexes when no filter). */
export function matches(): number[] {
	return projectView.filter ? (toolProjects[projectView.filter] ?? []) : [];
}

/** Capabilities click: filter by `tool`, open its most relevant project, scroll to Projects. */
export function openTool(tool: string) {
	const hits = toolProjects[tool];
	if (!hits?.length) return;
	projectView.filter = tool;
	projectView.active = hits[0];
	const el = document.getElementById('projects');
	el?.scrollIntoView({ behavior: prefersReducedMotion() ? 'auto' : 'smooth', block: 'start' });
	history.replaceState(history.state, '', '#projects');
}

/** Move to the next / previous matching project (wraps). No-op without a filter. */
export function stepMatch(dir: 1 | -1) {
	const m = matches();
	if (!m.length) return;
	const i = m.indexOf(projectView.active);
	projectView.active = m[(i + dir + m.length) % m.length];
}

export function clearFilter() {
	projectView.filter = null;
}
