"""Direction F — more variations: Timeline A1–A5, Projects A1–A5, 14 colour schemes, 8 fonts.

    python3 design/figcraft/build_f_more.py
    figcraft-cli run design/figcraft/build/f-more.json --out design/figcraft/portfolio-f-variations.figcraft

PNG exports are written to design/figcraft/exports-f-more/ during the run.
"""

from __future__ import annotations

from pathlib import Path

from build_f import (BLUE, EDU_DATES, EDU_TL, FOREST, HELV, INSTAFAKE, LOGO, MONO, NIGHT, OCHRE, PROJECTS, RED,
                     TABS, WORK_DATES, WORK_ROWS, W, btn, col_x, columns, dl, head, helv, ids, mono, page_frame,
                     palette, rule, sec_header, sec_hero, sec_projects_tabs, sec_timeline, span, year_x)
from figlib import PICS, B, shadow

HERE = Path(__file__).resolve().parent
OUT = HERE / "build"
FONTS = HERE / "assets" / "fonts"

# ---------------------------------------------------------------------------
# More colour schemes
# ---------------------------------------------------------------------------

ORANGE = palette("International Orange", "#EEECE7", "#F7F6F2", "#0E0E0E", "#86847E", "#D6D3CC", "#FF4F00",
                 "#0E0E0E", accent_text="#D24100")
VIOLET = palette("Ultraviolet", "#EEEDF1", "#F7F6FA", "#0D0C12", "#85838E", "#D5D3DC", "#5A3FF0", "#F7F6FA")
TEAL = palette("Teal", "#ECEFED", "#F5F7F5", "#0C1211", "#7F8784", "#CFD6D3", "#007F73", "#F5F7F5")
MONO_L = dict(palette("Monochrome", "#F2F2F0", "#FFFFFF", "#111111", "#8A8A86", "#DADAD6", "#111111", "#F2F2F0"),
              tone=False)
NIGHT_RED = palette("Night Red", "#0E0E0E", "#181817", "#EDECE8", "#8A8984", "#2A2A28", "#FF3B2F", "#F6F5F1",
                    dark=True)
MIDNIGHT = palette("Midnight Blue", "#0A0D18", "#121626", "#E8EAF2", "#8A90A6", "#232838", "#4D7CFF", "#F5F7FF",
                   dark=True)
GRAPHITE = palette("Graphite Orange", "#151515", "#1E1E1E", "#EEEEEA", "#8C8C88", "#2C2C2B", "#FF6A1A", "#151515",
                   dark=True)
DEEP_FOREST = palette("Deep Forest", "#0B130F", "#121C17", "#E6EDE8", "#86948C", "#22302A", "#3DDC97", "#0B130F",
                      dark=True)
MONO_D = dict(palette("Mono Dark", "#0C0C0C", "#161616", "#F0F0EC", "#8A8A86", "#2A2A28", "#F0F0EC", "#0C0C0C",
                      dark=True), tone=False)

LIGHTS = [RED, BLUE, OCHRE, FOREST, ORANGE, VIOLET, TEAL, MONO_L]
DARKS = [NIGHT, NIGHT_RED, MIDNIGHT, GRAPHITE, DEEP_FOREST, MONO_D]

# ---------------------------------------------------------------------------
# Fonts (all free for the web except Helvetica Neue)
# ---------------------------------------------------------------------------

FONT_SET = [
    # family, file, hero size, variations, note
    ("Helvetica Neue", None, 268, None, "Reference — licensed, not free for the web"),
    ("Inter Tight", "InterTight.ttf", 268, None, "Closest free Helvetica feel · neutral, crisp"),
    ("Geist", "Geist.ttf", 254, None, "Vercel's grotesk · technical, modern"),
    ("Archivo", "Archivo.ttf", 268, {"wdth": 78}, "Condensed width axis · poster-like Swiss"),
    ("Instrument Sans", "InstrumentSans.ttf", 262, None, "Refined, slightly warm · editorial"),
    ("Schibsted Grotesk", "SchibstedGrotesk.ttf", 252, None, "Newspaper grotesk · confident"),
    ("Space Grotesk", "SpaceGrotesk.ttf", 236, None, "Quirky details · developer personality"),
    ("Bricolage Grotesque", "BricolageGrotesque.ttf", 240, None, "Expressive, characterful · most playful"),
]


def with_font(t, fam, size, fvars):
    return dict(t, font=fam, hero_size=size, font_vars=fvars)


