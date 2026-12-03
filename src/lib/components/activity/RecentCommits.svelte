<!--
	Latest commits, one row each: date, repo, message. Below 1024 px the message moves under the
	date and repo.
-->
<script lang="ts">
	import { reveal } from '#lib/actions/reveal.ts';
	import type { Activity } from '#lib/data/activity.ts';

	let { commits }: { commits: Activity['recent'] } = $props();

	const formatDate = (date: string) =>
		new Date(`${date}T00:00:00Z`).toLocaleDateString('en-GB', {
			day: '2-digit',
			month: 'short',
			year: 'numeric',
			timeZone: 'UTC'
		});
</script>

{#each commits as commit, i (commit.sha)}
	<a
		class="commit"
		href={commit.url}
		target="_blank"
		rel="noreferrer"
		use:reveal
		style="--d: {i * 60}ms"
	>
		<span class="date mono">{formatDate(commit.date)}</span>
		<span class="repo">{commit.repo}</span>
		<span class="msg">{commit.message}</span>
		<span class="kind mono accent">Commit</span>
	</a>
{/each}

<style>
	.commit {
		display: grid;
		grid-template-columns: 120px 220px 1fr 80px;
		align-items: center;
		gap: 16px;
		min-height: 54px;
		padding: 8px 10px;
		border-top: 1px solid var(--soft);
		transition: background-color 200ms;
	}
	.commit:first-child {
		border-top-color: var(--ink);
	}
	.commit:hover {
		background: var(--paper);
	}
	.commit:hover .msg {
		color: var(--accent-text);
	}
	.date {
		font-size: 11px;
	}
	.repo {
		font-size: 16px;
		font-weight: 700;
		white-space: nowrap;
		overflow: hidden;
		text-overflow: ellipsis;
	}
	.msg {
		font-size: 16px;
		color: var(--ink);
		white-space: nowrap;
		overflow: hidden;
		text-overflow: ellipsis;
		transition: color 200ms;
	}
	.kind {
		text-align: right;
	}

	@media (max-width: 1023px) {
		.commit {
			grid-template-columns: auto 1fr;
			row-gap: 4px;
			padding: 10px 0;
		}
		.date {
			grid-column: 1;
		}
		.repo {
			grid-column: 2;
			text-align: right;
		}
		.msg {
			grid-column: 1 / -1;
			white-space: normal;
		}
		.kind {
			display: none;
		}
	}
</style>
