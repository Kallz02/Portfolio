"""Final design — Direction F (Swiss grid). Source of truth for the SvelteKit build.

Pages in portfolio.figcraft:
  01 Desktop — OLED (default theme)       02 Desktop — light (toggle)
  03 Interaction — tool → project          04 Mobile — timeline

    python3 design/figcraft/build_final.py
    ~/.dsh/crafts/bin/figcraft-cli run design/figcraft/build/final.json --out design/figcraft/portfolio.figcraft

Older rounds import chain: build_f → build_f_more → v4 → v5 → v6 → v7 → v9 → v10 → v11 (kept as libraries).
"""

from __future__ import annotations

from pathlib import Path

from build_f import (MONO, STACK, col_x, head, helv, ids, mono, page_frame, rule, sec_activity, sec_contact,
                     sec_header, sec_hero)
from build_f_v4 import TABS
from build_f_v6 import FONT, sec_projects_p2, sec_timeline_detail
from build_f_v7 import frame_for, mob_c
from build_f_v9 import CORE
from build_f_v10 import CHAR, flow_h, word
from build_f_v11 import D as D11, L as L11, PROJ, note, sec_projects_filtered
from figlib import B

HERE = Path(__file__).resolve().parent
OUT = HERE / "build"
FONTS = HERE / "assets" / "fonts"

L = dict(L11, photo_natural=True)
D = dict(D11, photo_natural=True)
SIZE = 60        # tool names (was 88 in round 11)
GROUP = 34       # group titles (was 11 px mono)


def tool(b, parent, it, t, hover=False):
    n = len(PROJ.get(it, []))
    if not n:
        word(b, parent, it, t, SIZE)
        return len(it) * CHAR * SIZE
    g = b.stack(parent, f"tool {it}", 0, 0, gap=5, cross="min")
    helv(b, g, it, 0, 0, t, size=SIZE, weight=700, tracking=-SIZE * 0.04, line="100%", underline=hover,
         color=t["accent_text"] if hover else (t["ink"] if it in CORE else t["gray"]))
    b.text(g, str(n), 0, 0, size=14, family=MONO, color=t["accent_text"])
    return len(it) * CHAR * SIZE + 18


def sec_capabilities(b, f, t, y, num="01", hover=None):
    y = head(b, f, t, y, num, "Capabilities",
             "Bright = daily, gray = used before. Click a tool to open its project; the small number counts them.")
    for gi, (group, items) in enumerate(STACK):
        rule(b, f, t, 40, y, 1360, heavy=gi == 0)
        b.text(f, f"{num[-1]}.{gi + 1}", col_x(0), y + 26, size=15, family=MONO, color=t["accent_text"])
        helv(b, f, group, col_x(0) + 52, y + 16, t, size=GROUP, weight=700, tracking=-1)
        if hover in items:
            first, more = TABS[PROJ[hover][0]], len(PROJ[hover]) - 1
            hint = f"{hover} → opens {first}" + (f" · +{more} more" if more else "")
            mono(b, f, col_x(6), y + 28, hint, t, color=t["accent_text"], w=690, align="right")
        s = b.stack(f, "wall", col_x(0), y + 76, w=1360, gap=26, wrap=True)
        widths = [tool(b, s, it, t, hover=it == hover) for it in items]
        y += 76 + flow_h([(w, SIZE) for w in widths], 1360, 26) + 34
    rule(b, f, t, 40, y, 1360)
    return y + 110


def full_page(b, t, x0, label):
    f = page_frame(b, label, x0, t, 14000)
    y = sec_header(b, f, t)
    y = sec_hero(b, f, t, y)
    y = sec_capabilities(b, f, t, y, "01")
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
    b.page("01 · Desktop — OLED (default)", "#C6C9C2")
    frames.append(("desktop-oled", full_page(b, D, 0, "Desktop · OLED")))
    b.page("02 · Desktop — light", "#C6C9C2")
    frames.append(("desktop-light", full_page(b, L, 0, "Desktop · light")))
    b.page("03 · Interaction — tool → project", "#C6C9C2")
    frames.append(("flow-1-hover", frame_for(b, D, 0, "Flow 1 · hover", lambda b, f, t, y: sec_capabilities(
        b, f, t, note(b, f, t, y, "1 · Hover — name turns green and underlines; row hint names the project it opens"),
        hover="Python"))))
    frames.append(("flow-2-click", frame_for(b, D, 1520, "Flow 2 · after click", lambda b, f, t, y:
        sec_projects_filtered(b, f, t, note(b, f, t, y, "2 · Click — page scrolls to Projects; first match open, "
                                                        "other matches lit, the rest dimmed"), "02", "Python"))))
    b.page("04 · Mobile — timeline", "#C6C9C2")
    frames.append(("mobile-timeline-oled", mob_c(b, D, 0)))
    frames.append(("mobile-timeline-light", mob_c(b, L, 460)))
    png_dir.mkdir(parents=True, exist_ok=True)
    for name, ref in frames:
        b.add("file.export", ids=ids(ref), format="png", scale=1, path=str(png_dir / f"{name}.png"))
    return b


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    build(HERE / "exports").dump(OUT / "final.json")
    print(OUT / "final.json")