# ---------------------------------------------------------------------------
# Timeline A variations
# ---------------------------------------------------------------------------

ENTRIES = [  # org, role, start, end, logo, kind, current, stack/detail
    ("Chrysalis High", "Class 10 (CBSE)", 2017 + 6 / 12, 2018 + 3 / 12, "ch", "edu", False, "82.8%"),
    ("Delhi Public School", "Class 12 (CBSE) · PCMC", 2018 + 4 / 12, 2020 + 3 / 12, "dps", "edu", False, "88.4%"),
    ("VIT Vellore", "Integrated M.Tech, CSE", 2020 + 7 / 12, 2025 + 6 / 12, "vit", "edu", False, "CGPA 7.35"),
    ("Formi", "Marketing intern", 2022 + 3 / 12, 2022 + 7 / 12, "formi", "work", False, "Growth · Content"),
    ("Zealyug", "Frontend intern", 2023 + 4 / 12, 2023 + 6 / 12, "zeal", "work", False, "React · Redux · Node.js"),
    ("Lejhro", "Full-stack intern", 2023 + 4 / 12, 2023 + 8 / 12, "lej", "work", False, "Next.js · Node.js"),
    ("Fintract Global", "SDE, Tech team", 2023 + 4 / 12, 2026 + 11 / 12, "fg", "work", True,
     "Next.js · Django · MongoDB"),
]
DATES = {**{k: v for k, v in WORK_DATES.items()}, "Chrysalis High": "2017 — 2018",
         "Delhi Public School": "2018 — 2020", "VIT Vellore": "2020 — 2025"}


def bar(b, f, t, x, y, w, h, kind, cur):
    if cur:
        return b.rect(f, "bar", x, y, w, h, fill=t["accent"])
    if kind == "edu":
        return b.rect(f, "bar", x, y, w, h, fill="none", stroke=t["ink"], strokeWeight=2, strokeAlign="inside")
    return b.rect(f, "bar", x, y, w, h, fill=t["ink"])


def tl_a2_gantt(b, t, x0):
    f = page_frame(b, "Timeline · A2 — Gantt + milestones + hover card", x0, t, 1600)
    y = head(b, f, t, 40, "03", "Timeline", "A2 — one axis with month ticks, logos on every bar, graduation milestones.")
    ax0, ax1, y0, y1 = col_x(0) + 60, 1400, 2017.0, 2027.0
    for yr in range(2017, 2027):
        xx = year_x(yr, ax0, ax1, y0, y1)
        helv(b, f, str(yr), xx, y, t, size=40, weight=700, tracking=-2,
             color=t["accent_text"] if yr == 2026 else t["ink"])
        b.rect(f, "year", xx, y + 64, 1, 560, fill=t["soft"])
        for m in range(1, 12):
            b.rect(f, "month", year_x(yr + m / 12, ax0, ax1, y0, y1), y + 64, 1, 8, fill=t["gray"])
    rule(b, f, t, ax0, y + 64, ax1 - ax0)
    for i, (org, role, s, e, lg, kind, cur, det) in enumerate(ENTRIES):
        ry = y + 100 + i * 64
        bx0, bx1 = year_x(s, ax0, ax1, y0, y1), year_x(e, ax0, ax1, y0, y1)
        b.image(f, LOGO[lg], bx0 - 42, ry - 2, 34, 34, name="logo", preset="blackAndWhite")
        bar(b, f, t, bx0, ry, max(bx1 - bx0, 16), 30, kind, cur)
        lab = f"{org} — {role}"
        if bx1 - bx0 > 330:
            helv(b, f, lab, bx0 + 12, ry + 7, t, size=14, weight=500,
                 color=t["on_accent"] if cur else t["ink"] if kind == "edu" else t["bg"])
        else:
            helv(b, f, lab, max(bx1, bx0 + 16) + 12, ry + 7, t, size=14, weight=500)
    my = y + 100 + 7 * 64 + 10
    rule(b, f, t, 40, my, 1360, soft=True)
    mono(b, f, col_x(0), my + 26, "Milestones", t)
    for yr, lab in [(2018 + 3 / 12, "Class 10"), (2020 + 3 / 12, "Class 12"), (2023 + 4 / 12, "First job"),
                    (2025 + 6 / 12, "M.Tech")]:
        xx = year_x(yr, ax0, ax1, y0, y1)
        b.rect(f, "milestone", xx - 8, my + 22, 16, 16, fill=t["accent"], rotation=45)
        mono(b, f, xx + 14, my + 24, lab, t, color=t["ink"])
    # hover card on Fintract
    fx = 1400 - 236
    card = b.frame(f, "hover card", fx, y + 100 + 6 * 64 - 190, 236, 160, fill=t["paper"], stroke=t["ink"],
                   strokeWeight=1.5, strokeAlign="inside", effects=shadow("#00000033", 0, 16, 32))
    mono(b, card, 18, 16, "May 2023 — Present", t, color=t["accent_text"])
    helv(b, card, "Fintract Global", 18, 38, t, size=24, weight=700, tracking=-0.8)
    helv(b, card, "SDE, Tech team", 18, 72, t, size=15, color=t["gray"])
    helv(b, card, "Next.js · Django · MongoDB", 18, 110, t, size=14, weight=500, w=200)
    b.rect(f, "pointer", fx + 120, y + 100 + 6 * 64 - 30, 2, 30, fill=t["ink"])
    b.add("node.set", ids=ids(f), props={"height": my + 90})
    return f


