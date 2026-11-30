/**
 * GET /api/github — live Activity data for the page (Cloudflare Pages Function).
 * Same loader as the build; the response is cached at the edge for an hour so GitHub is hit
 * at most once an hour per data centre. Optional secret GITHUB_TOKEN raises the API limit.
 */
import { loadActivity } from '../../src/lib/server/github.ts';

type Ctx = {
	request: Request;
	env: { GITHUB_TOKEN?: string };
	waitUntil(p: Promise<unknown>): void;
};

const TTL = 3600;

export async function onRequestGet({ request, env, waitUntil }: Ctx): Promise<Response> {
	const cache = (caches as unknown as { default: Cache }).default;
	const key = new Request(new URL('/api/github', request.url).toString());
	const hit = await cache.match(key);
	if (hit) return hit;

	const data = await loadActivity(fetch, env.GITHUB_TOKEN);
	const res = new Response(JSON.stringify(data), {
		headers: {
			'content-type': 'application/json; charset=utf-8',
			'cache-control': `public, max-age=${TTL}`
		}
	});
	// Only cache real data; a fallback response should be retried on the next request.
	if (data.source === 'github') waitUntil(cache.put(key, res.clone()));
	return res;
}
