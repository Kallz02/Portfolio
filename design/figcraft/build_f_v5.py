"""Direction F, round 5: green + OLED, T2 timeline variations, thumbnail-tab + diagram project variations, fonts.

    python3 design/figcraft/build_f_v5.py
    figcraft-cli run design/figcraft/build/f-v5.json --out design/figcraft/portfolio-f-round5.figcraft
"""

from __future__ import annotations

from pathlib import Path

from build_f import LOGO, MONO, arch_diagram, btn, col_x, dl, head, helv, ids, mono, page_frame, palette, rule, span, year_x
from build_f_more import DATES, ENTRIES, bar, scheme_hero
from build_f_v4 import (FONT_KEEP, FONT_NEW, IF, arch_vertical, clients_row, font_board, milestones, numbered, pa3,
                        t2_gantt_focus, tabs_thumbs, themed)
from figlib import B, shadow

HERE = Path(__file__).resolve().parent
OUT = HERE / "build"
FONTS = HERE / "assets" / "fonts"

# ---------------------------------------------------------------------------
# Greens (light) paired with OLED dark
# ---------------------------------------------------------------------------

def oled(name, accent, on="#000000"):
    return palette(f"OLED · {name}", "#000000", "#0C0C0C", "#F2F2F0", "#8C8C88", "#222222", accent, on, dark=True)


GREENS = [
    (palette("Forest", "#E9E9E2", "#F4F4EE", "#0F1610", "#7F857F", "#D0D3CA", "#1F6B3B", "#F4F4EE"),
     oled("Forest", "#45C46B")),
    (palette("Racing Green", "#EEEDE7", "#F7F6F1", "#0F1411", "#84837C", "#D6D3CA", "#0F5132", "#F7F6F1"),
     oled("Racing Green", "#3FB56A")),
    (palette("Signal Green", "#EDEEE9", "#F7F8F3", "#0E0E0E", "#84857F", "#D5D7CF", "#00A443", "#0E0E0E",
             accent_text="#007A32"), oled("Signal Green", "#00E05A")),
    (palette("Kelly Green", "#EDEEEA", "#F7F7F4", "#0F120F", "#83867F", "#D4D7CF", "#2E8B3A", "#F7F7F4"),
     oled("Kelly Green", "#57D364")),
    (palette("Moss", "#EEEDE6", "#F7F6F0", "#13150F", "#86857C", "#D7D4C8", "#55791F", "#F7F6F0"),
     oled("Moss", "#A6D45A")),
]
BASE_LIGHT, BASE_DARK = GREENS[0]  # provisional preview palette until a green is chosen
BASE_FONT = "Schibsted Grotesk"     # provisional preview font until a font is chosen


def base(t=None):
    return themed(t or BASE_LIGHT, BASE_FONT, 252)


# ---------------------------------------------------------------------------
# Timeline — T2 family
# ---------------------------------------------------------------------------

SEL = 2023
SUMMER = ["Fintract Global", "Lejhro", "Zealyug"]


def strip(b, f, t, ax0, ax1, y, h=70, size=34, sel=SEL, band_h=0, counts=False):
    cw = (ax1 - ax0) / 10
    dens = {2017: 1, 2018: 2, 2019: 1, 2020: 2, 2021: 1, 2022: 2, 2023: 4, 2024: 2, 2025: 2, 2026: 1}
    for i, yr in enumerate(range(2017, 2027)):
        cx = ax0 + i * cw
        act = yr == sel
        if act:
            b.rect(f, "sel", cx, y, cw, h, fill=t["accent"])
            if band_h:
                b.rect(f, "sel band", cx, y + h, cw, band_h, fill=t["accent"], opacity=0.12)
        helv(b, f, str(yr), cx + 10, y + (h - size) / 2 - 2, t, size=size, weight=700, tracking=-size * 0.045,
             color=t["on_accent"] if act else t["ink"])
        if counts:
            for k in range(dens[yr]):
                b.rect(f, "dens", cx + 10 + k * 12, y + h - 16, 8, 8,
                       fill=t["on_accent"] if act else t["gray"])
        b.rect(f, "col", cx, y, 1, h + band_h, fill=t["soft"])
    rule(b, f, t, ax0, y + h, ax1 - ax0, heavy=True)
    return y + h