def tl_a3_columns(b, t, x0):
    f = page_frame(b, "Timeline · A3 — Year columns calendar", x0, t, 1600)
    y = head(b, f, t, 40, "03", "Timeline", "A3 — every year is a column; roles and schools span the years they ran.")
    cw = 1360 / 10
    for i, yr in enumerate(range(2017, 2027)):
        cx = 40 + i * cw
        if yr == 2026:
            b.rect(f, "now col", cx, y, cw, 520, fill=t["accent"], opacity=0.12)
        b.rect(f, "col rule", cx, y, 1, 520, fill=t["soft"])
        helv(b, f, str(yr), cx + 12, y + 10, t, size=44, weight=700, tracking=-2.5,
             color=t["accent_text"] if yr == 2026 else t["ink"])
    rule(b, f, t, 40, y + 76, 1360, heavy=True)
    rows = {"Chrysalis High": 0, "VIT Vellore": 0, "Delhi Public School": 1, "Formi": 1, "Fintract Global": 1,
            "Zealyug": 2, "Lejhro": 3}
    for org, role, s, e, lg, kind, cur, det in ENTRIES:
        c0, c1 = int(s) - 2017, int(e - 0.001) - 2017
        cx = 40 + c0 * cw + 6
        wpx = (c1 - c0 + 1) * cw - 12
        ry = y + 96 + rows[org] * 104
        fill = t["accent"] if cur else (t["ink"] if kind == "work" else t["bg"])
        ink = t["on_accent"] if cur else (t["bg"] if kind == "work" else t["ink"])
        card = b.frame(f, f"card {org}", cx, ry, wpx, 92, fill=fill,
                       stroke=t["ink"] if kind == "edu" else None, strokeWeight=1.5 if kind == "edu" else None,
                       strokeAlign="inside" if kind == "edu" else None, clip=True)
        b.text(card, DATES[org], 12, 12, size=10, family=MONO, color=ink, tracking=0.6, upper=True, w=wpx - 24)
        helv(b, card, org, 12, 32, t, size=17, weight=700, color=ink, w=wpx - 24, tracking=-0.4)
        helv(b, card, role, 12, 58, t, size=12, color=ink, w=wpx - 24)
    ly = y + 96 + 4 * 104 + 30
    for i, (lab, fill, st) in enumerate([("Work", t["ink"], None), ("Education", t["bg"], t["ink"]),
                                         ("Current", t["accent"], None)]):
        b.rect(f, "legend", col_x(i * 2), ly, 16, 16, fill=fill, stroke=st, strokeWeight=1.5 if st else None,
               strokeAlign="inside" if st else None)
        mono(b, f, col_x(i * 2) + 24, ly + 2, lab, t)
    b.add("node.set", ids=ids(f), props={"height": ly + 80})
    return f


