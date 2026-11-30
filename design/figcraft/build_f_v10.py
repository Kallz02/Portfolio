"""Direction F, round 10: Capabilities option C (type wall) chosen; seven sizing / layout variations in the same
style — names set large, daily tools bright, the rest gray. Drawn in OLED, the default theme.

    python3 design/figcraft/build_f_v10.py
    figcraft-cli run design/figcraft/build/f-v10.json --out design/figcraft/portfolio-f-round10.figcraft
"""

from __future__ import annotations

from pathlib import Path

from build_f import MONO, STACK, col_x, head, helv, ids, mono, rule, span
from build_f_v6 import FONT
from build_f_v7 import frame_for
from build_f_v9 import CORE, D, cap_c
from figlib import B

HERE = Path(__file__).resolve().parent
OUT = HERE / "build"
FONTS = HERE / "assets" / "fonts"
NOTE = "Bright = what I use daily. Gray = shipped with before.*"
CHAR = 0.47  # average glyph width / font size for Rethink Sans Bold at -4% tracking (measured on round 9)


def word(b, parent, text, t, size, color=None):
    return helv(b, parent, text, 0, 0, t, size=size, weight=700, tracking=-size * 0.04, line="100%",
                color=color or (t["ink"] if text in CORE else t["gray"]))


def flow_h(boxes, w, gap):
    """Height of a wrapping row of (width, height) boxes — greedy, like auto-layout wrap."""
    total, cur, line_h = 0, None, 0
    for bw, bh in boxes:
        if cur is not None and cur + gap + bw > w:
            total += line_h + gap
            cur, line_h = None, 0
        cur = bw if cur is None else cur + gap + bw
        line_h = max(line_h, bh)
    return total + line_h


def wall(b, f, t, x, y, w, items, size_of, gap, cross=None):
    s = b.stack(f, "wall", x, y, w=w, gap=gap, wrap=True, cross=cross)
    for it in items:
        word(b, s, it, t, size_of(it))
    return flow_h([(len(it) * CHAR * size_of(it), size_of(it)) for it in items], w, gap)


def group_label(b, f, t, x, y, gi, group, size=22):
    b.text(f, f"4.{gi + 1}", x, y, size=15, family=MONO, color=t["accent_text"])
    helv(b, f, group, x, y + 24, t, size=size, weight=700)


# C2 — larger type, label above, full width ---------------------------------

def c2(b, f, t, y):
    y = head(b, f, t, y, "04", "Capabilities", NOTE)
    for gi, (group, items) in enumerate(STACK):
        rule(b, f, t, 40, y, 1360, heavy=gi == 0)
        mono(b, f, col_x(0), y + 18, f"4.{gi + 1} — {group}", t, color=t["accent_text"])
        y += 52 + wall(b, f, t, col_x(0), y + 48, 1360, items, lambda _: 88, 32) + 36
    rule(b, f, t, 40, y, 1360)
    return y + 110


# C3 — 2 x 2 grid, one name per line ------------------------------------------

def c3(b, f, t, y):
    y = head(b, f, t, y, "04", "Capabilities", NOTE)
    for r in range(2):
        tallest = 0
        for c in range(2):
            gi = r * 2 + c
            group, items = STACK[gi]
            x = col_x(c * 6)
            rule(b, f, t, x, y, span(6), heavy=True)
            group_label(b, f, t, x, y + 18, gi, group, size=28)
            col = b.stack(f, "list", x, y + 92, gap=8, vertical=True)
            for it in items:
                word(b, col, it, t, 48)
            tallest = max(tallest, 92 + len(items) * 56)
        y += tallest + 40
    return y + 70


# C4 — one continuous paragraph, groups marked inline ---------------------------