def gantt(b, f, t, ax0, ax1, y, row_h=64, short=False, sel=SEL, entries=None, logos=True):
    entries = entries or ENTRIES
    for i, (org, role, s, e, lg, kind, cur, det) in enumerate(entries):
        ry = y + i * row_h
        bx0, bx1 = year_x(s, ax0, ax1, 2017.0, 2027.0), year_x(e, ax0, ax1, 2017.0, 2027.0)
        in_sel = s < sel + 1 and e > sel
        if logos:
            b.image(f, LOGO[lg], bx0 - 40, ry - 1, 32, 32, name="logo", preset="blackAndWhite")
        bar(b, f, t, bx0, ry, max(bx1 - bx0, 14), 30, kind, cur)
        lab = org if short else f"{org} — {role}"
        inside = (bx1 - bx0) > (len(lab) * 7.6 + 24)
        if inside:
            helv(b, f, lab, bx0 + 12, ry + 7, t, size=14, weight=500,
                 color=t["on_accent"] if cur else (t["ink"] if kind == "edu" else t["bg"]))
        else:
            helv(b, f, lab, max(bx1, bx0 + 14) + 10, ry + 7, t, size=14, weight=700 if in_sel else 500,
                 color=t["ink"] if in_sel else t["gray"])
    return y + len(entries) * row_h


def entry(org):
    return next(x for x in ENTRIES if x[0] == org)


def year_cards(b, f, t, y, orgs=SUMMER):
    for i, org in enumerate(orgs):
        e = entry(org)
        cx = col_x(i * 4)
        rule(b, f, t, cx, y, span(4), heavy=True)
        b.image(f, LOGO[e[4]], cx, y + 24, 56, 56, name="logo", preset="blackAndWhite")
        mono(b, f, cx + 76, y + 24, DATES[org], t, color=t["accent_text"] if e[6] else None)
        helv(b, f, e[1], cx + 76, y + 44, t, size=22, weight=700, tracking=-0.5)
        helv(b, f, org, cx + 76, y + 74, t, size=15, color=t["gray"])
        helv(b, f, e[7], cx, y + 108, t, size=15, weight=500)
    return y + 150


def t2a_side(b, t, x0):
    f = page_frame(b, "Timeline · T2a — Strip + Gantt + side detail", x0, t, 2000)
    y = head(b, f, t, 40, "03", "Timeline", "T2a — strip and Gantt on the left; the picked year's story in a right-hand column.")
    ax0, ax1 = col_x(0) + 48, col_x(8) - 20
    y1 = strip(b, f, t, ax0, ax1, y, h=60, size=24, band_h=470)
    gy = gantt(b, f, t, ax0, ax1, y1 + 24, row_h=58, short=True)
    milestones(b, f, t, ax0, ax1, gy + 4, label=False)
    rx, rw = col_x(8) + 20, 1400 - col_x(8) - 20
    rule(b, f, t, rx, y, rw, heavy=True)
    helv(b, f, "2023", rx, y + 14, t, size=96, weight=700, tracking=-6, color=t["accent_text"])
    helv(b, f, "Three roles began in one summer — in the 3rd year of the M.Tech.", rx, y + 120, t, size=17,
         weight=500, w=rw, line="140%")
    cy = y + 200
    for org in SUMMER:
        e = entry(org)
        rule(b, f, t, rx, cy, rw, soft=True)
        b.image(f, LOGO[e[4]], rx, cy + 16, 44, 44, name="logo", preset="blackAndWhite")
        mono(b, f, rx + 60, cy + 14, DATES[org], t, color=t["accent_text"] if e[6] else None, size=10)
        helv(b, f, e[1], rx + 60, cy + 32, t, size=18, weight=700)
        helv(b, f, f"{org} · {e[7]}", rx + 60, cy + 58, t, size=13, color=t["gray"], w=rw - 60)
        cy += 96
    rule(b, f, t, rx, cy, rw)
    b.add("node.set", ids=ids(f), props={"height": max(gy + 60, cy) + 60})
    return f


