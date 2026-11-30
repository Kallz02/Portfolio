"""Direction F, round 9: Lab section removed; six variations for the Capabilities section (open item K).
Variations are drawn in OLED, the default theme.

    python3 design/figcraft/build_f_v9.py
    figcraft-cli run design/figcraft/build/f-v9.json --out design/figcraft/portfolio-f-round9.figcraft
"""

from __future__ import annotations

import math
from pathlib import Path

from build_f import (MONO, PICS, STACK, WORK_ROWS, col_x, head, helv, ids, mono, page_frame, rule, sec_activity,
                     sec_capabilities, sec_contact, sec_header, sec_hero, span)
from build_f_v6 import DARK, FONT, LIGHT, sec_projects_p2, sec_timeline_detail
from build_f_v7 import frame_for, toggle_square, undecided
from figlib import B

HERE = Path(__file__).resolve().parent
OUT = HERE / "build"
FONTS = HERE / "assets" / "fonts"

NAV = dict(header_index="Projects, Timeline, Activity, Capabilities",
           index_items=["Projects", "Timeline", "Activity", "Capabilities", "Contact"], tl_num="02",
           toggle=toggle_square)
L = dict(LIGHT, **NAV)
D = dict(DARK, **NAV)

# Sample mapping (marked * in the design): tool, area, since, where it shipped.
WHERE = [("FG", "Fintract"), ("LJ", "Lejhro"), ("ZY", "Zealyug"), ("TT", "Tuning Th."), ("IF", "Instafake"),
         ("PF", "Portfolio")]
CAP = [("Next.js", "Frontend", 2023, "FG LJ"), ("React", "Frontend", 2022, "ZY TT"),
       ("TypeScript", "Frontend", 2022, "FG LJ IF PF"), ("SvelteKit", "Frontend", 2024, "PF"),
       ("Angular", "Frontend", 2021, "IF"),
       ("Node.js", "Backend", 2022, "FG LJ ZY TT"), ("Django", "Backend", 2023, "FG"), ("Postgres", "Backend", 2022, "LJ"),
       ("MySQL", "Backend", 2021, "IF"), ("MongoDB", "Backend", 2023, "FG"),
       ("Kotlin", "Mobile", 2021, "IF"), ("Jetpack Compose", "Mobile", 2022, "IF"), ("Java", "Mobile", 2020, "IF"),
       ("Docker", "Infra & ML", 2022, "FG IF"), ("Kubernetes", "Infra & ML", 2024, "FG"), ("AWS", "Infra & ML", 2023, "FG"),
       ("Linux", "Infra & ML", 2020, "FG IF PF"), ("Python", "Infra & ML", 2020, "IF"),
       ("scikit-learn", "Infra & ML", 2021, "IF")]
SINCE = {c[0]: c[2] for c in CAP}
CORE = {"Next.js", "TypeScript", "Node.js", "Django", "MongoDB", "Docker", "Linux", "Python"}  # daily use (sample)


def chip(b, parent, label, t, on=False, size=13):
    return b.pill(parent, label, fill=t["accent"] if on else "none", color=t["on_accent"] if on else t["ink"],
                  family=MONO, size=size, pad=(8, 12), radius=0, stroke=None if on else t["ink"], sw=1)


# ---------------------------------------------------------------------------
# Full page without Lab
# ---------------------------------------------------------------------------

def full_page(b, t, x0, label):
    f = page_frame(b, label, x0, t, 14000)
    y = sec_header(b, f, t)
    y = sec_hero(b, f, t, y)
    y = sec_projects_p2(b, f, t, y, "01")
    y = sec_timeline_detail(b, f, t, y, "Fintract Global", "02", ms="strip", pager="arrows")
    y = sec_activity(b, f, t, y, "03")
    c0 = y
    y = sec_capabilities(b, f, t, y, "04")
    undecided(b, f, t, c0, "K", "capabilities — showing A")
    y = sec_contact(b, f, t, y, "05")
    b.add("node.set", ids=ids(f), props={"height": y})
    return f


# ---------------------------------------------------------------------------
# K — Capabilities options
# ---------------------------------------------------------------------------

def cap_a(b, f, t, y):  # current: four columns
    return sec_capabilities(b, f, t, y, "04")


