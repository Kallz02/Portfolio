# Portfolio — implementation spec (Direction F, Swiss grid)

> Historical: the build spec used for the November 2026 rebuild. File names and folders have changed since — see "Project structure" in `README.md` for the current layout.

This file tells you exactly what to build. Follow it literally. When something is not covered, pick the simplest option and mention it in your final report.

Design source: `design/figcraft/build_final.py`. Rendered reference images: `design/figcraft/exports/desktop-oled.png`, `desktop-light.png`, `flow-1-hover.png`, `flow-2-click.png`, `mobile-timeline-oled.png`. Look at them if you can read images; every number you need is also written below.

---

## 0. Shared rules (every task)

### Stack

- SvelteKit 3 + **Svelte 5 runes only** (`$props`, `$state`, `$derived`, `$effect`). No `export let`, no `$:`, no stores, no `createEventDispatcher`, no `on:click` — use `onclick={...}`.
- TypeScript in `<script lang="ts">`.
- Styling: a scoped `<style>` block in your component using the CSS variables below. Tailwind is installed but optional; do not add Tailwind config.
- No new npm dependencies.
- Imports use the `#lib/` alias **with the file extension**: `import { projects } from '#lib/data/site.ts';`, `import { reveal } from '#lib/actions/reveal.ts';`, `import SectionHead from '#lib/components/SectionHead.svelte';`.

### Files you may NOT edit

`src/app.css`, `src/app.html`, `src/lib/data/site.ts`, `src/lib/actions/reveal.ts`, `src/lib/state/projects.svelte.ts`, `src/lib/components/SectionHead.svelte`, `src/routes/+page.svelte`, `src/routes/+layout.svelte`, and any component that belongs to another task. If you need a change there, describe it in your final report instead.

### Design tokens (CSS variables, already defined in `src/app.css`)

| Variable                     | Use                                                                      |
| ---------------------------- | ------------------------------------------------------------------------ |
| `--bg`                       | page background (black in dark, `#eeede7` in light)                      |
| `--paper`                    | panel background                                                         |
| `--ink`                      | main text, rules, outlines                                               |
| `--gray`                     | secondary text                                                           |
| `--soft`                     | soft rules, inactive outlines                                            |
| `--accent`                   | green fills (`#8fd3c1` dark / `#0f5132` light; dark text uses `#8ee0b5`) |
| `--accent-text`              | green text                                                               |
| `--on-accent`                | text on an accent fill                                                   |
| `--band`, `--band-ink`       | footer band background / text                                            |
| `--heat-0` … `--heat-4`      | heatmap levels                                                           |
| `--font-sans`, `--font-mono` | Rethink Sans / JetBrains Mono                                            |
| `--margin`, `--gutter`       | page side margin, grid gutter (change by breakpoint)                     |
| `--ease-out`                 | standard easing                                                          |

Never hard-code colours. Dark is the default; `html.light` switches every variable, so your component works in both themes for free.

### Global helper classes (already in `src/app.css`)

- `.wrap` — centred page column (max 1440 px, side padding `--margin`). Every section's content sits inside one `.wrap`.
- `.grid12` — 12-column grid with `--gutter` gaps. Place children with `grid-column: A / B` (1-based lines; column 1 is the left-most).
- `.mono` — 11 px uppercase mono label in `--gray`. Add `.accent` for green.
- `.rule` (1 px ink line, use on `<hr>`), `.rule.heavy` (2 px), `.rule.soft` (soft colour).
- `.btn.primary` (green fill), `.btn.secondary` (ink outline). Square corners.
- `.chip`, `.chip.on` — small square mono tags.

### Grid maths (desktop, 1440 px wide)

The design uses a 12-column grid: 40 px margins, 95 px columns, 20 px gutters. "Column 0" in the design = CSS grid line 1. A thing that "spans columns 3–7" uses `grid-column: 4 / 9`.

### Breakpoints

- Desktop: ≥ 1024 px — the layout below.
- Tablet: 640–1023 px — keep the 12-col grid but stack the two big halves of a section (left block full width, then right block full width).
- Mobile: < 640 px — single column; every block `grid-column: 1 / -1`. Nothing may scroll the page sideways (only explicitly scrollable strips may).

### Motion (required)

- `use:reveal` from `#lib/actions/reveal.ts` fades + raises an element when it enters the viewport. `use:reveal={'line'}` draws a rule left→right. `use:reveal={'grow'}` grows a bar left→right. Stagger with `style="--d: 120ms"`.
- All motion must respect `prefers-reduced-motion` (the CSS in app.css already disables reveal transitions; for anything you animate in JS or with `@keyframes`, check `prefersReducedMotion()` from `#lib/actions/reveal.ts` or wrap the CSS in `@media (prefers-reduced-motion: no-preference)`).
- Svelte transitions (`fade`, `fly` from `svelte/transition`) are fine for content swaps; keep them ≤ 400 ms.

### Accessibility (required)

- Every clickable thing is a `<button type="button">` or an `<a href>`. Never put `onclick` on a `<div>`/`<span>`.
- Visible focus comes from app.css (`:focus-visible`). Don't remove outlines.
- Images: meaningful `alt`; decorative ones `alt=""`. Give `<img>` `width`/`height` or an `aspect-ratio` so the page doesn't jump. Use `loading="lazy"` for everything below the hero.
- External links: `target="_blank" rel="noreferrer"`.

### Done means