def t2b_density(b, t, x0):
    f = page_frame(b, "Timeline · T2b — Density strip + grouped Gantt + detail table", x0, t, 2000)
    y = head(b, f, t, 40, "03", "Timeline", "T2b — year cells show how busy each year was; lanes grouped; details as a table.")
    ax0, ax1 = col_x(2), 1400
    y1 = strip(b, f, t, ax0, ax1, y, h=86, size=30, band_h=0, counts=True)
    mono(b, f, col_x(0), y + 30, "Pick a year", t)
    gy = y1 + 20
    for lane, items in [("Work", [e for e in ENTRIES if e[5] == "work"][::-1]),
                        ("Education", [e for e in ENTRIES if e[5] == "edu"][::-1])]:
        helv(b, f, lane, col_x(0), gy + 6, t, size=20, weight=700)
        gy = gantt(b, f, t, ax0, ax1, gy, row_h=50, short=True, entries=items, logos=False)
        rule(b, f, t, 40, gy, 1360, soft=True)
        gy += 14
    kx = year_x(SEL, ax0, ax1, 2017.0, 2027.0)
    b.rect(f, "sel band", kx, y1, (ax1 - ax0) / 10, gy - y1, fill=t["accent"], opacity=0.12)
    ty = gy + 40
    rule(b, f, t, 40, ty, 1360, heavy=True)
    helv(b, f, "2023", col_x(0), ty + 16, t, size=40, weight=700, tracking=-2, color=t["accent_text"])
    for lab, ci in [("Role", 2), ("Company", 5), ("Dates", 7), ("Stack", 9)]:
        mono(b, f, col_x(ci), ty + 30, lab, t)
    rows = [entry(o) for o in SUMMER] + [entry("VIT Vellore")]
    for i, e in enumerate(rows):
        ry = ty + 80 + i * 56
        rule(b, f, t, col_x(2), ry, 1400 - col_x(2), soft=i > 0)
        helv(b, f, e[1], col_x(2), ry + 18, t, size=17, weight=700)
        helv(b, f, e[0], col_x(5), ry + 18, t, size=16)
        b.text(f, DATES[e[0]], col_x(7), ry + 21, size=12, family=MONO, color=t["accent_text"] if e[6] else t["gray"],
               upper=True)
        helv(b, f, e[7], col_x(9), ry + 18, t, size=15, weight=500, w=span(3))
    end = ty + 80 + len(rows) * 56
    rule(b, f, t, col_x(2), end, 1400 - col_x(2))
    b.add("node.set", ids=ids(f), props={"height": end + 60})
    return f


def t2c_scrubber_below(b, t, x0):
    f = page_frame(b, "Timeline · T2c — Gantt + range scrubber below", x0, t, 2000)
    y = head(b, f, t, 40, "03", "Timeline", "T2c — select a range (not just a year) on a scrubber under the Gantt.")
    ax0, ax1 = col_x(0) + 60, 1400
    for yr in range(2017, 2027):
        xx = year_x(yr, ax0, ax1, 2017.0, 2027.0)
        helv(b, f, str(yr), xx + 6, y, t, size=15, weight=700, color=t["accent_text"] if yr == 2026 else t["ink"])
        b.rect(f, "col", xx, y + 26, 1, 520, fill=t["soft"])
    rule(b, f, t, ax0, y + 26, ax1 - ax0)
    r0, r1 = year_x(2023 + 4 / 12, ax0, ax1, 2017.0, 2027.0), year_x(2023 + 8 / 12, ax0, ax1, 2017.0, 2027.0)
    b.rect(f, "range band", r0, y + 26, r1 - r0, 470, fill=t["accent"], opacity=0.13)
    gy = gantt(b, f, t, ax0, ax1, y + 50, row_h=62)
    sy = gy + 20
    b.rect(f, "track", ax0, sy + 18, ax1 - ax0, 4, fill=t["soft"])
    for yr in range(2017, 2027):
        b.rect(f, "tick", year_x(yr, ax0, ax1, 2017.0, 2027.0), sy + 10, 1, 20, fill=t["gray"])
    b.rect(f, "range", r0, sy + 14, r1 - r0, 12, fill=t["accent"])
    for kx in (r0, r1):
        b.rect(f, "knob", kx - 9, sy + 6, 18, 28, fill=t["ink"])
    mono(b, f, r0 - 60, sy + 44, "May 2023", t, color=t["accent_text"])
    mono(b, f, r1 + 6, sy + 44, "Aug 2023", t, color=t["accent_text"])
    dy = sy + 100
    rule(b, f, t, 40, dy, 1360, heavy=True)
    helv(b, f, "Summer 2023", col_x(0), dy + 16, t, size=72, weight=700, tracking=-4, color=t["accent_text"])
    helv(b, f, "Range: May — Aug 2023 · 3 roles · 1 programme", col_x(7), dy + 40, t, size=18, weight=500, w=span(5))
    end = year_cards(b, f, t, dy + 120)
    b.add("node.set", ids=ids(f), props={"height": end + 40})
    return f