def cap_b(b, f, t, y):  # proof matrix: tool x where it shipped
    y = head(b, f, t, y, "04", "Capabilities", "Every tool against the work it shipped in. Filled square = used there.*")
    for x, lab in [(col_x(0), "Tool"), (col_x(2) + 40, "Area"), (col_x(4), "Since")]:
        mono(b, f, x, y, lab, t)
    for j, (_, lab) in enumerate(WHERE):
        mono(b, f, col_x(6 + j), y, lab, t, w=95, align="center")
    rule(b, f, t, 40, y + 28, 1360, heavy=True)
    prev = None
    for i, (tool, area, since, where) in enumerate(CAP):
        ry = y + 30 + i * 40
        if i:
            rule(b, f, t, 40, ry, 1360, soft=area == prev)
        prev = area
        helv(b, f, tool, col_x(0), ry + 10, t, size=17, weight=700 if tool in CORE else 500)
        mono(b, f, col_x(2) + 40, ry + 14, area, t)
        mono(b, f, col_x(4), ry + 14, str(since), t)
        for j, (key, _) in enumerate(WHERE):
            on = key in where.split()
            b.rect(f, "cell", col_x(6 + j) + 39, ry + 12, 16, 16, fill=t["accent"] if on else "none",
                   stroke=None if on else t["soft"], strokeWeight=None if on else 1, strokeAlign=None if on else "inside")
    end = y + 30 + len(CAP) * 40
    rule(b, f, t, 40, end, 1360, heavy=True)
    return end + 110


def cap_c(b, f, t, y):  # type wall: names set large, daily tools in ink
    y = head(b, f, t, y, "04", "Capabilities", "Bright = what I use daily. Gray = shipped with before.*")
    for gi, (group, items) in enumerate(STACK):
        rule(b, f, t, 40, y, 1360, heavy=gi == 0)
        b.text(f, f"4.{gi + 1}", col_x(0), y + 22, size=15, family=MONO, color=t["accent_text"])
        helv(b, f, group, col_x(0), y + 46, t, size=22, weight=700)
        wall = b.stack(f, "wall", col_x(2), y + 16, w=span(10), gap=26, wrap=True)
        for it in items:
            helv(b, wall, it, 0, 0, t, size=52, weight=700, tracking=-2, color=t["ink"] if it in CORE else t["gray"])
        lines = math.ceil((sum(map(len, items)) * 27 + (len(items) - 1) * 26) / span(10))
        y += 40 + lines * 64
    rule(b, f, t, 40, y, 1360)
    return y + 110


LAYERS = [("Interface", ["Next.js", "React", "SvelteKit", "Angular", "Jetpack Compose"]),
          ("API", ["Node.js", "Django", "REST", "WebSockets"]),
          ("Data", ["MongoDB", "Postgres", "MySQL"]),
          ("ML", ["Python", "scikit-learn"]),
          ("Platform", ["Docker", "Kubernetes", "AWS", "Linux"])]


def cap_d(b, f, t, y):  # layered stack, like the architecture diagrams
    y = head(b, f, t, y, "04", "Capabilities", "The layers I build, top to bottom. Filled = daily.*")
    for i, (name, items) in enumerate(LAYERS):
        by = y + i * 104
        mono(b, f, col_x(0), by + 14, f"L{i + 1}", t, color=t["accent_text"])
        helv(b, f, name, col_x(0), by + 34, t, size=26, weight=700, tracking=-0.5)
        band = b.frame(f, "layer", col_x(2), by, span(10), 80, fill=t["paper"], stroke=t["ink"], strokeWeight=1,
                       strokeAlign="inside")
        row = b.stack(band, "chips", 20, 22, gap=10)
        for it in items:
            chip(b, row, it, t, on=it in CORE)
        if i < len(LAYERS) - 1:
            b.text(f, "↓", col_x(2) + span(10) / 2 - 6, by + 80, size=20, family=MONO, color=t["accent_text"])
    ly = y + len(LAYERS) * 104 + 6
    mono(b, f, col_x(2), ly, "Written in  TypeScript · Python · Kotlin · Java", t)
    return ly + 110


