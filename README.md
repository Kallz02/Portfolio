# akshayk.dev

Personal portfolio of Akshay Kalathil, built with **SvelteKit 3, Svelte 5 (runes) and TypeScript**,
prerendered to static files and deployed on Cloudflare Pages.

Live: https://akshayk.dev/ · Blog: https://blog.akshayk.dev/

## Commands

| Command           | What it does                     |
| ----------------- | -------------------------------- |
| `npm run dev`     | Dev server with hot reload       |
| `npm run build`   | Prerender the site into `build/` |
| `npm run preview` | Serve the built site locally     |
| `npm run check`   | Type-check (svelte-check)        |
| `npm run lint`    | Prettier + ESLint                |
| `npm run format`  | Format everything with Prettier  |

## Project structure

```
src/
  app.css               Design tokens (colours, grid, type), shared helpers (.wrap, .grid12, .btn,
                        .chip, .icon-btn), scroll-reveal styles
  app.html              Applies the saved theme before first paint
  routes/
    +page.svelte        The one page: Header, the six sections, Footer
    +page.server.ts     Loads GitHub activity at build time
    blog/, contact/     Redirects for old URLs
  lib/
    data/               ALL page copy — edit these to change content
      profile.ts          name, about, links, status strip, section list
      stack.ts            Capabilities tool wall
      projects.ts         project cases + which tools link to which project
      timeline.ts         work / education entries and milestones
      activity.ts         Activity data type and the sample fallback
      brands.ts           colours and icons of other brands (languages, contact links)
    components/
      layout/           Header, MobileMenu, ThemeToggle, Footer, Mark (AK logo),
                        Landscape (the ridge pictures behind the page)
      sections/         Hero, Capabilities, Projects, Timeline, Activity, Contact
      projects/         ProjectFilterBar, ProjectTabs, ProjectCase, ProjectArch
      timeline/         TimelineChart (desktop), TimelineScroller (mobile), TimelineDetail
      activity/         ContributionHeatmap, ActivityStats, LanguageBar, RecentCommits, ActivityRow
      SectionHead.svelte  numbered heading used by every section
    state/              Shared state: theme, project filter (Capabilities → Projects)
    actions/            use:reveal (scroll reveal), use:parallax (first ridge picture)
    utils/timeline.ts   Timeline axis maths and date formatting
    github.ts           GitHub stats loader (no token; cached in the browser for an hour)
    motion.ts           prefersReducedMotion() and ms() for reduced-motion-aware durations
    scroll.ts           scrollToId() for in-page navigation
```

Conventions:

- Components never hard-code copy; they read from `src/lib/data/`.
- Section numbers and titles come from `sections` in `profile.ts`.
- Every animation respects `prefers-reduced-motion` (`ms()` for Svelte transitions, `use:reveal`
  and CSS for the rest).
- Imports use the `#lib/...` alias with the file extension, e.g. `#lib/data/profile.ts`.

## Deploy

Cloudflare Pages project `akshayk-dev` (build `npm run build`, output `build`). Deploy the latest
`master` with:

```
cf pages deployments create akshayk-dev --branch master
```

Design files and decisions live in `design/` (`design/figcraft/DECISIONS.md`).