def t2d_zoom(b, t, x0):
    f = page_frame(b, "Timeline · T2d — Strip + Gantt + month zoom of the picked year", x0, t, 2400)
    y = head(b, f, t, 40, "03", "Timeline", "T2d — picking a year opens a month-level zoom, so short internships read clearly.")
    ax0, ax1 = col_x(0) + 60, 1400
    y1 = strip(b, f, t, ax0, ax1, y, h=66, size=30, band_h=0)
    gy = gantt(b, f, t, ax0, ax1, y1 + 22, row_h=48, short=True)
    kx = year_x(SEL, ax0, ax1, 2017.0, 2027.0)
    cw = (ax1 - ax0) / 10
    b.rect(f, "sel band", kx, y1, cw, gy - y1, fill=t["accent"], opacity=0.12)
    # zoom connector
    zy = gy + 40
    b.rect(f, "zoom l", kx, gy, 1, 40, fill=t["accent"])
    b.rect(f, "zoom r", kx + cw, gy, 1, 40, fill=t["accent"])
    panel = b.frame(f, "zoom", 40, zy, 1360, 420, fill=t["paper"], stroke=t["accent"], strokeWeight=2, strokeAlign="inside")
    helv(b, panel, "2023, month by month", 24, 20, t, size=28, weight=700, tracking=-1)
    mx0, mx1 = 240, 1340
    mw = (mx1 - mx0) / 12
    for m, lab in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]):
        b.rect(panel, "m", mx0 + m * mw, 80, 1, 320, fill=t["soft"])
        b.text(panel, lab, mx0 + m * mw + 8, 62, size=11, family=MONO, color=t["accent_text"] if 4 <= m <= 7 else t["gray"],
               upper=True)
    rows = [("VIT Vellore", "Year 3 of 5", 0, 12, "vit", "edu", False), ("Fintract Global", "SDE, Tech team", 4, 12, "fg", "work", True),
            ("Lejhro", "Full-stack intern", 4, 8, "lej", "work", False), ("Zealyug", "Frontend intern", 4, 6, "zeal", "work", False)]
    for i, (org, role, m0, m1, lg, kind, cur) in enumerate(rows):
        ry = 100 + i * 74
        b.image(panel, LOGO[lg], 24, ry, 40, 40, name="logo", preset="blackAndWhite")
        helv(b, panel, org, 76, ry + 2, t, size=16, weight=700)
        helv(b, panel, role, 76, ry + 22, t, size=12, color=t["gray"])
        bar(b, panel, t, mx0 + m0 * mw + 2, ry + 6, (m1 - m0) * mw - 4, 28, kind, cur)
        if kind == "work":
            helv(b, panel, f"{m1 - m0} mo" if not cur else "May → ongoing", mx0 + m0 * mw + 12, ry + 12, t, size=12,
                 weight=700, color=t["on_accent"] if cur else t["bg"])
    b.add("node.set", ids=ids(f), props={"height": zy + 480})
    return f


def t2e_annotated(b, t, x0):
    f = page_frame(b, "Timeline · T2e — Strip + annotated Gantt (no cards)", x0, t, 2000)
    y = head(b, f, t, 40, "03", "Timeline", "T2e — the picked year's bars carry their own callouts; everything else dims.")
    ax0, ax1 = col_x(0) + 60, 1400
    y1 = strip(b, f, t, ax0, ax1, y, h=70, size=34, band_h=560)
    gy = gantt(b, f, t, ax0, ax1, y1 + 30, row_h=72, short=True)
    milestones(b, f, t, ax0, ax1, gy + 6, label=False)
    notes = {"Zealyug": ("Frontend intern", "React · Redux · Node.js"), "Lejhro": ("Full-stack intern", "Next.js · Node.js"),
             "Fintract Global": ("SDE, Tech team", "Next.js · Django · MongoDB")}
    order = [e[0] for e in ENTRIES]
    for org, (role, stack_) in notes.items():
        i = order.index(org)
        e = entry(org)
        ry = y1 + 30 + i * 72
        bx1 = year_x(e[3], ax0, ax1, 2017.0, 2027.0)
        bx0 = year_x(e[2], ax0, ax1, 2017.0, 2027.0)
        nx = bx0 - 44 - 24 - 330
        ny = ry - 10
        card = b.frame(f, f"note {org}", nx, ny, 330, 50, fill=t["paper"], stroke=t["ink"], strokeWeight=1,
                       strokeAlign="inside", effects=shadow("#00000022", 0, 8, 16))
        b.text(card, DATES[org], 12, 8, size=10, family=MONO, color=t["accent_text"], upper=True)
        helv(b, card, f"{role} · {stack_}", 12, 24, t, size=13, weight=500, w=310)
        b.rect(f, "leader", nx + 330, ny + 25, 20, 1, fill=t["ink"])
    b.add("node.set", ids=ids(f), props={"height": gy + 80})
    return f