1. `npx svelte-check --tsconfig ./tsconfig.json --threshold error` shows **no errors in your files** (errors in other tasks' files are not your problem — other agents are working in parallel).
2. Run `npx prettier --write <your files>`.
3. Do **not** run `npm run build`, `npm run dev` or `git commit`. The reviewer does that.
4. Final report: list of files changed, anything you could not do, anything you guessed.

---

## Task T1 — Header, Hero, Contact

Files: `src/lib/components/Header.svelte`, `src/lib/components/Hero.svelte`, `src/lib/components/Contact.svelte` (replace the stubs).

Data: `profile` and `sections` from `#lib/data/site.ts`.

### Header.svelte

- `<header>` sticky at the top: `position: sticky; top: 0; z-index: 50; background: var(--bg);` Height 86 px desktop, 64 px below 1024 px.
- Inside `.wrap > .grid12`, four cells starting at grid lines 1, 4, 7, 10 (each spans 3 columns). Each cell has two lines of 15 px text: first line `--ink` weight 500, second line `--gray` weight 400. Top padding 24 px.
  1. `profile.first + ' ' + profile.last` / "Portfolio, " + current year.
  2. `profile.role` / `profile.roleNote`.
  3. "Index" / the section labels except Contact as **links** to `#id`, separated by ", ". The link of the section currently on screen is `--accent-text` (scroll-spy: one `IntersectionObserver` on the five section elements by id, `rootMargin: '-40% 0px -55% 0px'`).
  4. "Contact" / `profile.email` as a `mailto:` link.
- Theme toggle: a 44×44 px square button at the far right (absolutely positioned at the right edge of `.wrap`, top 22 px), border 1.5 px `--ink`, transparent background. Icon: a 20×20 outlined square (1.5 px) whose left half is filled `--ink`. On click: toggle class `light` on `document.documentElement`; save `localStorage.setItem('theme', 'light' | 'dark')` in a try/catch; set `<meta name="theme-color">` content to `#000000` (dark) or `#eeede7` (light). `aria-label` = "Switch to light theme" / "Switch to dark theme" (read the current class on mount with `$effect`). Hover: background `--ink`, icon colours invert.
- Bottom: a 2 px `--ink` rule across `.wrap`. On top of that rule a 2 px `--accent` scroll-progress bar: `transform: scaleX(p)` with `transform-origin: left`, where `p = scrollY / (scrollHeight - innerHeight)`, updated on `scroll` (passive listener, `requestAnimationFrame`).
- Below 1024 px: show only cell 1 and the toggle (hide cells 2–4).

### Hero.svelte (`<section id="top">`)

Vertical structure, top to bottom (all inside `.wrap`):

1. **Name block** (`position: relative`). Two lines "Akshay" and "Kalathil" (`profile.first`, `profile.last`) as one `<h1>` with a `<span>` per line (`display: block`). Font size `clamp(72px, 18.6vw, 268px)`, weight 700, `letter-spacing: -0.06em`, `line-height: 0.84`, colour `--ink`, margin-left `-0.03em`. Top padding 10 px.
   - Load animation: each line sits in an `overflow: hidden` wrapper and slides up from `translateY(100%)` to 0 over 900 ms `--ease-out`, second line 120 ms later. Use a CSS `@keyframes` inside `@media (prefers-reduced-motion: no-preference)`.
   - **Scroll block**: absolutely positioned top 32 px, right 0, size 210×210 (desktop only; hidden below 1024 px), background `--accent`. Inside: mono "(Scroll)" in `--on-accent` at 16 px/16 px; a "↓" glyph 120 px weight 300 `--on-accent` at left 16 px, top 70 px that bobs (translateY 0 → 10 px → 0, 2 s infinite, only with motion allowed). The whole block is an `<a href="#capabilities">` with `aria-label="Scroll to Capabilities"`.
2. Space 40 px, then a 1 px `.rule`.
3. **Intro row** `.grid12`, padding-top 20 px:
   - Lines 1/4 — mono "Index", then a `<nav aria-label="Sections">` list: for each of `sections`, a link `#id` showing `num` in `--accent-text` + two spaces + `label`, 20 px weight 500, 34 px line pitch. Hover: label shifts right 6 px.
   - Lines 4/9 — mono "About", then `profile.about` at 34 px weight 500, `line-height: 1.18`, `letter-spacing: -0.03em` (clamp the size to `clamp(22px, 2.4vw, 34px)`). Then 28 px gap and a row of two buttons (gap 12): `.btn.primary` "Email me →" (`mailto:` email) and `.btn.secondary` "Résumé ↓" (`profile.resume`, new tab).
   - Lines 9/13 — the portrait: `<img src={profile.photo} alt={profile.photoAlt}>` full colour (no filters), `width: 100%`, height 300 px, `object-fit: cover; object-position: 62% 30%`, 1 px `--soft` border. Load animation: fade in + scale 1.04 → 1 over 1 s. Hover: scale 1.03 over 600 ms (wrap in an `overflow: hidden` box). Under it mono "Fig. 1 — Akshay Kalathil", 12 px gap.
4. Space 48 px, then a 2 px `.rule.heavy`.
5. **Status row** `.grid12`, 84 px tall, four cells at lines 1, 4, 7, 10 (span 3 each). Each: mono label (top 18 px) then value 18 px weight 500 (top 40 px). Cells 2–4 have a 1 px `--soft` vertical line on their left (12 px left of the text). Cells 1–3 come from `profile.status`; "Now" value starts with a "●" in `--accent` that pulses (opacity 1 → 0.35 → 1, 2 s, motion allowed only). Cell 4: label "Résumé", value "Download PDF ↓" underlined, linking to `profile.resume`.
6. 1 px `.rule`, then 110 px bottom space.

Mobile (< 640 px): intro row stacks: Index, About (+ buttons), portrait (height 260 px). Status row becomes a 2×2 grid with 16 px row gap; drop the vertical lines.

### Contact.svelte (`<section id="contact">` + footer)

- Full-bleed (not inside `.wrap`) block, background `--accent`, min-height 620 px, text colour `--on-accent`. Content inside `.wrap`:
  - mono "05 — Contact" (colour `--on-accent`) at top 30 px.
  - "Write me." as an `<h2>`, `clamp(72px, 18.6vw, 268px)`, weight 700, `letter-spacing: -0.06em`, `line-height: 0.84`, top 60 px. `use:reveal`.
  - A big "↗" glyph (220 px, weight 300) at the right (grid lines 11/13), top 40 px, `aria-hidden`. It rotates 45° when the email link is hovered (CSS `:has()` on the section is fine).
  - At top ~360 px: the email as a `mailto:` link, 44 px weight 500, underline (thickness 2 px, offset 6 px), `letter-spacing: -0.03em`, clamp `clamp(24px, 3.1vw, 44px)`, `word-break: break-all` on mobile. Next to it a small square `<button>` "Copy" (mono 11 px, 1.5 px `--on-accent` border, transparent) that copies the email with `navigator.clipboard.writeText` and shows "Copied" for 1.5 s.
  - Right side, grid lines 10/13, aligned with the email: the four `profile.links` as rows 30 px apart: label 15 px at opacity 0.7, value 15 px weight 500 as a link (mailto for email, new tab for the others).
- Footer band (full-bleed) 72 px tall, background `--band`, inside `.wrap` a `.grid12` with three items vertically centred, 13 px: "© {current year} Akshay Kalathil" (`--band-ink`, lines 1/6), "Set in Rethink Sans on a 12-column grid" (`--gray`, lines 6/10), and a "Back to top ↑" link to `#top` (`--band-ink`, lines 10/13, right-aligned).
- Mobile: stack everything; links list below the email.

---

## Task T2 — Capabilities

File: `src/lib/components/Capabilities.svelte` (replace the stub). Section element: `<section id="capabilities">`, content in `.wrap`, padding-bottom 110 px.

Data: `stack`, `dailyTools`, `toolProjects`, `projects`, `sections` from `#lib/data/site.ts`; `openTool` from `#lib/state/projects.svelte.ts`.

1. `<SectionHead num="01" title="Capabilities" note="Bright = daily, gray = used before. Click a tool to open its project; the small number counts them." />`
2. For each group `g` at index `gi` (four groups):
   - A rule above the group: `<hr class="rule heavy">` for the first group, `<hr class="rule">` for the others. `use:reveal={'line'}`.
   - Group header row (flex, `align-items: baseline`, `justify-content: space-between`, padding-top 16 px):
     - Left: number `1.{gi+1}` in mono 15 px `--accent-text` (NOT uppercase-size 11 — use `font-family: var(--font-mono); font-size: 15px`), then 20 px gap, then the group name: 34 px weight 700, `letter-spacing: -0.03em` (clamp `clamp(24px, 2.4vw, 34px)`).
     - Right: the **hint** (only when the hovered/focused tool belongs to this group): mono `--accent-text`, text `"{tool} → opens {projects[first].name}"` plus `" · +{n-1} more"` when the tool has more than one project. Use `aria-live="polite"`.
   - Tool wall: `display: flex; flex-wrap: wrap; column-gap: 26px; row-gap: 18px; margin-top: 24px; margin-bottom: 34px;`
   - Each tool:
     - Text style: `font-size: clamp(32px, 4.2vw, 60px); font-weight: 700; letter-spacing: -0.04em; line-height: 1;` colour `--ink` if `dailyTools.has(tool)` else `--gray`.
     - If `toolProjects[tool]` exists: a `<button type="button">` (reset its styles: no background, no border, padding 0, `font: inherit`, `color: inherit`, `cursor: pointer`, `text-align: left`) containing the name and a `<sup>` with the project count (mono 14 px, `--accent-text`, `vertical-align: top`, margin-left 5 px, weight 400, letter-spacing 0). Hover / focus-visible: name colour `--accent-text`, `text-decoration: underline; text-decoration-thickness: 3px; text-underline-offset: 6px;`, transition 150 ms. `onmouseenter`/`onfocus` set the hovered tool; `onmouseleave`/`onblur` clear it. `onclick={() => openTool(tool)}`. `aria-label`: `"{tool} — open {first project name}" + (n > 1 ? " ({n} projects)" : "")`.
     - Otherwise: a plain `<span>` (no count, not clickable).
     - Reveal: wrap each tool in `use:reveal` with `style="--d: {i * 40}ms"` (i = index within the group).
3. After the last group: `<hr class="rule">`.

State: one `let hovered = $state<string | null>(null)`.

Mobile: nothing special beyond the clamp sizes; the hint moves under the group name (flex-wrap).

---

## Task T3 — Projects

File: `src/lib/components/Projects.svelte` (replace the stub). You may create `src/lib/components/ProjectArch.svelte` for the architecture diagram. Section: `<section id="projects">`, content in `.wrap`, padding-bottom 110 px.

Data: `projects`, `toolProjects` from `#lib/data/site.ts`; `projectView`, `matches`, `stepMatch`, `clearFilter` from `#lib/state/projects.svelte.ts`. `projectView.active` is the index of the open project; `projectView.filter` is a tool name or `null`. Read and write `projectView.active` directly (it is a shared `$state` object).

1. `<SectionHead num="02" title="Projects" note="Six cases — pick one. Clicking a tool in Capabilities filters this list." />`
2. **Filter bar** — only when `projectView.filter` is set. Row (flex, gap 14 px, `align-items: center`, margin-bottom 24 px):
   - mono "Built with"
   - `<button class="chip on">` "{filter} ×" → `clearFilter()`; `aria-label="Clear filter {filter}"`.
   - mono "{matches().length} of {projects.length} projects"
   - two 36×36 square buttons "←" / "→" (1.5 px `--ink` border, transparent) calling `stepMatch(-1)` / `stepMatch(1)`; `aria-label` "Previous match" / "Next match".
   - pushed right (`margin-left: auto`): `<button>` mono "Clear filter ×" → `clearFilter()`.
   - Appear with `transition:fly={{ y: -8, duration: 250 }}`.
3. **Tabs** — `.grid12`, `role="tablist"`, `aria-label="Projects"`. One `<button role="tab">` per project, each `grid-column: span 2`:
   - Thumbnail `<img src={p.thumb} alt="">` `aspect-ratio: 21 / 11; width: 100%; object-fit: cover; object-position: top;` border 1 px `--soft`. Inactive: `filter: grayscale(1)`; hover → `grayscale(0)` (transition 300 ms). Active: no grayscale + `outline: 4px solid var(--accent); outline-offset: -4px`.
   - Below (margin-top 10 px): mono number `0{i+1}` (accent when active or matching) + 10 px + name 15 px (weight 700 active, 500 otherwise; `--ink` active, `--gray` otherwise).
   - When a filter is set and the project is not in `matches()`: the whole tab `opacity: 0.28` (still clickable).
   - `aria-selected={i === projectView.active}`, `aria-controls="project-panel"`, `tabindex={i === projectView.active ? 0 : -1}`. Keyboard: ArrowLeft/ArrowRight move to the previous/next tab (wrap) and focus it; Home/End first/last. Click sets `projectView.active = i`.
   - Under the tabs: `<hr class="rule heavy">` with 30 px margin-top, 40 px margin-bottom.
   - Below 1024 px: the tab list becomes a horizontal scroll strip (`display: flex; overflow-x: auto; scroll-snap-type: x mandatory; gap: 12px`), each tab 180 px wide, `scroll-snap-align: start`.
4. **Case panel** `<div id="project-panel" role="tabpanel">` wrapped in `{#key projectView.active}` with `in:fly={{ y: 16, duration: 400 }}`. `.grid12`:
   - Left, lines 1/7:
     - mono accent "Case 0{active+1} — {p.sector}"
     - `<h3>` `p.name`: `clamp(48px, 7.2vw, 104px)`, weight 700, `letter-spacing: -0.06em`, `line-height: 0.88`, margin 24 px 0.
     - Overview: 19 px, `line-height: 1.45`, `--ink`.
     - Numbered list of `p.did`: top `.rule`; each item a row (min-height 44 px, `align-items: center`, soft rule between rows): number `01`… in `--accent-text` 17 px + 14 px gap + text 17 px weight 500.
     - Links row (margin-top 28 px, gap 12): each of `p.links` as an `<a>` with `.btn.primary` if `primary` else `.btn.secondary`, text `label + "  ↗"`, new tab.
     - Stack row (margin-top 28 px, flex-wrap, gap 8): mono "Stack" then one `.chip` per `p.tools`; add class `on` when the tool equals `projectView.filter`.
   - Right, lines 7/13:
     - If `p.arch`: the **architecture diagram** (see below), then a 3-column row of client screenshots (gap 20 px, margin-top 20 px): each a link (`client.href`, new tab) with `<img src={client.img}>` `aspect-ratio: 16/9; object-fit: cover; object-position: top;` border 1 px `--ink`; name 15 px weight 500 (margin-top 10 px); mono note.
     - Else: the project screenshot `<img src={p.thumb}>` full width, `aspect-ratio: 16 / 10; object-fit: cover; object-position: top;` border 1 px `--ink`; under it mono "{p.when} · {p.role}".
   - Below 1024 px: left block full width, then right block full width (margin-top 40 px).
5. **Architecture diagram** (`ProjectArch.svelte`, props `{ arch }`): a panel with `--paper` background, 1 px `--ink` border, padding 20 px 24 px 28 px.
   - mono accent "Architecture".
   - Row of the 3 client boxes (CSS grid 3 columns, gap 20 px, margin-top 16 px): each box 1 px `--ink` border, padding 14 px; name 15 px weight 500; mono note under it (lowercase is fine: add `text-transform: none`).
   - Connector: an inline SVG (width 100%, height 70, `preserveAspectRatio="none"` is NOT ok for arrows — instead draw with CSS): simplest: a 1 px `--ink` horizontal line spanning from the centre of box 1 to the centre of box 3, short 1 px vertical lines up to each box, and one vertical line down from the middle to the API box ending in "↓". Any clean approach is fine as long as it reads as "three clients → one API".
   - API box: centred, width 60 %, background `--accent`, colour `--on-accent`, padding 16 px; name 17 px weight 500; mono note in `--on-accent`.
   - "↓" then the model box: centred, width 60 %, background `--ink`, colour `--bg`, padding 16 px; name 17 px weight 500; mono note at 70 % opacity.
   - Reveal the three tiers with `use:reveal` staggered 0 / 120 / 240 ms.

---

## Task T4 — Timeline

File: `src/lib/components/Timeline.svelte` (replace the stub). You may create `src/lib/components/TimelineDetail.svelte` for the detail panel (used twice: desktop panel and mobile card). Section: `<section id="timeline">`, `.wrap`, padding-bottom 110 px.

Data from `#lib/data/site.ts`: `timeline` (oldest first; row order), `milestones`, `axis`, `toYear`, `span`, `dateRange`, `duration`, type `Entry`.

State: `let sel = $state(timeline.length - 1)` (the current job is last).

Helper: `const x = (year: number) => ((year - axis.start) / (axis.end - axis.start)) * 100` → percent across the chart.

1. `<SectionHead num="03" title="Timeline" note="Click any bar — work or education — and its full details open on the right." />`
2. **Desktop (≥ 1024 px)**: `.grid12`; chart at lines 1/9, panel at lines 9/13 (`align-self: start; position: sticky; top: 110px`).
   - Chart has `padding-left: 48px` (room for logos).
   - **Year strip**: a row of `axis.end - axis.start` equal cells, 60 px tall. Each cell shows its year at 22 px weight 700, `letter-spacing: -0.04em`, padding 18 px 0 0 8 px. A cell is filled `--accent` (text `--on-accent`) when the selected entry's span overlaps that year (`start < year + 1 && end > year`). Transition background 300 ms.
   - Under the strip a 2 px `--ink` rule.
   - **Milestones** (J5): for each milestone, a 14×14 diamond (`transform: rotate(45deg)`, background `--ink`) centred on the rule at `left: x(toYear(m.at))%`. Each diamond is focusable (`tabindex="0"`) with `aria-label={m.label}`; on hover/focus show a small mono tooltip with the label above it.
   - Faint vertical year lines: 1 px `--soft` lines at each year boundary running from the strip down through all rows (absolutely positioned behind the rows).
   - **Rows**: one per entry, 58 px pitch, margin-top 24 px for the first. Each row is a `<button type="button">` covering the full chart width (transparent, no border, `position: relative; height: 42px; width: 100%`). Inside, absolutely positioned at `left: x(start)%`, `width: max(14px, x(end) - x(start))%`:
     - logo: `<img src={e.logo} alt="">` 30×30, `object-fit: contain`, background white, grayscale, placed 38 px left of the bar.
     - bar: 30 px tall. `work` → background `--ink`; current job (`end === null`) → `--accent`; `edu` → transparent with 1.5 px `--ink` border.
     - label (`e.org`, 14 px): inside the bar (12 px padding) when the bar is wide enough (`(x(end) - x(start))` ≥ 12 % of the chart is a good rule), coloured `--bg` on work bars, `--on-accent` on the current job, `--ink` on edu; otherwise to the right of the bar in `--gray`.
     - Selected row: label weight 700 and `--ink`; a 3 px `--accent` outline around the bar (`outline-offset: 4px`); plus a dashed 1 px `--accent` line from the bar's right end to the right edge of the chart (`border-top: 1px dashed var(--accent)`).
     - Hover: bar opacity 0.85.
     - `aria-pressed={i === sel}`, `aria-label="{e.title}, {e.org}, {dateRange(e)}"`.
     - Bars grow on scroll: `use:reveal={'grow'}` on the bar with `--d: {i * 60}ms`.
   - Under the rows: mono hint "● Click a bar for details · ← → keys move between entries · ◆ Milestones on the year strip".
   - Keyboard: when focus is inside the chart or panel, ArrowLeft/ArrowRight change `sel` (clamped, no wrap) and move focus to that row's button.
3. **Detail panel** (`TimelineDetail.svelte`, props `{ entry, index, count, onprev, onnext }`): `--paper` background, 1.5 px `--ink` border, 6 px `--accent` top border, padding 24 px. Wrap content in `{#key entry}` with `in:fade={{ duration: 250 }}`.
   - Top row: logo 52×52 (white background, contain); next to it a `.chip.on` with `entry.tag`, and under it mono accent "{dateRange} · {duration}". Right side: mono "{index+1} / {count}" and two 44×44 buttons "←" (outline) and "→" (filled `--ink`, text `--bg`) calling `onprev` / `onnext`, disabled at the ends (opacity 0.3).
   - `entry.title` 26 px weight 700 (margin-top 20 px); `entry.orgLong ?? entry.org` 17 px `--gray`.
   - Facts: rows 46 px with soft rules: mono label (110 px wide) + value 15 px weight 500.
   - Chips row for `entry.chips` (if any).
   - If `entry.points.length`: mono accent "What I did" (or "Highlights" for edu) then numbered points 15 px (number in `--accent-text`).
   - If `entry.link`: link in `--accent-text` 15 px weight 500, `label + " ↗"`, new tab.
4. **Tablet/mobile (< 1024 px)** — design I-C: hide the desktop chart and panel; show instead:
   - mono "Swipe the chart sideways · tap a bar".
   - A horizontally scrollable box (`overflow-x: auto; scroll-snap-type: x proximity;` 1 px `--ink` border, `--paper` background, height ~380 px). Inside, a chart 84 px per year wide (`(axis.end - axis.start) * 84` px), years at 12 px weight 700 along the top (current year in `--accent-text`), 1 px `--soft` year lines, rows 46 px pitch starting 44 px down, bars 26 px tall with the same colours as desktop, labels = first word of `org` at 11 px weight 700 next to (or inside, for the current job) the bar. Rows are buttons; tapping selects.
   - On mount and when `sel` changes, scroll the box so the selected bar's start is ~16 px from the left (`scrollTo({ left, behavior })`, `behavior: 'auto'` when reduced motion).
   - A custom indicator under the box: 3 px `--soft` track, 5 px `--accent` thumb whose width/left follow the box's scroll position.
   - Below: the same `TimelineDetail` as a full-width card (margin-top 20 px).

---

## Task T5 — Activity + GitHub data

Files: `src/lib/components/Activity.svelte` (replace the stub), `src/lib/server/github.ts` (new), `src/routes/+page.server.ts` (replace).

### Data loading (build time)

`src/lib/server/github.ts` exports `async function loadActivity(fetch: typeof globalThis.fetch): Promise<Activity>` (type `Activity` and `sampleActivity` from `#lib/data/site.ts`). The page is prerendered, so this runs once at build. Every network call uses `signal: AbortSignal.timeout(6000)` and is wrapped in try/catch; **any failure falls back to the matching part of `sampleActivity`**. Never throw.

1. Contributions (no token needed): `GET https://github.com/users/{user}/contributions` (user = `profile.github`) returns HTML. Parse every `<td ... data-date="YYYY-MM-DD" ... data-level="N"` with a regex (attribute order may vary; match the whole `<td ...>` tag first, then read `data-date` and `data-level` from it). Sort by date, take the last 371 days, group into weeks of 7 starting on Sunday (pad the first week with 0s) → `weeks`. Total: parse `/([\d,]+)\s+contributions?\s+in the last year/i` from the HTML (remove commas). `longestStreak` = longest run of consecutive days with level > 0. If fewer than 300 days parsed, fall back.
2. Recent commits: `GET https://api.github.com/users/{user}/events/public?per_page=100` with header `Accept: application/vnd.github+json` and `User-Agent: portfolio-build`. From `PushEvent`s take commits in order (newest first) until you have 4: `{ sha: commit.sha.slice(0,7), date: event.created_at.slice(0,10), repo: event.repo.name, message: first line of commit.message, url: 'https://github.com/' + event.repo.name + '/commit/' + commit.sha }`. Fewer than 1 → fallback.
3. Languages: `GET https://api.github.com/users/{user}/repos?per_page=100&sort=pushed`, skip forks, count `language` per repo (ignore null). Top 4 by count become `{ name, pct }` with `pct = Math.round(count / total * 100)`; the rest is "Other" (only if > 0). `topLanguage` = first name.
4. `source` = `'github'` if step 1 succeeded, else `'sample'`.

`src/routes/+page.server.ts`:

```ts
import { loadActivity } from '#lib/server/github.ts';
import type { PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ fetch }) => ({ activity: await loadActivity(fetch) });
```

### Activity.svelte (`<section id="activity">`, prop `data: Activity`)

1. `<SectionHead num="04" title="Activity" note={data.source === 'github' ? 'Live from github.com/Kallz02 — what I have been building lately.' : 'Sample data — the GitHub API was unavailable when this page was built.'} />` (use `profile.github` in the text).
2. Top block `.grid12`:
   - Lines 1/9: mono "Contributions — last 12 months". Then the heatmap: month labels row (mono, at the first week of each month), day labels "Mon", "Wed", "Fri" on the left (mono, 28 px column), and a grid of `data.weeks` (columns = weeks, rows = 7 days): cells 13×13 px, gap 3.5 px (use CSS grid `grid-auto-flow: column; grid-template-rows: repeat(7, 13px)`), colour `var(--heat-{level})`. Each cell has a `title` with its level (no date available in sample; fine). Under it: mono legend "Less ■■■■■ More" with the 5 colours. The heatmap box scrolls horizontally on small screens (`overflow-x: auto`) and starts scrolled to the right end.
   - Lines 9/13: three stats stacked (gap 22 px): big value 44 px weight 700 `letter-spacing: -0.04em` + mono label under it. (1) `data.total.toLocaleString('en-US')` in `--accent-text` — "Contributions this year"; (2) `{data.longestStreak} days` — "Longest streak"; (3) `data.topLanguage` — "Most used language".
   - Numbers count up from 0 to their value over 1.2 s (ease-out) the first time the stats block enters the viewport (IntersectionObserver + requestAnimationFrame). With reduced motion, show the final value immediately. Render the final value in SSR HTML (start the animation only on the client).
   - Heatmap cells fade in column by column the first time the heatmap enters the viewport: CSS `@keyframes` opacity 0 → 1, `animation-delay: calc(var(--w) * 12ms)` where `--w` is the week index; only when a parent has class `on` (added by an IntersectionObserver) and motion is allowed.
3. Languages (margin-top 60 px): `<hr class="rule heavy">`, then `.grid12` padding-top 16 px: mono "Languages" at lines 1/3; at lines 3/13 a segmented bar 22 px tall (flex): each segment `flex: {pct}`; colours by order: 1st `--accent`, 2nd `--ink`, 3rd `--gray`, 4th `--soft`, "Other" transparent with 1 px `--ink` border. Under each segment mono "{name} {pct}%" (left-aligned, may overflow into the next segment's space only if needed — use `white-space: nowrap; overflow: hidden; text-overflow: ellipsis`). The bar grows in with `use:reveal={'grow'}`.
4. Recent (margin-top 60 px): `<hr class="rule heavy">`, mono "Recent" at lines 1/3 (padding-top 16 px). At lines 3/13 a list of `data.recent`: each row is an `<a href={url}>` (new tab), min-height 54 px, soft rule above (ink rule above the first), grid: date mono (lines 3/5 of the parent grid — simplest: inner grid `120px 220px 1fr 80px`), repo 16 px weight 700, message 16 px (ellipsis on one line), and mono accent "Commit" right-aligned. Date format "29 Nov 2026" (`new Date(date).toLocaleDateString('en-GB', { day: '2-digit', month: 'short', year: 'numeric' })`). Hover: row background `--paper`, message `--accent-text`. Rows reveal with stagger 60 ms.
5. Mobile: stats become a 3-column row under the heatmap (values 28 px); recent rows stack date + repo on one line and message on the next; hide the "Commit" column.

---

## Task T6 — Header v2 (desktop "running head", mobile "compact bar + menu")

File: `src/lib/components/Header.svelte` (rewrite it completely). Reference images: `design/figcraft/exports-header/desktop-C.png`, `mobile-B.png`, `mobile-X.png` (menu overlay).

Data: `sections` and `profile` from `#lib/data/site.ts`; `prefersReducedMotion` from `#lib/actions/reveal.ts`.

### State and behaviour (both sizes)

- `active` = index into `sections` of the section on screen, or `-1` while the hero (`#top`) is on screen. Compute it with one `IntersectionObserver` on the five section elements (`document.getElementById(s.id)`), `rootMargin: '-40% 0px -55% 0px'`; when none intersects and `window.scrollY < 200`, set `-1`.
- `progress` (0–1) = `scrollY / (scrollHeight - innerHeight)`, updated on a passive `scroll` listener through `requestAnimationFrame` (keep the current implementation).
- `go(i)` scrolls to `sections[i]` with `scrollIntoView({ behavior: prefersReducedMotion() ? 'auto' : 'smooth' })` and sets `location.hash` with `history.replaceState`.
- Theme toggle: keep the current `toggleTheme()` logic exactly (class `light` on `<html>`, `localStorage 'theme'`, `<meta name="theme-color">`, aria-label "Switch to light theme" / "Switch to dark theme"). The icon is the same half-filled square.

### Desktop (≥ 1024 px) — running head

- `<header>` sticky, `top: 0`, `z-index: 50`, height **60 px**, background `var(--bg)`. Content inside `.wrap`, a single flex row, `align-items: center`, full height.
- Left: an `<a href="#top">` "AK" — 26 px, weight 700, `letter-spacing: -0.04em`, colour `--ink`. Fixed width 115 px (one grid column + gutter) so the next item starts at the second grid column.
- Next: the current section — `<span>` number in `--accent-text` + 12 px gap + title in `--ink`, both 26 px weight 700 `letter-spacing: -0.04em`. While `active === -1` show only "Akshay Kalathil" (no number). Wrap this in `{#key active}` with `in:fly={{ y: 12, duration: 250 }}` (duration 0 when reduced motion).
- Right side (`margin-left: auto`, gap 8 px): mono counter `"{active + 1 || '—'} / 05"` (11 px mono, `--gray`, use the `.mono` class); two 36×36 square buttons "↑" and "↓" (1.5 px `--ink` border, transparent; hover: background `--ink`, colour `--bg`) calling `go(active - 1)` / `go(active + 1)`; "↑" disabled when `active <= 0`, "↓" disabled when `active === sections.length - 1` (disabled → opacity 0.3); `aria-label` "Previous section" / "Next section". Then the 36×36 theme toggle, 8 px gap.
- Bottom edge: a 1 px `--soft` line across the full viewport width and on top of it a 3 px `--accent` progress bar (`transform: scaleX(progress)`, `transform-origin: left`), absolutely positioned at the bottom of the header.

### Mobile and tablet (< 1024 px) — compact bar + menu

- Same `<header>`, height **52 px**. Row: "AK" (22 px, weight 700) link to `#top`; 24 px gap; current section as mono `.mono.accent` text `"{num} {label}"` (hidden while `active === -1`); `margin-left: auto`; a **Menu** button: 64×40, 1.5 px `--ink` border, transparent, `.mono`-style text "Menu" in `--ink`, `aria-expanded={open}`, `aria-controls="site-menu"`. Hide the ↑ ↓ buttons, counter and toggle at this size (the toggle lives in the menu).
- Same progress line at the bottom.
- **Menu overlay** (`{#if open}`): `<div id="site-menu" role="dialog" aria-modal="true" aria-label="Site index">`, `position: fixed; inset: 0; z-index: 60; background: var(--bg); overflow-y: auto;` padding `0 var(--margin) 40px`. Enter/leave with `transition:fade={{ duration: 200 }}` (0 with reduced motion).
  - Top row 52 px: "AK" (22 px, 700) and a "Close" button (same style as Menu) on the right. Under it a 2 px `--ink` rule.
  - Section list: one `<a href="#{id}">` per section, each row min-height 84 px with a 1 px `--soft` bottom border, flex `align-items: center`, gap 24 px: number in `--accent-text` and label in `--ink` (label in `--accent-text` for the active section), both `clamp(36px, 12vw, 48px)` weight 700 `letter-spacing: -0.04em`. Clicking a row: close the menu, then `go(i)` (prevent the default jump).
  - Then mono "Theme" label (margin-top 32 px) and the 44×44 theme toggle; then mono "Contact" and `profile.email` as a `mailto:` link, 20 px weight 500, underlined.
  - While open: `document.documentElement.style.overflow = 'hidden'` (restore on close / destroy). Focus the Close button when it opens; return focus to the Menu button when it closes. `Escape` closes it (`svelte:window onkeydown`). Rows reveal with a stagger: each row `in:fly={{ y: 16, duration: 300, delay: i * 40 }}` (0 with reduced motion).
  - If the viewport grows to ≥ 1024 px while open, close it (`matchMedia('(min-width: 1024px)')` change listener).

### Also

- Remove the old four-column layout entirely.
- Keep `<header>` as the root element and the `.theme` class name for the toggle button.

---

## Task T7 — More scroll reveal and motion

New building blocks (already in the codebase; use them, do not re-implement):

- `use:reveal` kinds (from `#lib/actions/reveal.ts`): `'fade'` (default), `'line'`, `'grow'`, plus new:
  - `'rise'` — text slides up out of a mask. Markup: `<span class="mask"><span use:reveal={'rise'}>Text</span></span>`. The `.mask` class is global. Use it only for single-line or short headings.
  - `'wipe'` — an image uncovers from the bottom up. Put it on the `<img>` (or its wrapper).
  - `'pop'` — a small mark scales in. Put it on the mark's wrapper, never on an element that already uses `transform` for layout.
  - Stagger any of them with `style="--d: {ms}ms"`.
- `use:parallax={speed}` (from `#lib/actions/reveal.ts`) — hero only.
- Global class `.draw` — underline that draws left → right on hover. Use on plain text links instead of `text-decoration: underline`.
- Rules: never put `use:reveal` on an element whose `transform` is used for layout (e.g. the timeline `.bar` already uses `'grow'`; the diamond uses `rotate`). Wrap instead. Everything must still be visible with reduced motion (the CSS handles `use:reveal`; for your own `@keyframes`, wrap them in `@media (prefers-reduced-motion: no-preference)`; for Svelte transitions use `duration: prefersReducedMotion() ? 0 : …`).

### T7a — `Hero.svelte` and `Contact.svelte`

Hero:

1. Add `use:parallax={0.18}` to the `<h1>` (the name). Add `use:parallax={0.32}` to the green "Scroll" block `<a class="scroll">`.
2. The scroll block: add a load animation — it slides in from the right (`translateX(40px)` → 0, opacity 0 → 1, 800 ms `--ease-out`, delay 350 ms). Because `use:parallax` writes `transform` on that element, put the keyframe animation on its two children (`.scroll-label`, `.scroll-arrow` already animates — keep its bob) or wrap the block's content in an inner `<span class="scroll-in">` and animate that.
3. Portrait: replace the current `portrait-in` keyframes (fade + scale) with a bottom-up wipe on load: `clip-path: inset(100% 0 0 0)` → `inset(0)`, 1200 ms `--ease-out`, delay 300 ms. Keep the hover scale on the image.
4. Index list (`.index li`): each item fades and rises in on load (opacity 0, `translateY(12px)` → none, 600 ms), delay `500ms + i * 70ms` (pass `style="--i: {i}"` and use `calc()`).
5. About text and buttons: fade + rise on load, delay 450 ms and 600 ms.
6. Status row cells: fade + rise on load, delay `700ms + i * 80ms`.
7. The "Download PDF ↓" link: use `.draw` instead of the underline styles.
   All of 3–6 are CSS `@keyframes` inside `@media (prefers-reduced-motion: no-preference)` with `animation-fill-mode: both`.

Contact:

1. "Write me." — split into characters (`[...'Write me.']`), each character in its own `<span class="char">` inside one `.mask` wrapper per word, or simply: render each char as `<span class="mask"><span use:reveal={'rise'} style="--d: {i * 35}ms">{char}</span></span>`. A space character must stay a visible space (use `&nbsp;` or `white-space: pre`). Keep an `aria-label="Write me."` on the `<h2>` and `aria-hidden="true"` on the char spans.
2. The big "↗" glyph: wrap it so it enters on reveal: `use:reveal={'pop'}` on a wrapper span with `--d: 400ms` (keep the hover rotate on the glyph itself).
3. The email row: `use:reveal` with `--d: 200ms`. The links list rows: `use:reveal` with `--d: {300 + i * 70}ms`.
4. Replace the underline styles on `.link-value`, `.email` and `.totop` with the `.draw` class (for `.email` keep it 2 px: add `background-size` overrides `0% 2px` / `100% 2px` in a scoped rule).

### T7b — `Capabilities.svelte`, `Projects.svelte`, `Timeline.svelte`, `Activity.svelte`

Capabilities:

1. Group header: wrap the group title in `<span class="mask"><span use:reveal={'rise'}>…</span></span>`; the `1.x` number gets `use:reveal` with `--d: 60ms`.

Projects:

1. Each project tab button content: wrap the thumbnail `<img>` in a `<span class="thumb-wrap">` (block) and add `use:reveal={'wipe'}` to the wrapper with `--d: {i * 90}ms`. Keep all existing tab behaviour.
2. Inside the case panel (it is already inside `{#key projectView.active}`):
   - Title `<h3>`: wrap text in `.mask` with a Svelte `in:fly={{ y: 40, duration: 600, delay: 60 }}` on the inner span (not `use:reveal` — the panel re-mounts on every tab change).
   - Each `did` list item: `in:fly={{ y: 12, duration: 400, delay: 120 + i * 60 }}`.
   - Stack chips: `in:fade={{ duration: 300, delay: 300 + i * 30 }}`.
   - Right column screenshot (`.shot-img`) and each client screenshot: `in:fly={{ y: 24, duration: 600, delay: 150 }}` (clients `150 + i * 80`).
   - All durations/delays 0 when `prefersReducedMotion()`.
3. Text links inside the case (none are plain text today) — skip.

Timeline (desktop part only, `.desk`):

1. Year cells (`.yr`): `use:reveal` with `--d: {i * 40}ms`.
2. Milestone diamonds: wrap each `.diamond` in a `<span class="pop-wrap" use:reveal={'pop'} style="--d: {700 + i * 120}ms">` (block, 14×14). Do NOT put `pop` on `.diamond` (it uses `rotate`).
3. Logos (`.logo`): `use:reveal` with the same `--d` as their row's bar (`i * 60ms`). The logo uses `transform: translateY(-50%)` for centring — replace that with `top: 6px` so `use:reveal` can own `transform`.
4. The hint line under the chart: `use:reveal` with `--d: 600ms`.

Activity:

1. Stats (`.stat`): `use:reveal` with `--d: {i * 120}ms`.
2. The legend: `use:reveal` with `--d: 400ms`.
3. Language labels row (`.seglabels`): `use:reveal` with `--d: 500ms`.
4. Recent rows already reveal — keep.