def tl_a4_scrubber(b, t, x0):
    f = page_frame(b, "Timeline · A4 — Year scrubber + year detail", x0, t, 1600)
    y = head(b, f, t, 40, "03", "Timeline", "A4 — pick a year on the strip; the panel shows everything happening that year.")
    cw = 1360 / 10
    counts = {2017: 1, 2018: 2, 2019: 1, 2020: 2, 2021: 1, 2022: 2, 2023: 4, 2024: 2, 2025: 2, 2026: 1}
    sel = 2023
    for i, yr in enumerate(range(2017, 2027)):
        cx = 40 + i * cw
        act = yr == sel
        if act:
            b.rect(f, "selected", cx, y, cw, 130, fill=t["accent"])
        b.rect(f, "cell rule", cx, y, 1, 130, fill=t["soft"])
        helv(b, f, str(yr), cx + 12, y + 18, t, size=46, weight=700, tracking=-2.5,
             color=t["on_accent"] if act else t["ink"])
        for k in range(counts[yr]):
            b.rect(f, "dot", cx + 14 + k * 16, y + 96, 10, 10,
                   fill=t["on_accent"] if act else (t["accent"] if yr == 2026 else t["gray"]))
    rule(b, f, t, 40, y, 1360, heavy=True)
    rule(b, f, t, 40, y + 130, 1360, heavy=True)
    # track + knob
    b.rect(f, "track", 40, y + 160, 1360, 2, fill=t["soft"])
    kx = 40 + (sel - 2017) * cw
    b.rect(f, "range", kx, y + 158, cw, 6, fill=t["accent"])
    b.rect(f, "knob", kx + cw / 2 - 9, y + 152, 18, 18, fill=t["ink"])
    dy = y + 220
    helv(b, f, "2023", col_x(0) - 4, dy, t, size=150, weight=700, tracking=-9, line="84%",
         color=t["accent_text"])
    helv(b, f, "3 roles started in one summer, in the 3rd year of the M.Tech at VIT Vellore.", col_x(5), dy + 20,
         t, size=24, weight=500, w=span(5), line="130%", tracking=-0.4)
    for i, (sym, fill_, fg) in enumerate([("←  2022", "none", t["ink"]), ("2024  →", t["ink"], t["bg"])]):
        bx = b.stack(f, "pager", col_x(10) + i * 0, dy + 20 + i * 64)
        b.pill(bx, sym, fill=fill_, color=fg, family=t["font"], size=15, weight=500, pad=(14, 18), radius=0,
               stroke=t["ink"] if fill_ == "none" else None, sw=1.5, center=False)
    cy = dy + 200
    for i, org in enumerate(["Fintract Global", "Lejhro", "Zealyug"]):
        e = next(x for x in ENTRIES if x[0] == org)
        cx = col_x(i * 4)
        cur = e[6]
        rule(b, f, t, cx, cy, span(4), heavy=True)
        b.image(f, LOGO[e[4]], cx, cy + 24, 64, 64, name="logo", preset="blackAndWhite")
        mono(b, f, cx + 84, cy + 26, DATES[org], t, color=t["accent_text"] if cur else None)
        helv(b, f, e[1], cx + 84, cy + 46, t, size=24, weight=700, tracking=-0.6)
        helv(b, f, org, cx + 84, cy + 78, t, size=16, color=t["gray"])
        helv(b, f, e[7], cx, cy + 118, t, size=15, weight=500)
        helv(b, f, "Current role →" if cur else "Internship", cx, cy + 148, t, size=14,
             color=t["accent_text"] if cur else t["gray"])
    b.add("node.set", ids=ids(f), props={"height": cy + 230})
    return f


