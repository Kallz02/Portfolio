import { loadActivity } from '#lib/github.ts';
import type { PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ fetch }) => ({ activity: await loadActivity(fetch) });