def t2_ref(b, t, x0):
    return t2_gantt_focus(b, t, x0)


# ---------------------------------------------------------------------------
# Projects — thumbnail tabs × diagram hero / split
# ---------------------------------------------------------------------------

def facts(b, f, t, y):
    for i, (k, v) in enumerate([("Role", "Solo"), ("Platform", IF["platform"]), ("Stack", IF["stack"]), ("Links", IF["link"])]):
        cx = col_x(i * 3)
        rule(b, f, t, cx, y, span(3), heavy=True)
        mono(b, f, cx, y + 18, k, t)
        helv(b, f, v, cx, y + 40, t, size=19, weight=700, w=span(3), tracking=-0.3,
             color=t["accent_text"] if k == "Links" else t["ink"])
    return y + 120


def story_two_col(b, f, t, y):
    rule(b, f, t, col_x(0), y, span(6), heavy=True)
    mono(b, f, col_x(0), y + 18, "Overview", t, color=t["accent_text"])
    helv(b, f, IF["overview"], col_x(0), y + 46, t, size=24, weight=500, w=span(6), line="138%", tracking=-0.4)
    rule(b, f, t, col_x(6), y, span(6), heavy=True)
    mono(b, f, col_x(6), y + 18, "What I built*", t, color=t["accent_text"])
    numbered(b, f, t, col_x(6), y + 46, span(6), IF["did"], size=18, gap=50, ruled=True)
    return y + 270


def hero_panel(b, f, t, y, caption_side="left"):
    panel = b.frame(f, "diagram hero", 40, y, 1360, 560, fill=t["paper"], stroke=t["ink"], strokeWeight=1,
                    strokeAlign="inside")
    mono(b, panel, 24, 22, "Architecture", t, color=t["accent_text"])
    arch_diagram(b, panel, t, 300 if caption_side == "left" else 40, 60, 1020)
    cx = 40 if caption_side == "left" else 40 + 1360 - span(6)
    cap = b.frame(f, "caption", cx, y + 560 - 170, span(6), 170, fill=t["accent"])
    mono(b, cap, 24, 22, f"Case 05 — {IF['sector']}", t, color=t["on_accent"])
    helv(b, cap, IF["name"], 22, 52, t, size=68, weight=700, tracking=-3.5, color=t["on_accent"])
    return y + 560


def p1_thumb_hero(b, t, x0):
    f = page_frame(b, "Projects · P1 — Thumbnail tabs + diagram hero", x0, t, 3000)
    y = head(b, f, t, 40, "02", "Projects", "P1 — thumbnail tabs; the architecture is the hero; facts, story, clients below.")
    y = tabs_thumbs(b, f, t, y) + 40
    y = hero_panel(b, f, t, y) + 40
    y = facts(b, f, t, y) + 20
    y = story_two_col(b, f, t, y)
    rule(b, f, t, 40, y, 1360, heavy=True)
    mono(b, f, col_x(0), y + 16, "Clients", t, color=t["accent_text"])
    end = clients_row(b, f, t, 40, y + 50, 1360)
    b.add("node.set", ids=ids(f), props={"height": end + 60})
    return f


def p2_thumb_split(b, t, x0):
    return pa3(b, t, x0)