def tl_a5_swimlanes(b, t, x0):
    f = page_frame(b, "Timeline · A5 — Swimlane Gantt per organisation", x0, t, 1600)
    y = head(b, f, t, 40, "03", "Timeline", "A5 — one row per organisation, grouped into work and education.")
    gx0, gx1, y0, y1 = col_x(3), 1400, 2017.0, 2027.0
    for i, yr in enumerate(range(2017, 2027)):
        xx = year_x(yr, gx0, gx1, y0, y1)
        if i % 2 == 0:
            b.rect(f, "year band", xx, y + 30, (gx1 - gx0) / 10, 690, fill=t["ink"], opacity=0.035)
        helv(b, f, str(yr), xx + 8, y, t, size=15, weight=700, color=t["accent_text"] if yr == 2026 else t["ink"])
    rule(b, f, t, 40, y + 30, 1360, heavy=True)
    ry = y + 30
    groups = [("Work", [e for e in ENTRIES if e[5] == "work"][::-1]), ("Education", [e for e in ENTRIES if e[5] == "edu"][::-1])]
    for g, items in groups:
        helv(b, f, g, col_x(0), ry + 18, t, size=22, weight=700, tracking=-0.6)
        mono(b, f, col_x(0) + 130, ry + 24, f"{len(items)}", t, color=t["accent_text"])
        ry += 60
        for org, role, s, e, lg, kind, cur, det in items:
            rule(b, f, t, 40, ry, 1360, soft=True)
            b.image(f, LOGO[lg], col_x(0), ry + 14, 44, 44, name="logo", preset="blackAndWhite")
            helv(b, f, org, col_x(0) + 60, ry + 14, t, size=18, weight=700, tracking=-0.4)
            helv(b, f, role, col_x(0) + 60, ry + 38, t, size=13, color=t["gray"])
            bx0, bx1 = year_x(s, gx0, gx1, y0, y1), year_x(e, gx0, gx1, y0, y1)
            bar(b, f, t, bx0, ry + 30, max(bx1 - bx0, 10), 12, kind, cur)
            mono(b, f, bx0, ry + 12, DATES[org], t, color=t["accent_text"] if cur else None, size=10)
            ry += 72
        rule(b, f, t, 40, ry, 1360)
        ry += 10
    today = year_x(2026 + 10.9 / 12, gx0, gx1, y0, y1)
    b.rect(f, "today", today, y + 30, 2, ry - y - 30, fill=t["accent"])
    mono(b, f, today - 150, ry + 10, "Today — Nov 2026", t, color=t["accent_text"], w=146, align="right")
    b.add("node.set", ids=ids(f), props={"height": ry + 80})
    return f


# ---------------------------------------------------------------------------
# Projects A variations
# ---------------------------------------------------------------------------

P = PROJECTS[0]


def pj_a2_bignum(b, t, x0):
    f = page_frame(b, "Projects · A2 — Big-number tabs + full-bleed case", x0, t, 2000)
    y = head(b, f, t, 40, "02", "Projects", "A2 — oversized numbered tabs; a full-width case with a facts strip.")
    for i, name in enumerate(TABS):
        cx = col_x(i * 2)
        act = i == 0
        helv(b, f, f"0{i + 1}", cx, y, t, size=84, weight=700, tracking=-5,
             color=t["accent_text"] if act else t["soft"])
        helv(b, f, name, cx + 2, y + 92, t, size=15, weight=700 if act else 500,
             color=t["ink"] if act else t["gray"])
        if act:
            b.rect(f, "active bar", cx, y + 124, span(2), 6, fill=t["accent"])
    rule(b, f, t, 40, y + 130, 1360)
    hy = y + 170
    b.image(f, P["hero"], 40, hy, 1360, 600, name="case hero", stroke=t["ink"], sw=1)
    cap = b.frame(f, "caption", 40, hy + 600 - 190, span(6), 190, fill=t["accent"])
    mono(b, cap, 24, 22, f"Case 01 — {P['sector']}", t, color=t["on_accent"])
    helv(b, cap, P["name"], 22, 52, t, size=76, weight=700, tracking=-4, color=t["on_accent"])
    fy = hy + 640
    for i, (k, v) in enumerate([("Role", P["role"]), ("Timeline", P["timeline"]), ("Stack", P["stack"]),
                                ("Link", P["link"])]):
        cx = col_x(i * 3)
        rule(b, f, t, cx, fy, span(3), heavy=True)
        mono(b, f, cx, fy + 18, k, t)
        helv(b, f, v, cx, fy + 40, t, size=20, weight=700, w=span(3), tracking=-0.4,
             color=t["accent_text"] if k == "Link" else t["ink"])
    ty = fy + 150
    rule(b, f, t, col_x(0), ty, span(6), heavy=True)
    mono(b, f, col_x(0), ty + 18, "Overview", t, color=t["accent_text"])
    helv(b, f, P["overview"], col_x(0), ty + 46, t, size=26, weight=500, w=span(6), line="135%", tracking=-0.5)
    rule(b, f, t, col_x(6), ty, span(6), heavy=True)
    mono(b, f, col_x(6), ty + 18, "What I worked on*", t, color=t["accent_text"])
    for j, it in enumerate(P["did"]):
        ry = ty + 46 + j * 52
        r = helv(b, f, f"0{j + 1}   {it}", col_x(6), ry + 12, t, size=20, weight=500)
        b.style(r, 0, 2, textFills=[t["accent_text"]])
        rule(b, f, t, col_x(6), ry + 50, span(6), soft=True)
    b.add("node.set", ids=ids(f), props={"height": ty + 300})
    return f