def c4(b, f, t, y):
    y = head(b, f, t, y, "04", "Capabilities", NOTE)
    rule(b, f, t, 40, y, 1360, heavy=True)
    s = b.stack(f, "paragraph", col_x(0), y + 30, w=1360, gap=18, wrap=True)
    boxes = []
    for gi, (group, items) in enumerate(STACK):
        lab = f"4.{gi + 1} {group}"
        b.text(s, lab, 0, 0, size=13, family=MONO, color=t["accent_text"], upper=True)
        boxes.append((len(lab) * 8.4, 64))
        for k, it in enumerate(items):
            last = k == len(items) - 1
            pair = s if last else b.stack(s, "word + slash", 0, 0, gap=18)  # keeps "/" off the start of a line
            word(b, pair, it, t, 64)
            if not last:
                word(b, pair, "/", t, 64, color=t["soft"])
            boxes.append((len(it) * CHAR * 64 + (0 if last else 38), 64))
    y += 30 + flow_h(boxes, 1360, 18) + 40
    rule(b, f, t, 40, y, 1360)
    return y + 110


# C5 — size by use: daily tools big, the rest small ------------------------------

def c5(b, f, t, y):
    y = head(b, f, t, y, "04", "Capabilities", "Size = how often I use it. Big and bright = daily.*")
    size_of = lambda it: 104 if it in CORE else 40
    for gi, (group, items) in enumerate(STACK):
        rule(b, f, t, 40, y, 1360, heavy=gi == 0)
        group_label(b, f, t, col_x(0), y + 22, gi, group)
        y += 52 + wall(b, f, t, col_x(2), y + 26, span(10), items, size_of, 28, cross="baseline")
    rule(b, f, t, 40, y, 1360)
    return y + 110


# C6 — ticker rows that bleed off the page edge -----------------------------------

def c6(b, f, t, y):
    y = head(b, f, t, y, "04", "Capabilities", "Each row drifts sideways as you scroll; rows alternate direction.*")
    for gi, (group, items) in enumerate(STACK):
        ry = y + gi * 168
        rule(b, f, t, 40, ry, 1360, heavy=gi == 0)
        group_label(b, f, t, col_x(0), ry + 22, gi, group)
        band = b.frame(f, "ticker", col_x(2), ry + 20, 1440 - col_x(2), 132, clip=True)
        row = b.stack(band, "row", -180 if gi % 2 else 0, 10, gap=36)
        for k, it in enumerate(items * 2):
            if k:
                word(b, row, "/", t, 112, color=t["accent_text"])
            word(b, row, it, t, 112)
    y += len(STACK) * 168
    rule(b, f, t, 40, y, 1360)
    mono(b, f, col_x(2), y + 16, "← → Motion off when the device asks for reduced motion", t)
    return y + 120


# C7 — four columns, names stacked -------------------------------------------------

def c7(b, f, t, y):
    y = head(b, f, t, y, "04", "Capabilities", NOTE)
    for gi, (group, items) in enumerate(STACK):
        x = col_x(gi * 3)
        rule(b, f, t, x, y, span(3), heavy=True)
        group_label(b, f, t, x, y + 18, gi, group)
        col = b.stack(f, "list", x, y + 84, gap=6, vertical=True)
        for it in items:
            word(b, col, it, t, 40)
    return y + 84 + max(len(i) for _, i in STACK) * 46 + 110


C_OPTS = [("C1", cap_c, "row per group, 52 px (round 9)"), ("C2", c2, "88 px, label above, full width"),
          ("C3", c3, "2 × 2 grid, one name per line"), ("C4", c4, "one continuous paragraph"),
          ("C5", c5, "size by use"), ("C6", c6, "ticker rows bleeding off the edge"),
          ("C7", c7, "four columns, names stacked")]


def build(png_dir: Path) -> B:
    b = B()
    b.load_font(FONTS / FONT[1])
    frames = []
    b.page("01 · C — Type wall variations", "#C6C9C2")
    for i, (code, fn, note) in enumerate(C_OPTS):
        frames.append((f"cap-{code}", frame_for(b, D, i * 1520, f"Capabilities · {code} — {note}", fn)))
    png_dir.mkdir(parents=True, exist_ok=True)
    for name, ref in frames:
        b.add("file.export", ids=ids(ref), format="png", scale=1, path=str(png_dir / f"{name}.png"))
    return b


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    build(HERE / "exports-f-v10").dump(OUT / "f-v10.json")
    print(OUT / "f-v10.json")