def p3_dark_hero_split(b, t, x0):
    f = page_frame(b, "Projects · P3 — Thumbnail tabs + inverted diagram hero + split", x0, t, 3000)
    y = head(b, f, t, 40, "02", "Projects", "P3 — the diagram sits on an inverted panel; story left, clients stacked right.")
    y = tabs_thumbs(b, f, t, y) + 40
    inv = dict(t, paper="#141414", ink="#F2F2F0", bg="#0A0A0A", gray="#8C8C88")
    panel = b.frame(f, "inverted hero", 40, y, 1360, 500, fill="#0A0A0A")
    cap = b.frame(panel, "caption", 0, 0, span(6), 150, fill=t["accent"])
    mono(b, cap, 24, 20, f"Case 05 — {IF['sector']}", t, color=t["on_accent"])
    helv(b, cap, IF["name"], 22, 48, t, size=64, weight=700, tracking=-3.2, color=t["on_accent"])
    mono(b, panel, 1100, 26, "Architecture", inv, color=t["accent"], w=236, align="right")
    arch_diagram(b, panel, inv, 300, 170, 1020)
    y += 540
    mono(b, f, col_x(0), y, "Overview", t, color=t["accent_text"])
    helv(b, f, IF["overview"], col_x(0), y + 26, t, size=22, weight=500, w=span(6), line="140%")
    numbered(b, f, t, col_x(0), y + 160, span(6), IF["did"], size=17, gap=46, ruled=True)
    row = b.stack(f, "ctas", col_x(0), y + 360, gap=12)
    btn(b, row, "View on GitHub  ↗", t)
    btn(b, row, "Live demo  ↗", t, primary=False)
    for i, (name, sub, img) in enumerate(IF["clients"]):
        cy = y + i * 150
        b.image(f, img, col_x(7), cy, 240, 135, name=name, stroke=t["ink"], sw=1)
        helv(b, f, name, col_x(7) + 260, cy + 30, t, size=20, weight=700)
        b.text(f, sub, col_x(7) + 260, cy + 60, size=12, family=MONO, color=t["gray"])
    b.add("node.set", ids=ids(f), props={"height": y + 480})
    return f


def p4_reverse_split(b, t, x0):
    f = page_frame(b, "Projects · P4 — Thumbnail tabs + diagram-left split + facts + clients", x0, t, 3000)
    y = head(b, f, t, 40, "02", "Projects", "P4 — diagram leads on the left, story on the right; facts strip and clients underneath.")
    y = tabs_thumbs(b, f, t, y) + 40
    lw = span(7)
    panel = b.frame(f, "diagram", col_x(0), y, lw, 400, fill=t["paper"], stroke=t["ink"], strokeWeight=1, strokeAlign="inside")
    mono(b, panel, 20, 18, "Architecture", t, color=t["accent_text"])
    arch_vertical(b, panel, t, 24, 52, lw - 48)
    rx, rw = col_x(7) + 20, 1400 - col_x(7) - 20
    mono(b, f, rx, y, f"Case 05 — {IF['sector']}", t, color=t["accent_text"])
    helv(b, f, IF["name"], rx, y + 22, t, size=54, weight=700, tracking=-2.6, w=rw)
    helv(b, f, IF["overview"], rx, y + 96, t, size=17, w=rw, line="150%")
    numbered(b, f, t, rx, y + 200, rw, IF["did"], size=15, gap=42, ruled=True)
    y += 440
    y = facts(b, f, t, y) + 10
    rule(b, f, t, 40, y, 1360, heavy=True)
    mono(b, f, col_x(0), y + 16, "Clients", t, color=t["accent_text"])
    end = clients_row(b, f, t, 40, y + 50, 1360)
    b.add("node.set", ids=ids(f), props={"height": end + 60})
    return f