def pj_a3_thumbtabs(b, t, x0):
    f = page_frame(b, "Projects · A3 — Thumbnail tabs + split case", x0, t, 2000)
    y = head(b, f, t, 40, "02", "Projects", "A3 — tabs carry a thumbnail; case splits story (left) and gallery (right).")
    thumbs = [WORK_ROWS[0][4], WORK_ROWS[1][4], WORK_ROWS[2][4], WORK_ROWS[3][4], PICS / "instaReact-min.png",
              PICS / "websock-min.webp"]
    for i, name in enumerate(TABS):
        cx = col_x(i * 2)
        act = i == 0
        b.image(f, thumbs[i], cx, y, span(2), 110, name="thumb", preset=None if act else "blackAndWhite",
                stroke=t["accent"] if act else t["soft"], sw=4 if act else 1)
        b.text(f, f"0{i + 1}", cx, y + 122, size=11, family=MONO, color=t["accent_text"] if act else t["gray"])
        helv(b, f, name, cx + 30, y + 120, t, size=15, weight=700 if act else 500,
             color=t["ink"] if act else t["gray"])
    rule(b, f, t, 40, y + 160, 1360, heavy=True)
    cy = y + 200
    mono(b, f, col_x(0), cy, f"Case 01 — {P['sector']}  ·  {P['timeline']}", t, color=t["accent_text"])
    helv(b, f, "Fintract\nGlobal", col_x(0) - 4, cy + 24, t, size=110, weight=700, tracking=-6, line="88%")
    helv(b, f, P["overview"], col_x(0), cy + 240, t, size=20, w=span(5), line="145%")
    for j, it in enumerate(P["did"]):
        ry = cy + 370 + j * 44
        rule(b, f, t, col_x(0), ry, span(5), soft=j > 0)
        r = helv(b, f, f"0{j + 1}   {it}", col_x(0), ry + 12, t, size=17, weight=500)
        b.style(r, 0, 2, textFills=[t["accent_text"]])
    row = b.stack(f, "ctas", col_x(0), cy + 570, gap=12)
    btn(b, row, "Visit fintractglobal.com  ↗", t)
    btn(b, row, "Case notes", t, primary=False)
    gx = col_x(6)
    b.image(f, P["hero"], gx, cy, span(6), 380, name="hero", stroke=t["ink"], sw=1)
    b.image(f, P["gallery"], gx, cy + 400, span(3), 230, name="gallery", preset="blackAndWhite", stroke=t["ink"], sw=1)
    st = b.frame(f, "stat", col_x(9), cy + 400, span(3), 230, fill=t["accent"])
    b.text(st, "2023→", 18, 18, size=76, family=t["font"], weight=700, color=t["on_accent"], tracking=-4)
    helv(b, st, "In production since May 2023", 20, 120, t, size=15, color=t["on_accent"], w=span(3) - 40)
    b.add("node.set", ids=ids(f), props={"height": cy + 700})
    return f


def pj_a4_segmented(b, t, x0):
    f = page_frame(b, "Projects · A4 — Segmented control + key figures + accordion", x0, t, 2000)
    y = head(b, f, t, 40, "02", "Projects", "A4 — a segmented control; key figures and an accordion for the story.")
    sw_ = 1360 / 6
    for i, name in enumerate(TABS):
        cx = 40 + i * sw_
        act = i == 0
        b.rect(f, "segment", cx, y, sw_, 60, fill=t["ink"] if act else "none", stroke=t["ink"], strokeWeight=1.5,
               strokeAlign="inside")
        helv(b, f, name, cx, y + 20, t, size=16, weight=700 if act else 500, color=t["bg"] if act else t["ink"],
             w=sw_, align="center")
    cy = y + 100
    b.image(f, P["hero"], col_x(0), cy, span(7), 470, name="hero", stroke=t["ink"], sw=1)
    mono(b, f, col_x(0), cy + 486, "Fig. 2 — fintractglobal.com, open banking landing page", t)
    rx = col_x(7) + 20
    rw = 1400 - rx
    mono(b, f, rx, cy, f"Case 01 — {P['sector']}", t, color=t["accent_text"])
    helv(b, f, P["name"], rx, cy + 22, t, size=52, weight=700, tracking=-2.5, w=rw)
    figs = [("2023", "Started"), ("4", "Core technologies"), ("Web", "Platform")]
    for i, (v, lab) in enumerate(figs):
        fx = rx + i * (rw / 3)
        rule(b, f, t, fx, cy + 100, rw / 3 - 12, heavy=True)
        helv(b, f, v, fx, cy + 112, t, size=52, weight=700, tracking=-3,
             color=t["accent_text"] if i == 0 else t["ink"])
        mono(b, f, fx, cy + 176, lab, t)
    ay = cy + 230
    acc = [("Overview", P["overview"], True), ("What I worked on*", None, False), ("Highlights", None, False),
           ("Links", None, False)]
    for i, (lab, body, open_) in enumerate(acc):
        rule(b, f, t, rx, ay, rw, heavy=i == 0)
        helv(b, f, lab, rx, ay + 18, t, size=20, weight=700)
        helv(b, f, "–" if open_ else "+", rx + rw - 30, ay + 12, t, size=26, weight=500, w=30, align="right",
             color=t["accent_text"] if open_ else t["ink"])
        if open_:
            helv(b, f, body, rx, ay + 56, t, size=16, w=rw, line="150%")
            ay += 150
        else:
            ay += 62
    rule(b, f, t, rx, ay, rw)
    b.add("node.set", ids=ids(f), props={"height": max(ay, cy + 520) + 80})
    return f


