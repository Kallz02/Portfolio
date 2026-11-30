"""Direction F, round 11: Capabilities is C2 (88 px type wall) and moves to section 01.
Every tool that shipped in a project is clickable: it opens Projects with that tool's project selected and the
project tabs filtered to the matches. Tools with no project stay plain text.

    python3 design/figcraft/build_f_v11.py
    figcraft-cli run design/figcraft/build/f-v11.json --out design/figcraft/portfolio-f-round11.figcraft
"""

from __future__ import annotations

from pathlib import Path

from build_f import (MONO, PICS, STACK, WORK_ROWS, btn, col_x, head, helv, ids, mono, page_frame, rule, sec_activity,
                     sec_contact, sec_header, sec_hero, span)
from build_f_v4 import IF, TABS, arch_vertical, clients_row, numbered
from build_f_v6 import DARK, FONT, LIGHT, sec_projects_p2, sec_timeline_detail
from build_f_v7 import frame_for, toggle_square
from build_f_v9 import CORE
from build_f_v10 import CHAR, flow_h, word
from figlib import B

HERE = Path(__file__).resolve().parent
OUT = HERE / "build"
FONTS = HERE / "assets" / "fonts"

NAV = dict(header_index="Capabilities, Projects, Timeline, Activity",
           index_items=["Capabilities", "Projects", "Timeline", "Activity", "Contact"], tl_num="03",
           toggle=toggle_square)
L = dict(LIGHT, **NAV)
D = dict(DARK, **NAV)

# Sample mapping (marked *): tool -> project tabs that use it, most relevant first. The first one opens on click.
# Tab order: 0 Fintract Global, 1 Tuning Thoughts, 2 Zealyug, 3 Lejhro, 4 InstafakeDetect, 5 WS Ball Game.
PROJ = {"Next.js": [0, 3], "React": [1, 2, 4], "TypeScript": [0, 3], "Angular": [4],
        "Node.js": [0, 1, 2, 3, 5], "Django": [0], "Postgres": [3], "MongoDB": [0],
        "Kotlin": [4], "Jetpack Compose": [4], "Java": [4],
        "Docker": [0, 4], "Kubernetes": [0], "AWS": [0], "Python": [4, 0], "scikit-learn": [4]}
IF_TAB = 4
SIZE = 88


def tool(b, parent, it, t, hover=False):
    """A tool name; with a superscript project count when it links to projects."""
    n = len(PROJ.get(it, []))
    if not n:
        word(b, parent, it, t, SIZE)
        return len(it) * CHAR * SIZE
    g = b.stack(parent, f"tool {it}", 0, 0, gap=6, cross="min")
    helv(b, g, it, 0, 0, t, size=SIZE, weight=700, tracking=-SIZE * 0.04, line="100%", underline=hover,
         color=t["accent_text"] if hover else (t["ink"] if it in CORE else t["gray"]))
    b.text(g, str(n), 0, 0, size=16, family=MONO, color=t["accent_text"])
    return len(it) * CHAR * SIZE + 22


def sec_capabilities_c2(b, f, t, y, num="01", hover=None):
    y = head(b, f, t, y, num, "Capabilities",
             "Bright = daily, gray = used before.* Click a tool to open its project; the small number counts them.")
    for gi, (group, items) in enumerate(STACK):
        rule(b, f, t, 40, y, 1360, heavy=gi == 0)
        mono(b, f, col_x(0), y + 18, f"{num[-1]}.{gi + 1} — {group}", t, color=t["accent_text"])
        if hover in items:
            first, more = TABS[PROJ[hover][0]], len(PROJ[hover]) - 1
            hint = f"{hover} → opens {first}" + (f" · +{more} more" if more else "")
            mono(b, f, col_x(6), y + 18, hint, t, color=t["accent_text"], w=span(6), align="right")
        s = b.stack(f, "wall", col_x(0), y + 48, w=1360, gap=32, wrap=True)
        widths = [tool(b, s, it, t, hover=it == hover) for it in items]
        y += 52 + flow_h([(w, SIZE) for w in widths], 1360, 32) + 36
    rule(b, f, t, 40, y, 1360)
    return y + 110