def p5_visual_arch(b, t, x0):
    f = page_frame(b, "Projects · P5 — Thumbnail tabs + visual architecture (screens as nodes)", x0, t, 3000)
    y = head(b, f, t, 40, "02", "Projects", "P5 — the client screenshots are the diagram's nodes; story and highlights below.")
    y = tabs_thumbs(b, f, t, y) + 40
    panel = b.frame(f, "visual hero", 40, y, 1360, 600, fill=t["paper"], stroke=t["ink"], strokeWeight=1, strokeAlign="inside")
    cap = b.frame(panel, "caption", 0, 0, span(5), 140, fill=t["accent"])
    mono(b, cap, 24, 20, f"Case 05 — {IF['sector']}", t, color=t["on_accent"])
    helv(b, cap, IF["name"], 22, 46, t, size=56, weight=700, tracking=-2.8, color=t["on_accent"])
    for i, (name, sub, img) in enumerate(IF["clients"]):
        ny = 170 + i * 140
        b.image(panel, img, 40, ny, 220, 124, name=name, stroke=t["ink"], sw=1)
        helv(b, panel, name, 276, ny + 40, t, size=17, weight=700)
        b.text(panel, sub.split(" ")[0], 276, ny + 66, size=11, family=MONO, color=t["gray"])
        b.rect(panel, "link", 460, ny + 62, 160, 2, fill=t["ink"])
    b.rect(panel, "spine", 620, 232, 2, 282, fill=t["ink"])
    b.rect(panel, "to api", 620, 372, 80, 2, fill=t["ink"])
    helv(b, panel, "→", 690, 357, t, size=24, weight=500)
    api = b.frame(panel, "api", 720, 330, 300, 90, fill=t["accent"])
    helv(b, api, "InstafakeDetect API", 20, 18, t, size=20, weight=700, color=t["on_accent"])
    b.text(api, "REST · predictions", 20, 54, size=12, family=MONO, color=t["on_accent"])
    b.rect(panel, "to model", 1020, 374, 50, 2, fill=t["ink"])
    helv(b, panel, "→", 1060, 359, t, size=24, weight=500)
    mdl = b.frame(panel, "model", 1090, 330, 240, 90, fill=t["ink"])
    helv(b, mdl, "ML model", 20, 18, t, size=20, weight=700, color=t["bg"])
    b.text(mdl, "scikit-learn", 20, 54, size=12, family=MONO, color=t["gray"])
    y += 640
    y = story_two_col(b, f, t, y)
    rule(b, f, t, 40, y, 1360, heavy=True)
    mono(b, f, col_x(0), y + 16, "Highlights", t, color=t["accent_text"])
    for i, hl in enumerate(IF["highlights"]):
        helv(b, f, hl, col_x(i * 4), y + 50, t, size=22, weight=700, tracking=-0.6, w=span(4))
    b.add("node.set", ids=ids(f), props={"height": y + 130})
    return f


# ---------------------------------------------------------------------------


def build(png_dir: Path) -> B:
    b = B()
    for fam, file, hs in FONT_KEEP + FONT_NEW:
        b.load_font(FONTS / file)
    t = base()
    frames = []
    b.page("01 · Colour — greens + OLED pairs", "#C6C9C2")
    for i, (lt, dk) in enumerate(GREENS):
        frames.append((f"green-{i + 1}-light", scheme_hero(b, base(lt), (2 * i) * 1520)))
        frames.append((f"green-{i + 1}-oled", scheme_hero(b, base(dk), (2 * i + 1) * 1520)))
    b.page("02 · Timeline — T2 family", "#C6C9C2")
    for i, (code, fn) in enumerate([("T2", t2_ref), ("T2a", t2a_side), ("T2b", t2b_density), ("T2c", t2c_scrubber_below),
                                    ("T2d", t2d_zoom), ("T2e", t2e_annotated)]):
        frames.append((f"timeline-{code}", fn(b, t, i * 1520)))
    b.page("03 · Projects — thumbnail tabs × diagram", "#C6C9C2")
    for i, (code, fn) in enumerate([("P1", p1_thumb_hero), ("P2", p2_thumb_split), ("P3", p3_dark_hero_split),
                                    ("P4", p4_reverse_split), ("P5", p5_visual_arch)]):
        frames.append((f"projects-{code}", fn(b, t, i * 1520)))
    b.page("04 · OLED in context", "#000000")
    frames.append(("oled-projects-P1", p1_thumb_hero(b, base(BASE_DARK), 0)))
    frames.append(("oled-timeline-T2", t2_ref(b, base(BASE_DARK), 1520)))
    b.page("05 · Fonts", "#C6C9C2")
    frames.append(("fonts-board", font_board(b, t, 0)))
    for i, (fam, file, hs) in enumerate(FONT_KEEP + FONT_NEW):
        frames.append((f"font-{i + 1:02d}", scheme_hero(b, themed(BASE_LIGHT, fam, hs), (i + 1) * 1520,
                                                       label=f"Font · {fam}")))
    png_dir.mkdir(parents=True, exist_ok=True)
    for name, ref in frames:
        b.add("file.export", ids=ids(ref), format="png", scale=1, path=str(png_dir / f"{name}.png"))
    return b


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    build(HERE / "exports-f-v5").dump(OUT / "f-v5.json")
    print(OUT / "f-v5.json")