def pj_a5_strip(b, t, x0):
    f = page_frame(b, "Projects · A5 — Underline tabs + horizontal gallery", x0, t, 2000)
    y = head(b, f, t, 40, "02", "Projects", "A5 — quiet underline tabs; a horizontal gallery that scrolls sideways.")
    tabs = b.stack(f, "tabs", col_x(0), y, gap=40)
    for i, name in enumerate(TABS):
        act = i == 0
        r = helv(b, tabs, f"0{i + 1} {name}", 0, 0, t, size=20, weight=700 if act else 500,
                 color=t["ink"] if act else t["gray"], underline=act)
        b.style(r, 0, 2, textFills=[t["accent_text"] if act else t["gray"]])
    rule(b, f, t, 40, y + 50, 1360)
    gy = y + 90
    shots = [(P["hero"], 820, None), (P["gallery"], 620, "blackAndWhite"), (PICS / "pro" / "fin2.webp", 520, None)]
    gx = 40
    for img, wpx, pre in shots:
        b.image(f, img, gx, gy, wpx, 440, name="shot", preset=pre, stroke=t["ink"], sw=1)
        gx += wpx + 20
    b.rect(f, "scroll track", 40, gy + 470, 1360, 2, fill=t["soft"])
    b.rect(f, "scroll thumb", 40, gy + 468, 560, 6, fill=t["accent"])
    mono(b, f, 1200, gy + 486, "Drag or scroll  →", t, w=200, align="right")
    my = gy + 540
    for i, (k, v) in enumerate([("Role", P["role"]), ("Timeline", P["timeline"]), ("Stack", P["stack"]),
                                ("Link", P["link"])]):
        cx = col_x(i * 3)
        rule(b, f, t, cx, my, span(3), heavy=True)
        mono(b, f, cx, my + 18, k, t)
        helv(b, f, v, cx, my + 40, t, size=19, weight=500, w=span(3),
             color=t["accent_text"] if k == "Link" else t["ink"])
    ty = my + 140
    helv(b, f, P["name"], col_x(0) - 4, ty, t, size=96, weight=700, tracking=-5)
    helv(b, f, P["overview"], col_x(6), ty + 10, t, size=20, w=span(6), line="145%")
    b.add("node.set", ids=ids(f), props={"height": ty + 180})
    return f


def tl_a1(b, t, x0):
    f = page_frame(b, "Timeline · A1 — Two-lane axis (current)", x0, t, 2000)
    y = sec_timeline(b, f, t, 40)
    b.add("node.set", ids=ids(f), props={"height": y - 60})
    return f


def pj_a1(b, t, x0):
    f = page_frame(b, "Projects · A1 — Tab switcher (current)", x0, t, 2600)
    y = sec_projects_tabs(b, f, t, 40)
    b.add("node.set", ids=ids(f), props={"height": y - 80})
    return f


# ---------------------------------------------------------------------------
# Schemes and fonts
# ---------------------------------------------------------------------------