def sec_projects_filtered(b, f, t, y, num, by):
    """Projects right after a click on tool `by`: tabs filtered to matches, the first match open."""
    match, active = PROJ[by], PROJ[by][0]
    y = head(b, f, t, y, num, "Projects", "Opened from Capabilities. Matching projects stay lit; the rest dim.")
    bar = b.stack(f, "filter", col_x(0), y, gap=14, cross="center")
    mono(b, bar, 0, 0, "Built with", t)
    b.pill(bar, f"{by}   ×", fill=t["accent"], color=t["on_accent"], family=MONO, size=13, pad=(8, 12), radius=0)
    mono(b, bar, 0, 0, f"{len(match)} of {len(TABS)} projects  ·  ← → next match", t)
    mono(b, f, col_x(10), y + 10, "Clear filter ×", t, color=t["ink"], w=span(2), align="right")
    y += 60
    thumbs = [WORK_ROWS[0][4], WORK_ROWS[1][4], WORK_ROWS[2][4], WORK_ROWS[3][4], PICS / "instaReact-min.png",
              PICS / "websock-min.webp"]
    for i, name in enumerate(TABS):
        cx, on, hit = col_x(i * 2), i == active, i in match
        b.image(f, thumbs[i], cx, y, span(2), 110, name="thumb", preset=None if on else "blackAndWhite",
                stroke=t["accent"] if on else (t["ink"] if hit else t["soft"]), sw=4 if on else 1)
        if not hit:
            b.rect(f, "dim", cx, y, span(2), 110, fill=t["bg"], opacity=0.72)
        b.text(f, f"0{i + 1}", cx, y + 122, size=11, family=MONO,
               color=t["accent_text"] if hit else t["soft"])
        helv(b, f, name, cx + 30, y + 120, t, size=15, weight=700 if on else 500,
             color=t["ink"] if hit else t["soft"])
    rule(b, f, t, 40, y + 160, 1360, heavy=True)
    y += 200
    # case detail — same as sec_projects_p2, plus the stack row with the clicked tool marked
    mono(b, f, col_x(0), y, f"Case 05 — {IF['sector']}", t, color=t["accent_text"])
    helv(b, f, "Instafake\nDetect", col_x(0) - 4, y + 24, t, size=104, weight=700, tracking=-6, line="88%")
    helv(b, f, IF["overview"], col_x(0), y + 230, t, size=19, w=span(5), line="145%")
    numbered(b, f, t, col_x(0), y + 340, span(5), IF["did"], size=17, gap=44, ruled=True)
    row = b.stack(f, "ctas", col_x(0), y + 540, gap=12)
    btn(b, row, "View on GitHub  ↗", t)
    btn(b, row, "Live demo  ↗", t, primary=False)
    chips = b.stack(f, "stack", col_x(0), y + 620, gap=8, cross="center")
    mono(b, chips, 0, 0, "Stack", t)
    for it in [k for k, v in PROJ.items() if IF_TAB in v]:
        on = it == by
        b.pill(chips, it, fill=t["accent"] if on else "none", color=t["on_accent"] if on else t["ink"], family=MONO,
               size=12, pad=(6, 10), radius=0, stroke=None if on else t["soft"], sw=1)
    px = col_x(6)
    panel = b.frame(f, "diagram panel", px, y, span(6), 400, fill=t["paper"], stroke=t["ink"], strokeWeight=1,
                    strokeAlign="inside")
    mono(b, panel, 20, 18, "Architecture", t, color=t["accent_text"])
    arch_vertical(b, panel, t, 24, 52, span(6) - 48)
    cy = clients_row(b, f, t, px, y + 420, span(6), caption=True)
    return max(cy, y + 680) + 110


def note(b, f, t, y, text):
    nb = b.frame(f, "note", 40, y, 1360, 48, fill=t["accent"])
    b.text(nb, text, 20, 16, size=13, family=MONO, color=t["on_accent"], upper=True, w=1320)
    return y + 88


def full_page(b, t, x0, label):
    f = page_frame(b, label, x0, t, 14000)
    y = sec_header(b, f, t)
    y = sec_hero(b, f, t, y)
    y = sec_capabilities_c2(b, f, t, y, "01")
    y = sec_projects_p2(b, f, t, y, "02")
    y = sec_timeline_detail(b, f, t, y, "Fintract Global", "03", ms="strip", pager="arrows")
    y = sec_activity(b, f, t, y, "04")
    y = sec_contact(b, f, t, y, "05")
    b.add("node.set", ids=ids(f), props={"height": y})
    return f


def build(png_dir: Path) -> B:
    b = B()
    b.load_font(FONTS / FONT[1])
    frames = []
    b.page("01 · Full page — Capabilities first", "#C6C9C2")
    frames.append(("page-oled", full_page(b, D, 0, "Full page · OLED")))
    frames.append(("page-light", full_page(b, L, 1520, "Full page · light")))
    b.page("02 · Click a tool → its project", "#C6C9C2")
    frames.append(("flow-1-hover", frame_for(b, D, 0, "Flow 1 · hover Python", lambda b, f, t, y: sec_capabilities_c2(
        b, f, t, note(b, f, t, y, "1 · Hover — name turns green and underlines; row hint names the project it opens"),
        hover="Python"))))
    frames.append(("flow-2-projects", frame_for(b, D, 1520, "Flow 2 · Projects after click", lambda b, f, t, y:
        sec_projects_filtered(b, f, t, note(b, f, t, y, "2 · Click — page scrolls to Projects; first match open, "
                                                        "other matches lit, the rest dimmed"), "02", "Python"))))
    png_dir.mkdir(parents=True, exist_ok=True)
    for name, ref in frames:
        b.add("file.export", ids=ids(ref), format="png", scale=1, path=str(png_dir / f"{name}.png"))
    return b


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    build(HERE / "exports-f-v11").dump(OUT / "f-v11.json")
    print(OUT / "f-v11.json")