def cap_e(b, f, t, y):  # tabs per area + the work that shipped with it
    y = head(b, f, t, y, "04", "Capabilities", "Pick an area to see its tools and the work that shipped with them.")
    for i, (group, _) in enumerate(STACK):
        on = i == 0
        tab = b.frame(f, f"tab {group}", col_x(i * 3), y, span(3), 72, fill=t["accent"] if on else "none",
                      stroke=t["ink"], strokeWeight=1.5, strokeAlign="inside")
        b.text(tab, f"4.{i + 1}", 16, 14, size=11, family=MONO, color=t["on_accent"] if on else t["gray"])
        helv(b, tab, group, 16, 34, t, size=22, weight=700, color=t["on_accent"] if on else t["ink"])
    ly = y + 110
    for j, it in enumerate(STACK[0][1]):
        ry = ly + j * 64
        rule(b, f, t, col_x(0), ry, span(5), soft=j > 0)
        helv(b, f, it, col_x(0), ry + 14, t, size=28, weight=700, tracking=-0.5)
        mono(b, f, col_x(3), ry + 26, "Daily" if it in CORE else "Regular", t,
             color=t["accent_text"] if it in CORE else None)
        mono(b, f, col_x(4), ry + 26, f"Since {SINCE[it]}", t, w=95, align="right")
    rule(b, f, t, col_x(0), ly + 5 * 64, span(5))
    mono(b, f, col_x(6), ly - 4, "Shipped with these*", t, color=t["accent_text"])
    cards = [(WORK_ROWS[0][4], "Fintract Global", "Next.js · TypeScript"),
             (WORK_ROWS[1][4], "Tuning Thoughts", "React"),
             (WORK_ROWS[3][4], "Lejhro", "Next.js · TypeScript"),
             (PICS / "instaReact-min.png", "InstafakeDetect", "Angular")]
    for k, (img, name, used) in enumerate(cards):
        cx, cy = col_x(6 + (k % 2) * 3), ly + 24 + (k // 2) * 230
        b.image(f, img, cx, cy, span(3), 150, name="shot")
        helv(b, f, name, cx, cy + 162, t, size=18, weight=700)
        mono(b, f, cx, cy + 190, used, t)
    return ly + 24 + 2 * 230 + 80


def cap_f(b, f, t, y):  # compact band, no large heading
    rule(b, f, t, 40, y, 1360, heavy=True)
    mono(b, f, col_x(0), y + 22, "04 — Capabilities", t, color=t["accent_text"])
    helv(b, f, "What I build with", col_x(0), y + 44, t, size=28, weight=700, tracking=-0.5, w=span(3))
    for gi, (group, items) in enumerate(STACK):
        gy = y + 20 + gi * 52
        if gi:
            rule(b, f, t, col_x(3), gy - 8, 1400 - col_x(3), soft=True)
        mono(b, f, col_x(3), gy + 10, group, t)
        row = b.stack(f, "chips", col_x(5), gy, gap=8)
        for it in items:
            chip(b, row, it, t, on=it in CORE)
    end = y + 20 + len(STACK) * 52
    rule(b, f, t, col_x(3), end - 8, 1400 - col_x(3))
    return end + 100


K_OPTS = [("A", cap_a, "four columns (current)"), ("B", cap_b, "proof matrix"), ("C", cap_c, "type wall"),
          ("D", cap_d, "layered stack"), ("E", cap_e, "tabs + shipped work"), ("F", cap_f, "compact chip band")]


def build(png_dir: Path) -> B:
    b = B()
    b.load_font(FONTS / FONT[1])
    frames = []
    b.page("01 · Full page — no Lab section", "#C6C9C2")
    frames.append(("page-oled", full_page(b, D, 0, "Full page · OLED")))
    frames.append(("page-light", full_page(b, L, 1520, "Full page · light")))
    b.page("02 · K — Capabilities options", "#C6C9C2")
    for i, (code, fn, note) in enumerate(K_OPTS):
        frames.append((f"cap-{code}", frame_for(b, D, i * 1520, f"Capabilities · {code} — {note}", fn)))
    png_dir.mkdir(parents=True, exist_ok=True)
    for name, ref in frames:
        b.add("file.export", ids=ids(ref), format="png", scale=1, path=str(png_dir / f"{name}.png"))
    return b


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    build(HERE / "exports-f-v9").dump(OUT / "f-v9.json")
    print(OUT / "f-v9.json")