def scheme_hero(b, t, x0, label=None):
    f = page_frame(b, label or f"Scheme · {t['name']}", x0, t, 1100)
    y = sec_header(b, f, t)
    y = sec_hero(b, f, t, y)
    # swatch strip
    sy = y - 70
    for i, k in enumerate(["bg", "paper", "soft", "gray", "ink", "accent"]):
        b.rect(f, "swatch", col_x(i * 2), sy, span(2), 40, fill=t[k], stroke=t["ink"] if k in ("bg", "paper") else None,
               strokeWeight=1 if k in ("bg", "paper") else None, strokeAlign="inside" if k in ("bg", "paper") else None)
        mono(b, f, col_x(i * 2), sy + 48, f"{k}  {t[k]}", t)
    mono(b, f, col_x(0), sy - 36, f"{t['name']}  ·  {t['font']}", t, color=t["accent_text"], size=13)
    b.add("node.set", ids=ids(f), props={"height": sy + 90})
    return f


def font_board(b, t, x0):
    f = page_frame(b, "Fonts · Specimens", x0, t, 3000)
    y = head(b, f, t, 40, "Aa", "Fonts", "Eight grotesks on the same grid. All are free web fonts except Helvetica Neue.")
    for fam, file, hs, fv, note in FONT_SET:
        rule(b, f, t, 40, y, 1360, heavy=True)
        mono(b, f, col_x(0), y + 18, fam, t, color=t["accent_text"], size=13)
        helv(b, f, note, col_x(0), y + 40, t, size=14, color=t["gray"], w=span(3))
        name = b.text(f, "Akshay Kalathil", col_x(3), y + 10, size=96, family=fam, weight=700, color=t["ink"],
                      tracking=-5)
        if fv:
            b.cmds[-1]["params"]["props"]["fontVariations"] = fv
        b.text(f, "02 Projects · 2018—2026 · 1,248", col_x(3), y + 124, size=30, family=fam, weight=500,
               color=t["ink"], tracking=-0.8)
        b.text(f, "Full-stack developer building web and mobile products with Next.js, Django and Node.js.",
               col_x(3), y + 170, size=17, family=fam, color=t["gray"], w=span(6))
        b.text(f, "Ag", col_x(10), y + 18, size=120, family=fam, weight=300, color=t["accent"], tracking=-4)
        y += 240
    rule(b, f, t, 40, y, 1360)
    b.add("node.set", ids=ids(f), props={"height": y + 60})
    return f


# ---------------------------------------------------------------------------


def build(png_dir: Path) -> B:
    b = B()
    for fam, file, *_ in FONT_SET:
        if file:
            b.load_font(FONTS / file)
    frames = []
    b.page("01 · Timeline — A variations", "#BDBBB4")
    for i, fn in enumerate([tl_a1, tl_a2_gantt, tl_a3_columns, tl_a4_scrubber, tl_a5_swimlanes]):
        frames.append((f"timeline-A{i + 1}", fn(b, RED, i * 1520)))
    b.page("02 · Projects — A variations", "#BDBBB4")
    for i, fn in enumerate([pj_a1, pj_a2_bignum, pj_a3_thumbtabs, pj_a4_segmented, pj_a5_strip]):
        frames.append((f"projects-A{i + 1}", fn(b, RED, i * 1520)))
    b.page("03 · Colour schemes — light", "#BDBBB4")
    for i, p in enumerate(LIGHTS):
        frames.append((f"light-{i + 1}-{p['name'].split()[0].lower()}", scheme_hero(b, p, i * 1520)))
    b.page("04 · Colour schemes — dark", "#050505")
    for i, p in enumerate(DARKS):
        frames.append((f"dark-{i + 1}-{p['name'].split()[0].lower()}", scheme_hero(b, p, i * 1520)))
    b.page("05 · Fonts", "#BDBBB4")
    frames.append(("fonts-board", font_board(b, RED, 0)))
    for i, (fam, file, hs, fv, note) in enumerate(FONT_SET):
        tt = with_font(RED, fam, hs, fv)
        frames.append((f"font-{i + 1}-{fam.split()[0].lower()}", scheme_hero(b, tt, (i + 1) * 1520,
                                                                            label=f"Font · {fam}")))
    png_dir.mkdir(parents=True, exist_ok=True)
    for name, ref in frames:
        b.add("file.export", ids=ids(ref), format="png", scale=1, path=str(png_dir / f"{name}.png"))
    return b


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    build(HERE / "exports-f-more").dump(OUT / "f-more.json")
    print(OUT / "f-more.json")
