"""Direction F (Swiss Grid), detailed: full page, colour schemes and section layout options.

    python3 design/figcraft/build_f.py
    figcraft-cli run design/figcraft/build/f.json --out design/figcraft/portfolio-f-swiss.figcraft

PNG exports of every frame are written to design/figcraft/exports-f/ during the run.
Sample data (GitHub numbers, “what I did” bullets) is marked as such in the design.
"""

from __future__ import annotations

import random
from pathlib import Path

from build_options import EMAIL, PHOTO
from figlib import PICS, STATIC, B, shadow

HERE = Path(__file__).resolve().parent
OUT = HERE / "build"
MONO = "JetBrains Mono"
HELV = "Helvetica Neue"
W = 1440


def ids(ref):
    return [{"$ref": ref, "field": "id"}]


def col_x(i):
    return 40 + i * 115


def span(n):
    return n * 95 + (n - 1) * 20


# ---------------------------------------------------------------------------
# Colour schemes
# ---------------------------------------------------------------------------

def palette(name, bg, paper, ink, gray, soft, accent, on_accent, *, accent_text=None, dark=False):
    return dict(name=name, bg=bg, paper=paper, ink=ink, gray=gray, soft=soft, accent=accent,
                on_accent=on_accent, accent_text=accent_text or accent, dark=dark,
                band=ink, band_ink=bg, font=HELV,
                heat=[soft, accent + "47", accent + "80", accent + "C2", accent])


RED = palette("Signal Red", "#EDECE8", "#F6F5F1", "#0E0E0E", "#85847F", "#D5D3CC", "#D52B1E", "#F6F5F1")
BLUE = palette("Klein Blue", "#F0EFEA", "#F8F7F3", "#0B0B0D", "#84848A", "#D5D4CF", "#1E3FCF", "#F8F7F3")
OCHRE = palette("Bauhaus Ochre", "#ECE8DE", "#F5F2EA", "#121110", "#86827A", "#D6D0C2", "#E3A21A", "#121110",
                accent_text="#9C6A06")
FOREST = palette("Forest", "#E8E8E1", "#F3F3EC", "#0F1712", "#7E857F", "#CFD3CA", "#1E6A46", "#F3F3EC")
NIGHT = palette("Night Acid", "#0D0D0C", "#171716", "#ECEBE6", "#8A8984", "#2A2A27", "#D2F24B", "#0D0D0C",
                dark=True)
PALETTES = [RED, BLUE, OCHRE, FOREST, NIGHT]

# ---------------------------------------------------------------------------
# Content
# ---------------------------------------------------------------------------

LOGO = {k: STATIC / "exp" / v for k, v in {
    "fg": "fg.jpg", "lej": "lej.png", "zeal": "zeal.jpeg", "formi": "formi.png", "vit": "vit.jpg",
    "dps": "dps.png", "ch": "ch.png"}.items()}

WORK_ROWS = [
    ("Fintract Global", "Fintech", "SDE, Tech team", "2023 — Now", PICS / "pro" / "fin2.webp"),
    ("Tuning Thoughts", "Health", "Full-stack", "2023", PICS / "pro" / "tune.webp"),
    ("Zealyug", "Hiring", "Frontend intern", "2023", PICS / "pro" / "zeal.webp"),
    ("Lejhro", "Technology", "Full-stack intern", "2023", PICS / "pro" / "lej1.webp"),
    ("InstafakeDetect", "ML · Side project", "Solo", "Lab", PICS / "instaReact-min.png"),
]

PROJECTS = [
    dict(name="Fintract Global", sector="Fintech", role="SDE, Tech team", timeline="May 2023 — Present",
         platform="Web", stack="Next.js · Django · Node.js · MongoDB", link="fintractglobal.com ↗",
         overview="Fintract Global builds open banking products that help businesses accelerate growth, "
                  "strengthen their market and grow transaction volume.",
         did=["Product screens and flows in Next.js", "Django services and REST APIs",
              "Data models and queries in MongoDB", "Releases, fixes and performance work"],
         highlights=["Open banking product line", "Customer-facing marketing site", "In production since 2023"],
         hero=PICS / "pro" / "fin2.webp", gallery=PICS / "pro" / "fin1.webp", since="2023→",
         since_note="In production since May 2023"),
    dict(name="Tuning Thoughts", sector="Health", role="Full-stack developer", timeline="2023",
         platform="Web", stack="React · Node.js", link="tuning-thoughts.com ↗",
         overview="Website and content platform for an alternative-medicine practice: classes, products, "
                  "testimonials and interviews.",
         did=["Content-driven React front end", "Node.js API for classes and products", "Responsive layouts",
              "Deployment and handover"],
         highlights=["Interviews and articles", "Classes and product pages", "Bilingual content"],
         hero=PICS / "pro" / "tune.webp", gallery=PICS / "pro" / "tune.webp", since="2023",
         since_note="Delivered in 2023"),
]

INSTAFAKE = dict(name="InstafakeDetect", sector="ML · Side project", role="Solo — model, API and clients",
                 timeline="Side project", platform="API · Web · Android",
                 stack="Python · scikit-learn · React · Angular · Android", link="GitHub ↗   Live ↗",
                 overview="A machine-learning API that flags fake Instagram accounts, with three clients built "
                          "on top of it: React, Angular and Android.")

TABS = ["Fintract Global", "Tuning Thoughts", "Zealyug", "Lejhro", "InstafakeDetect", "WS Ball Game"]

WORK_TL = [  # name, role, start, end, logo, stack, current
    ("Fintract Global", "SDE, Tech team", 2023 + 4 / 12, 2026 + 11 / 12, "fg", ["Next.js", "Django", "MongoDB"], True),
    ("Lejhro", "Full-stack intern", 2023 + 4 / 12, 2023 + 8 / 12, "lej", ["Next.js", "Node.js"], False),
    ("Zealyug", "Frontend intern", 2023 + 4 / 12, 2023 + 6 / 12, "zeal", ["React", "Redux", "Node.js"], False),
    ("Formi", "Marketing intern", 2022 + 3 / 12, 2022 + 7 / 12, "formi", ["Growth", "Content"], False),
]
WORK_DATES = {"Fintract Global": "May 2023 — Present", "Lejhro": "May — Aug 2023", "Zealyug": "May — Jun 2023",
              "Formi": "Apr — Jul 2022"}
EDU_TL = [  # school, programme, start, end, logo, detail
    ("VIT Vellore", "Integrated M.Tech, Computer Science", 2020 + 7 / 12, 2025 + 6 / 12, "vit",
     "CGPA 7.35 (tentative)"),
    ("Delhi Public School, Whitefield", "Class 12 (CBSE) · PCMC", 2018 + 4 / 12, 2020 + 3 / 12, "dps", "88.4%"),
    ("Chrysalis High, Whitefield", "Class 10 (CBSE)", 2017 + 6 / 12, 2018 + 3 / 12, "ch", "82.8%"),
]
EDU_DATES = {"VIT Vellore": "2020 — 2025", "Delhi Public School, Whitefield": "2018 — 2020",
             "Chrysalis High, Whitefield": "2018"}

STACK = [
    ("Frontend", ["Next.js", "React", "TypeScript", "SvelteKit", "Angular"]),
    ("Backend", ["Node.js", "Django", "Postgres", "MySQL", "MongoDB"]),
    ("Mobile", ["Kotlin", "Jetpack Compose", "Java"]),
    ("Infra & ML", ["Docker", "Kubernetes", "AWS", "Linux", "Python", "scikit-learn"]),
]
SIDE = [
    ("Ig", "ML · API", "InstafakeDetect", "API that flags fake Instagram accounts, with Angular and Android clients.", "Code ↗   Live ↗"),
    ("Ws", "Realtime", "WebSocket Ball Game", "A small multiplayer game over WebSockets.", "Code ↗   Live ↗"),
    ("sh", "Tooling", "arch_setup.sh", "One script that sets up my Arch dev environment.", "Code ↗"),
    ("Ak", "Web", "This portfolio", "SvelteKit 5, prerendered on Cloudflare Pages.", "Code ↗"),
]


# ---------------------------------------------------------------------------
# Primitives
# ---------------------------------------------------------------------------

def mono(b, parent, x, y, text, t, color=None, w=None, align=None, size=11):
    return b.text(parent, text, x, y, size=size, family=MONO, color=color or t["gray"], tracking=0.6, upper=True,
                  w=w, align=align)


def helv(b, parent, text, x, y, t, size=17, weight=None, color=None, **kw):
    return b.text(parent, text, x, y, size=size, family=t["font"], weight=weight, color=color or t["ink"], **kw)


def btn(b, parent, label, t, primary=True, size=15):
    if primary:
        return b.pill(parent, label, fill=t["accent"], color=t["on_accent"], family=t["font"], size=size, weight=500,
                      pad=(16, 24), radius=0, center=False)
    return b.pill(parent, label, fill="none", color=t["ink"], family=t["font"], size=size, weight=500,
                  pad=(16, 24), radius=0, stroke=t["ink"], sw=1.5, center=False)


def rule(b, f, t, x, y, w, heavy=False, soft=False):
    b.rect(f, "rule", x, y, w, 2 if heavy else 1, fill=t["soft"] if soft else t["ink"])


def columns(b, f, t, h):
    for i in range(12):
        b.rect(f, "column", col_x(i), 0, 95, h, fill=t["ink"], opacity=0.045 if t["dark"] else 0.028)


def head(b, f, t, y, num, title, note):
    rule(b, f, t, 40, y, 1360, heavy=True)
    b.text(f, num, col_x(0) - 6, y + 16, size=120, family=t["font"], weight=700, color=t["accent"], tracking=-6, line="90%")
    b.text(f, title, col_x(2), y + 16, size=120, family=t["font"], weight=700, color=t["ink"], tracking=-6, line="90%")
    helv(b, f, note, col_x(9), y + 26, t, size=15, color=t["gray"], w=span(3), line="140%")
    return y + 180


def portrait(b, f, t, x, y, w, h):
    if t.get("photo_natural"):  # final design: full-colour photo, no tone
        return b.image(f, PHOTO, x, y, w, h, name="portrait", filters={"contrast": 0.1})
    return b.image(f, PHOTO, x, y, w, h, name="portrait", preset="blackAndWhite", filters={"contrast": 0.45},
                   tone=t["accent"] if t.get("tone", True) else None, tone_blend="multiply",
                   tone_opacity=0.85 if not t["dark"] else 0.7)


def dl(b, f, t, x, y, w, rows, label_w=110, size=15, row_h=52):
    for i, (k, v) in enumerate(rows):
        ry = y + i * row_h
        rule(b, f, t, x, ry, w, soft=i > 0)
        mono(b, f, x, ry + 18, k, t)
        helv(b, f, v, x + label_w, ry + 15, t, size=size, weight=500, w=w - label_w,
             color=t["accent_text"] if v.endswith("↗") else t["ink"])
    rule(b, f, t, x, y + len(rows) * row_h, w)
    return y + len(rows) * row_h


def year_x(yr, x0, x1, y0, y1):
    return x0 + (yr - y0) * (x1 - x0) / (y1 - y0)


# ---------------------------------------------------------------------------
# Sections (each returns the next y)
# ---------------------------------------------------------------------------

def sec_header(b, f, t, y=0):
    heads = [("Akshay Kalathil", "Portfolio, 2026"), ("Full-stack developer", "Web, mobile, APIs"),
             ("Index", t.get("header_index", "Work, Projects, Timeline, Activity")), ("Contact", EMAIL)]
    for i, (a, c) in enumerate(heads):
        helv(b, f, a, col_x(i * 3), y + 24, t, size=15, weight=500)
        helv(b, f, c, col_x(i * 3), y + 44, t, size=15, color=t["gray"])
    if t.get("toggle"):
        t["toggle"](b, f, t, y)
    rule(b, f, t, 40, y + 84, 1360, heavy=True)
    return y + 86


def sec_hero(b, f, t, y):
    hs = t.get("hero_size", 268)
    for word, dy in [("Akshay", 10), ("Kalathil", 232)]:
        b.text(f, word, 26, y + dy + (268 - hs) * 0.4, size=hs, family=t["font"], weight=700, color=t["ink"],
               tracking=-hs * 0.06, line="84%")
        if t.get("font_vars"):
            b.cmds[-1]["params"]["props"]["fontVariations"] = t["font_vars"]
    blk = b.frame(f, "accent block", col_x(10), y + 32, span(2), span(2), fill=t["accent"])
    mono(b, blk, 16, 16, "(Scroll)", t, color=t["on_accent"])
    b.text(blk, "↓", 16, 70, size=120, family=t["font"], weight=300, color=t["on_accent"])
    ry = y + 494
    rule(b, f, t, 40, ry, 1360)
    mono(b, f, col_x(0), ry + 20, "Index", t)
    for i, it in enumerate(t.get("index_items", ["Work", "Projects", "Timeline", "Activity", "Contact"])):
        r = helv(b, f, f"0{i + 1}  {it}", col_x(0), ry + 48 + i * 34, t, size=20, weight=500)
        b.style(r, 0, 2, textFills=[t["accent_text"]])
    mono(b, f, col_x(3), ry + 20, "About", t)
    helv(b, f, "Full-stack developer building web and mobile products with Next.js, Django and Node.js — "
               "currently at Fintract Global.", col_x(3), ry + 46, t, size=34, weight=500, line="118%",
         tracking=-1, w=span(5))
    cta = b.stack(f, "ctas", col_x(3), ry + 256, gap=12)
    btn(b, cta, "Email me  →", t)
    btn(b, cta, "Résumé  ↓", t, primary=False)
    portrait(b, f, t, col_x(8), ry + 20, span(4), 300)
    mono(b, f, col_x(8), ry + 332, "Fig. 1 — Akshay Kalathil", t)
    sy = ry + 380
    rule(b, f, t, 40, sy, 1360, heavy=True)
    cells = [("Now", "●  SDE at Fintract Global"), ("Focus", "Web · Mobile · APIs"),
             ("Stack", "Next.js · Django · Node.js"), ("Résumé", "Download PDF  ↓")]
    for i, (k, v) in enumerate(cells):
        mono(b, f, col_x(i * 3), sy + 18, k, t)
        r = helv(b, f, v, col_x(i * 3), sy + 40, t, size=18, weight=500, underline=k == "Résumé")
        if k == "Now":
            b.style(r, 0, 1, textFills=[t["accent"]])
        if i:
            b.rect(f, "cell rule", col_x(i * 3) - 12, sy + 14, 1, 56, fill=t["soft"])
    rule(b, f, t, 40, sy + 84, 1360)
    return sy + 84 + 110


def sec_work_index(b, f, t, y, num="01"):
    y = head(b, f, t, y, num, "Work", "Selected products, built with teams in fintech, health, hiring and tech.")
    for lab, ci in [("No.", 0), ("Project", 1), ("Sector", 5), ("Role", 7), ("Year", 9)]:
        mono(b, f, col_x(ci), y, lab, t)
    rule(b, f, t, 40, y + 24, 1360)
    act_y = None
    for i, (name, sector, role, year, img) in enumerate(WORK_ROWS):
        ry = y + 25 + i * 120
        active = i == 1
        if active:
            b.rect(f, "active row", 40, ry, 1360, 120, fill=t["accent"])
            act_y = ry
        ink = t["on_accent"] if active else t["ink"]
        b.text(f, f"0{i + 1}", col_x(0), ry + 22, size=15, family=MONO, color=ink)
        helv(b, f, name, col_x(1), ry + 26, t, size=50, weight=700, color=ink, tracking=-2.4)
        helv(b, f, sector, col_x(5), ry + 28, t, color=ink)
        helv(b, f, role, col_x(7), ry + 28, t, color=ink)
        helv(b, f, year, col_x(9), ry + 28, t, color=ink)
        b.image(f, img, col_x(11) - 40, ry + 14, 135, 92, name="thumb", preset="blackAndWhite")
        rule(b, f, t, 40, ry + 120, 1360)
    b.image(f, WORK_ROWS[1][4], col_x(4) + 10, act_y - 90, 300, 166, name="hover preview", rotation=-4,
            effects=shadow("#00000066", 0, 24, 48))
    return y + 25 + len(WORK_ROWS) * 120 + 110


def project_detail(b, f, t, x, y, w, p, num, *, meta_cols=3):
    """Case-study spread. x/w: the area (left meta, right media + text)."""
    mw = span(meta_cols)
    rx = x + mw + 20
    rw = w - mw - 20
    mono(b, f, x, y, f"Case {num} — {p['sector']}", t, color=t["accent_text"])
    helv(b, f, p["name"], x, y + 24, t, size=52, weight=700, tracking=-2.5, w=mw, line="95%")
    dl(b, f, t, x, y + 170, mw, [("Role", p["role"]), ("Timeline", p["timeline"]), ("Platform", p["platform"]),
                                ("Stack", p["stack"]), ("Link", p["link"])], label_w=96, size=14, row_h=60)
    b.image(f, p["hero"], rx, y, rw, int(rw * 0.52), name="case hero", stroke=t["ink"], sw=1)
    ty = y + int(rw * 0.52) + 36
    cw = (rw - 40) / 3
    blocks = [("Overview", p["overview"], None), ("What I worked on*", None, p["did"]),
              ("Highlights", None, p["highlights"])]
    for i, (lab, para, items) in enumerate(blocks):
        cx = rx + i * (cw + 20)
        rule(b, f, t, cx, ty, cw, heavy=True)
        mono(b, f, cx, ty + 16, lab, t, color=t["accent_text"])
        if para:
            helv(b, f, para, cx, ty + 44, t, size=16, w=cw, line="150%")
        else:
            for j, it in enumerate(items):
                r = helv(b, f, f"0{j + 1}   {it}", cx, ty + 44 + j * 34, t, size=16, w=cw)
                b.style(r, 0, 2, textFills=[t["gray"]])
    gy = ty + 220
    gw = (rw - 20) * 0.66
    b.image(f, p["gallery"], rx, gy, gw, 300, name="gallery", preset="blackAndWhite", stroke=t["ink"], sw=1)
    st = b.frame(f, "stat", rx + gw + 20, gy, rw - gw - 20, 300, fill=t["accent"])
    b.text(st, p["since"], 20, 24, size=88, family=t["font"], weight=700, color=t["on_accent"], tracking=-4)
    helv(b, st, p["since_note"], 22, 130, t, size=16, color=t["on_accent"], w=rw - gw - 60)
    helv(b, st, f"Visit {p['link']}", 22, 252, t, size=16, weight=500, color=t["on_accent"], underline=True)
    mono(b, f, rx, gy + 316, "* Sample copy — to be replaced with your own notes.", t)
    return gy + 360


def sec_projects_tabs(b, f, t, y, num="02"):
    y = head(b, f, t, y, num, "Projects", "Switch between projects for the full story: role, stack, what I did and links.")
    rule(b, f, t, 40, y, 1360, heavy=True)
    for i, name in enumerate(TABS):
        cx = col_x(i * 2)
        if i == 0:
            b.rect(f, "active tab", cx - 0, y + 2, span(2) + 20 if i < 5 else span(2), 70, fill=t["accent"])
        ink = t["on_accent"] if i == 0 else t["ink"]
        b.text(f, f"0{i + 1}", cx + 14, y + 16, size=12, family=MONO, color=ink if i == 0 else t["gray"])
        helv(b, f, name, cx + 14, y + 38, t, size=17, weight=500, color=ink)
        if i:
            b.rect(f, "tab rule", cx - 10, y + 2, 1, 70, fill=t["soft"])
    rule(b, f, t, 40, y + 72, 1360)
    y = project_detail(b, f, t, 40, y + 120, 1360, PROJECTS[0], "01")
    # pager
    rule(b, f, t, 40, y + 20, 1360, heavy=True)
    helv(b, f, "←  Previous: WS Ball Game", col_x(0), y + 44, t, size=18, weight=500)
    mono(b, f, 0, y + 48, "01 / 06", t, w=W, align="center")
    helv(b, f, "Next: Tuning Thoughts  →", col_x(8), y + 44, t, size=18, weight=500, w=span(4), align="right")
    rule(b, f, t, 40, y + 90, 1360)
    return y + 200


def sec_timeline(b, f, t, y, num="03"):
    y = head(b, f, t, y, num, "Timeline", "Experience and education on one axis — from school to full-time engineering.")
    x0, x1, y0, y1 = col_x(2), 1400, 2017.0, 2027.0
    top = y
    for yr in range(2017, 2027):
        xx = year_x(yr, x0, x1, y0, y1)
        b.rect(f, "year", xx, top + 30, 1, 400, fill=t["soft"])
        helv(b, f, str(yr), xx + 8, top, t, size=15, weight=700, color=t["accent_text"] if yr == 2026 else t["ink"])
    rule(b, f, t, x0, top + 30, x1 - x0)
    # lanes
    for lane, ly, count in [("Education", top + 60, "3 schools"), ("Work", top + 230, "4 companies")]:
        helv(b, f, lane, col_x(0), ly, t, size=24, weight=700, tracking=-0.8)
        mono(b, f, col_x(0), ly + 34, count, t)
    rule(b, f, t, 40, top + 205, 1360, soft=True)
    for i, (school, prog, s, e, logo, det) in enumerate(EDU_TL):
        bx0, bx1 = year_x(s, x0, x1, y0, y1), year_x(e, x0, x1, y0, y1)
        ry = top + (128 if i == 1 else 64)
        b.rect(f, "edu bar", bx0, ry, bx1 - bx0, 26, fill=t["ink"])
        lab = school if i else f"{school} — {prog}"
        if bx1 - bx0 > 360:
            helv(b, f, lab, bx0 + 10, ry + 5, t, size=13, weight=500, color=t["bg"])
        else:
            helv(b, f, lab, bx1 + 10, ry + 5, t, size=13, weight=500)
    work_rows = {"Fintract Global": 0, "Lejhro": 1, "Zealyug": 2, "Formi": 0}
    for name, role, s, e, logo, stack_, cur in WORK_TL:
        bx0, bx1 = year_x(s, x0, x1, y0, y1), year_x(e, x0, x1, y0, y1)
        ry = top + 236 + work_rows[name] * 50
        if cur:
            b.rect(f, "work bar", bx0, ry, bx1 - bx0, 30, fill=t["accent"])
            helv(b, f, f"{name} — {role}", bx0 + 10, ry + 7, t, size=13, weight=500, color=t["on_accent"])
            helv(b, f, "→", bx1 + 6, ry + 2, t, size=22, weight=500, color=t["accent_text"])
        else:
            b.rect(f, "work bar", bx0, ry, max(bx1 - bx0, 14), 30, fill=t["ink"])
            helv(b, f, f"{name} — {role}", (bx0 - 10 - 230) if name == "Formi" else max(bx1, bx0 + 14) + 10,
                 ry + 7, t, size=13, weight=500, w=230 if name == "Formi" else None,
                 align="right" if name == "Formi" else None)
    today = year_x(2026 + 10.9 / 12, x0, x1, y0, y1)
    b.rect(f, "today", today, top + 30, 2, 400, fill=t["accent"])
    mono(b, f, today - 210, top + 440, "Today — Nov 2026", t, color=t["accent_text"], w=204, align="right")
    # detail cards
    dy = top + 500
    for side, cx, title in [("work", col_x(0), "Work"), ("edu", col_x(6), "Education")]:
        rule(b, f, t, cx, dy, span(6), heavy=True)
        helv(b, f, title, cx, dy + 16, t, size=28, weight=700, tracking=-1)
        items = ([(n, r, WORK_DATES[n], lg, "  ·  ".join(st)) for n, r, s, e, lg, st, c in WORK_TL] if side == "work"
                 else [(s_, p_, EDU_DATES[s_], lg, d_) for s_, p_, s, e, lg, d_ in EDU_TL])
        for j, (org, role, dates, lg, extra) in enumerate(items):
            ey = dy + 70 + j * 112
            rule(b, f, t, cx, ey, span(6), soft=j > 0)
            b.image(f, LOGO[lg], cx, ey + 20, 64, 64, name="logo", preset="blackAndWhite",
                    stroke=t["soft"], sw=1)
            mono(b, f, cx + 84, ey + 20, dates, t, color=t["accent_text"] if j == 0 and side == "work" else None)
            helv(b, f, role, cx + 84, ey + 40, t, size=22, weight=700, tracking=-0.5)
            helv(b, f, org, cx + 84, ey + 70, t, size=16, color=t["gray"])
            helv(b, f, extra, cx + span(6) - 260, ey + 70, t, size=14, weight=500, w=260, align="right")
        rule(b, f, t, cx, dy + 70 + len(items) * 112, span(6))
    return dy + 70 + 4 * 112 + 110


def heatmap(b, f, t, x, y, weeks, cell=13, gap=3.5, seed=11, labels=True):
    rnd = random.Random(seed)
    lx = x + (34 if labels else 0)
    if labels:
        for r, lab in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
            b.text(f, lab, x, y + 22 + r * (cell + gap), size=10, family=MONO, color=t["gray"])
        months = ["Dec", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov"]
        for m in range(12):
            b.text(f, months[m], lx + m * (weeks / 12) * (cell + gap), y, size=10, family=MONO, color=t["gray"])
    for c in range(weeks):
        wave = 0.45 + 0.45 * abs(((c * 29) % 19) / 19 - 0.5) + (0.25 if c > weeks - 10 else 0)
        for r in range(7):
            v = rnd.random() * wave * (0.55 if r in (0, 6) else 1)
            lvl = 0 if v < 0.14 else 1 if v < 0.25 else 2 if v < 0.36 else 3 if v < 0.46 else 4
            b.rect(f, "day", lx + c * (cell + gap), y + 20 + r * (cell + gap), cell, cell, fill=t["heat"][lvl])
    return y + 20 + 7 * (cell + gap)


def sec_activity(b, f, t, y, num="04"):
    y = head(b, f, t, y, num, "Activity", "Live from github.com/Kallz02 — what I've been building lately.")
    rule(b, f, t, col_x(0), y, span(8), heavy=True)
    mono(b, f, col_x(0), y + 16, "Contributions — last 12 months", t)
    hb = heatmap(b, f, t, col_x(0), y + 52, 52)
    mono(b, f, col_x(0), hb + 18, "Sample data — replaced by the GitHub API at build time", t)
    mono(b, f, col_x(6), hb + 18, "Less", t)
    for k in range(5):
        b.rect(f, "legend", col_x(6) + 44 + k * 18, hb + 17, 13, 13, fill=t["heat"][k])
    mono(b, f, col_x(6) + 140, hb + 18, "More", t)
    stats = [("1,248", "contributions this year"), ("23 days", "longest streak"), ("TypeScript", "most used language")]
    for i, (v, lab) in enumerate(stats):
        sy = y + i * 96
        rule(b, f, t, col_x(8), sy, span(4), heavy=i == 0, soft=i > 0)
        helv(b, f, v, col_x(8), sy + 14, t, size=48, weight=700, tracking=-2.5,
             color=t["accent_text"] if i == 0 else t["ink"])
        mono(b, f, col_x(8), sy + 70, lab, t)
    rule(b, f, t, col_x(8), y + 288, span(4))
    # languages
    ly = y + 330
    rule(b, f, t, 40, ly, 1360, heavy=True)
    mono(b, f, col_x(0), ly + 16, "Languages", t)
    langs = [("TypeScript", 0.38, t["accent"]), ("Python", 0.24, t["ink"]), ("JavaScript", 0.18, t["gray"]),
             ("Kotlin", 0.12, t["soft"]), ("Other", 0.08, t["paper"])]
    bx = col_x(2)
    tot = 1400 - bx
    for name, pct, c in langs:
        wpx = tot * pct
        b.rect(f, f"lang {name}", bx, ly + 16, wpx, 26, fill=c, stroke=t["ink"] if c == t["paper"] else None,
               strokeWeight=1, strokeAlign="inside")
        helv(b, f, f"{name}  {int(pct * 100)}%", bx, ly + 52, t, size=14, weight=500)
        bx += wpx
    # recent
    ry = ly + 110
    rule(b, f, t, 40, ry, 1360, heavy=True)
    mono(b, f, col_x(0), ry + 16, "Recent", t)
    feed = [("29 Nov 2026", "Kallz02/Portfolio", "Upgrade to Tailwind CSS 4 and drop material-tailwind", "Commit"),
            ("29 Nov 2026", "Kallz02/Portfolio", "Remove blog and email backend, upgrade to Svelte 5 + SvelteKit 3", "Commit"),
            ("04 Jun 2024", "Kallz02/Portfolio", "Fix responsiveness and new post errors", "Commit"),
            ("Feb 2024", "Kallz02/arch", "Update Arch setup script", "Sample")]
    for i, (d, repo, msg, kind) in enumerate(feed):
        fy = ry + 50 + i * 54
        rule(b, f, t, col_x(2), fy, 1400 - col_x(2), soft=i > 0)
        mono(b, f, col_x(2), fy + 20, d, t)
        helv(b, f, repo, col_x(4), fy + 17, t, size=16, weight=700)
        helv(b, f, msg, col_x(6) + 20, fy + 17, t, size=16, w=span(5))
        mono(b, f, col_x(11), fy + 20, kind, t, color=t["accent_text"] if kind == "Commit" else None,
             w=95, align="right")
    rule(b, f, t, col_x(2), ry + 50 + 4 * 54, 1400 - col_x(2))
    return ry + 50 + 4 * 54 + 110


def sec_capabilities(b, f, t, y, num="05"):
    y = head(b, f, t, y, num, "Capabilities", "What I use to take a product from idea to production.")
    for i, (group, items) in enumerate(STACK):
        cx = col_x(i * 3)
        rule(b, f, t, cx, y, span(3), heavy=True)
        b.text(f, f"{num[-1]}.{i + 1}", cx, y + 16, size=15, family=MONO, color=t["accent_text"])
        helv(b, f, group, cx, y + 44, t, size=32, weight=700, tracking=-1)
        helv(b, f, "\n".join(items), cx, y + 96, t, size=18, line="150%")
    return y + 330


def sec_lab(b, f, t, y, num="06"):
    y = head(b, f, t, y, num, "Lab", "Side projects and experiments.")
    looks = [(t["accent"], t["on_accent"], None), (t["ink"], t["bg"], None), (t["paper"], t["ink"], t["ink"]),
             (t["soft"], t["ink"], None)]
    for i, (g, kind, name, desc, links) in enumerate(SIDE):
        px = col_x(i * 3)
        bgc, fg, st = looks[i]
        tile = b.frame(f, f"poster {name}", px, y, span(3), span(3), fill=bgc, clip=True, stroke=st,
                       strokeWeight=1 if st else None, strokeAlign="inside" if st else None)
        b.text(tile, g, 12, 96, size=196, family=t["font"], weight=700, color=fg, tracking=-12, line="84%")
        mono(b, tile, 16, 16, f"{num[-1]}.{i + 1} — {kind}", t, color=fg)
        helv(b, f, name, px, y + span(3) + 18, t, size=22, weight=700)
        helv(b, f, desc, px, y + span(3) + 50, t, size=15, color=t["gray"], w=span(3), line="140%")
        b.text(f, links, px, y + span(3) + 104, size=13, family=MONO, color=t["ink"])
    return y + span(3) + 190


def sec_contact(b, f, t, y, num="07"):
    b.rect(f, "contact block", 0, y, W, 620, fill=t["accent"])
    mono(b, f, col_x(0), y + 30, f"{num} — Contact", t, color=t["on_accent"])
    b.text(f, "Write me.", 26, y + 60, size=268, family=t["font"], weight=700, color=t["on_accent"], tracking=-16, line="84%")
    helv(b, f, EMAIL, col_x(0), y + 360, t, size=44, weight=500, color=t["on_accent"], tracking=-1.5, underline=True)
    for i, (k, v) in enumerate([("Email", EMAIL), ("LinkedIn", "akshay-kalathil ↗"), ("GitHub", "Kallz02 ↗"),
                                ("Writing", "blog.akshayk.dev ↗")]):
        helv(b, f, k, col_x(9), y + 352 + i * 30, t, size=15, color=t["on_accent"], opacity=0.7)
        helv(b, f, v, col_x(10), y + 352 + i * 30, t, size=15, weight=500, color=t["on_accent"])
    b.text(f, "↗", col_x(10), y + 40, size=220, family=t["font"], weight=300, color=t["on_accent"])
    fy = y + 620
    b.rect(f, "footer", 0, fy, W, 72, fill=t["band"])
    helv(b, f, "© 2026 Akshay Kalathil", col_x(0), fy + 27, t, size=13, color=t["band_ink"])
    helv(b, f, f"Set in {t['font']} on a 12-column grid", col_x(6), fy + 27, t, size=13, color=t["gray"])
    return fy + 72


def page_frame(b, name, x0, t, h=9000):
    f = b.frame(None, name, x0, 0, W, h, fill=t["bg"], clip=True)
    columns(b, f, t, h)
    return f


def full_page(b, t, x0, label):
    f = page_frame(b, f"F · {t['name']} — {label}", x0, t, 9800)
    y = sec_header(b, f, t)
    y = sec_hero(b, f, t, y)
    y = sec_work_index(b, f, t, y)
    y = sec_projects_tabs(b, f, t, y)
    y = sec_timeline(b, f, t, y)
    y = sec_activity(b, f, t, y)
    y = sec_capabilities(b, f, t, y)
    y = sec_lab(b, f, t, y)
    y = sec_contact(b, f, t, y)
    b.add("node.set", ids=ids(f), props={"height": y})
    return f


def palette_preview(b, t, x0):
    f = page_frame(b, f"Scheme · {t['name']}", x0, t, 3000)
    y = sec_header(b, f, t)
    y = sec_hero(b, f, t, y)
    y = sec_work_index(b, f, t, y)
    b.add("node.set", ids=ids(f), props={"height": y - 40})
    return f


# ---------------------------------------------------------------------------
# Section layout options
# ---------------------------------------------------------------------------

def opt_timeline_rail(b, t, x0):
    f = page_frame(b, "Timeline · B — Vertical rail", x0, t, 2000)
    y = head(b, f, t, 40, "03", "Timeline", "Option B — a vertical rail; work and education interleaved by year.")
    entries = [("2026", "Now", "Fintract Global", "SDE, Tech team", "May 2023 — Present", "fg", "work", True),
               ("2025", "", "VIT Vellore", "Graduated — Integrated M.Tech, CSE", "2020 — 2025", "vit", "edu", False),
               ("2023", "", "Lejhro", "Full-stack intern", "May — Aug 2023", "lej", "work", False),
               ("", "", "Zealyug", "Frontend intern", "May — Jun 2023", "zeal", "work", False),
               ("2022", "", "Formi", "Marketing intern", "Apr — Jul 2022", "formi", "work", False),
               ("2020", "", "Delhi Public School, Whitefield", "Class 12 (CBSE) · 88.4%", "2018 — 2020", "dps", "edu", False),
               ("2018", "", "Chrysalis High, Whitefield", "Class 10 (CBSE) · 82.8%", "2018", "ch", "edu", False)]
    rail_x = col_x(3) - 10
    b.rect(f, "rail", rail_x, y, 2, len(entries) * 130, fill=t["ink"])
    for i, (yr, tag, org, role, dates, lg, kind, cur) in enumerate(entries):
        ey = y + i * 130
        if yr:
            b.text(f, yr, col_x(0) - 4, ey - 8, size=72, family=t["font"], weight=700, tracking=-4,
                   color=t["accent_text"] if cur else t["ink"])
        if kind == "work":
            b.rect(f, "dot", rail_x - 9, ey + 10, 20, 20, fill=t["accent"] if cur else t["ink"])
        else:
            b.rect(f, "dot", rail_x - 9, ey + 10, 20, 20, fill=t["bg"], stroke=t["ink"], strokeWeight=2,
                   strokeAlign="inside")
        rule(b, f, t, col_x(3) + 20, ey, 1400 - col_x(3) - 20, soft=True)
        b.image(f, LOGO[lg], col_x(3) + 20, ey + 18, 56, 56, name="logo", preset="blackAndWhite")
        mono(b, f, col_x(4) + 10, ey + 16, ("Work" if kind == "work" else "Education") + "  ·  " + dates, t,
             color=t["accent_text"] if cur else None)
        helv(b, f, org, col_x(4) + 10, ey + 38, t, size=26, weight=700, tracking=-1)
        helv(b, f, role, col_x(4) + 10, ey + 74, t, size=16, color=t["gray"])
        if kind == "work":
            stk = {"fg": "Next.js · Django · MongoDB", "lej": "Next.js · Node.js", "zeal": "React · Redux · Node.js",
                   "formi": "Growth · Content"}[lg]
            helv(b, f, stk, col_x(9), ey + 42, t, size=15, weight=500, w=span(3), align="right")
    b.rect(f, "legend work", col_x(0), y + len(entries) * 130 + 20, 14, 14, fill=t["ink"])
    mono(b, f, col_x(0) + 22, y + len(entries) * 130 + 21, "Work", t)
    b.rect(f, "legend edu", col_x(1), y + len(entries) * 130 + 20, 14, 14, fill=t["bg"], stroke=t["ink"],
           strokeWeight=2, strokeAlign="inside")
    mono(b, f, col_x(1) + 22, y + len(entries) * 130 + 21, "Education", t)
    b.add("node.set", ids=ids(f), props={"height": y + len(entries) * 130 + 100})
    return f


def opt_timeline_table(b, t, x0):
    f = page_frame(b, "Timeline · C — Table", x0, t, 1400)
    y = head(b, f, t, 40, "03", "Timeline", "Option C — a compact table with a giant year range.")
    b.text(f, "2018—\n2026", col_x(0) - 4, y, size=118, family=t["font"], weight=700, color=t["ink"], tracking=-6, line="88%")
    for lab, ci in [("When", 5), ("Role / programme", 7), ("Where", 10)]:
        mono(b, f, col_x(ci), y, lab, t)
    rule(b, f, t, col_x(5), y + 24, 1400 - col_x(5))
    rows = [(WORK_DATES[n], r, n, "Work") for n, r, *_ in WORK_TL] + \
           [(EDU_DATES[s], p, s.split(",")[0], "Education") for s, p, *_ in EDU_TL]
    for i, (d, r_, c, kind) in enumerate(rows):
        ry = y + 25 + i * 62
        helv(b, f, d, col_x(5), ry + 20, t, size=16, color=t["gray"])
        helv(b, f, r_, col_x(7), ry + 18, t, size=18, weight=500, w=span(3))
        helv(b, f, c, col_x(10), ry + 18, t, size=18, weight=700, w=span(2))
        mono(b, f, col_x(4) - 10, ry + 22, kind, t, color=t["accent_text"] if kind == "Work" else None)
        rule(b, f, t, col_x(4) - 10, ry + 62, 1400 - col_x(4) + 10, soft=i < len(rows) - 1)
    b.add("node.set", ids=ids(f), props={"height": y + 25 + len(rows) * 62 + 80})
    return f


def arch_diagram(b, f, t, x, y, w):
    """InstafakeDetect: three clients -> API -> model."""
    bw, bh = 250, 70
    clients = [("React client", "instareact.akshayk.dev"), ("Angular client", "instang.akshayk.dev"),
               ("Android client", "InstaDroid")]
    for i, (a, c) in enumerate(clients):
        cy = y + i * 100
        box = b.frame(f, a, x, cy, bw, bh, fill=t["paper"], stroke=t["ink"], strokeWeight=1.5, strokeAlign="inside")
        helv(b, box, a, 16, 14, t, size=17, weight=700)
        b.text(box, c, 16, 42, size=11, family=MONO, color=t["gray"])
        b.rect(f, "link", x + bw, cy + bh / 2, 120, 2, fill=t["ink"])
    b.rect(f, "spine", x + bw + 120, y + bh / 2, 2, 200 + 2, fill=t["ink"])
    b.rect(f, "link", x + bw + 120, y + 135, 60, 2, fill=t["ink"])
    helv(b, f, "→", x + bw + 170, y + 120, t, size=24, weight=500)
    api = b.frame(f, "api", x + bw + 200, y + 95, 250, 80, fill=t["accent"])
    helv(b, api, "InstafakeDetect API", 16, 14, t, size=18, weight=700, color=t["on_accent"])
    b.text(api, "REST · predictions", 16, 46, size=11, family=MONO, color=t["on_accent"])
    b.rect(f, "link", x + bw + 450, y + 135, 70, 2, fill=t["ink"])
    helv(b, f, "→", x + bw + 510, y + 120, t, size=24, weight=500)
    mdl = b.frame(f, "model", x + bw + 540, y + 95, w - bw - 540, 80, fill=t["ink"])
    helv(b, mdl, "ML model", 16, 14, t, size=18, weight=700, color=t["bg"])
    b.text(mdl, "scikit-learn classifier", 16, 46, size=11, family=MONO, color=t["gray"])
    return y + 280


def opt_projects_sidelist(b, t, x0):
    f = page_frame(b, "Projects · B — Side list switcher", x0, t, 2000)
    y = head(b, f, t, 40, "02", "Projects", "Option B — a project list on the left switches the detail panel.")
    rule(b, f, t, col_x(0), y, span(3), heavy=True)
    for i, name in enumerate(TABS):
        ry = y + 2 + i * 72
        act = name == "InstafakeDetect"
        if act:
            b.rect(f, "active", col_x(0), ry, span(3), 72, fill=t["accent"])
        ink = t["on_accent"] if act else t["ink"]
        b.text(f, f"0{i + 1}", col_x(0) + 14, ry + 16, size=12, family=MONO, color=ink if act else t["gray"])
        helv(b, f, name, col_x(0) + 14, ry + 36, t, size=20, weight=700 if act else 500, color=ink)
        helv(b, f, "→" if act else "", col_x(0) + span(3) - 40, ry + 24, t, size=22, color=ink)
        rule(b, f, t, col_x(0), ry + 72, span(3), soft=not act)
    p = INSTAFAKE
    dx = col_x(3) + 20
    dw = 1400 - dx
    mono(b, f, dx, y, f"Case 05 — {p['sector']}", t, color=t["accent_text"])
    helv(b, f, p["name"], dx, y + 22, t, size=72, weight=700, tracking=-3.5)
    helv(b, f, p["overview"], dx, y + 112, t, size=19, w=span(6), line="145%")
    dl(b, f, t, dx + span(6) + 40, y + 110, dw - span(6) - 40,
       [("Role", "Solo"), ("Platform", p["platform"]), ("Links", p["link"])], label_w=90, size=14, row_h=52)
    ay = y + 300
    rule(b, f, t, dx, ay, dw, heavy=True)
    mono(b, f, dx, ay + 16, "Architecture", t, color=t["accent_text"])
    ay = arch_diagram(b, f, t, dx, ay + 52, dw)
    rule(b, f, t, dx, ay, dw, heavy=True)
    mono(b, f, dx, ay + 16, "Clients", t, color=t["accent_text"])
    shots = [("React", PICS / "instaReact-min.png"), ("Angular", PICS / "instang-min.png"),
             ("Android", PICS / "instadroid-min.webp")]
    gw = (dw - 40) / 3
    for i, (lab, img) in enumerate(shots):
        gx = dx + i * (gw + 20)
        b.image(f, img, gx, ay + 50, gw, gw * 0.58, name=f"client {lab}", stroke=t["ink"], sw=1)
        helv(b, f, f"{lab} client", gx, ay + 60 + gw * 0.58, t, size=16, weight=700)
    end = ay + 60 + gw * 0.58 + 70
    b.add("node.set", ids=ids(f), props={"height": end})
    return f


def opt_projects_filmstrip(b, t, x0):
    f = page_frame(b, "Projects · C — Filmstrip + pager", x0, t, 2000)
    y = head(b, f, t, 40, "02", "Projects", "Option C — a thumbnail strip on top, big pager arrows, compact details.")
    thumbs = [PICS / "pro" / "fin2.webp", PICS / "pro" / "tune.webp", PICS / "pro" / "zeal.webp",
              PICS / "pro" / "lej1.webp", PICS / "instaReact-min.png", PICS / "websock-min.webp"]
    for i, img in enumerate(thumbs):
        tx = col_x(i * 2)
        act = i == 1
        b.image(f, img, tx, y, span(2), 128, name="thumb", preset=None if act else "blackAndWhite",
                stroke=t["accent"] if act else t["soft"], sw=5 if act else 1)
        b.text(f, f"0{i + 1}  {TABS[i]}", tx, y + 140, size=12, family=MONO,
               color=t["accent_text"] if act else t["gray"])
    dy = y + 200
    rule(b, f, t, 40, dy, 1360, heavy=True)
    p = PROJECTS[1]
    b.image(f, p["hero"], col_x(0), dy + 30, span(7), 440, name="case hero", stroke=t["ink"], sw=1)
    rx = col_x(7) + 20
    mono(b, f, rx, dy + 30, f"Case 02 — {p['sector']}", t, color=t["accent_text"])
    helv(b, f, p["name"], rx, dy + 52, t, size=56, weight=700, tracking=-2.5, w=1400 - rx)
    helv(b, f, p["overview"], rx, dy + 130, t, size=17, w=1400 - rx, line="150%")
    dl(b, f, t, rx, dy + 240, 1400 - rx, [("Role", p["role"]), ("Stack", p["stack"]), ("Link", p["link"])],
       label_w=90, size=14, row_h=52)
    for i, (sym, fill_, fg) in enumerate([("←", "none", t["ink"]), ("→", t["accent"], t["on_accent"])]):
        bx = rx + i * 96
        box = b.frame(f, "pager", bx, dy + 410, 80, 60, fill=fill_, stroke=t["ink"] if fill_ == "none" else None,
                      strokeWeight=1.5 if fill_ == "none" else None, strokeAlign="inside" if fill_ == "none" else None)
        b.text(box, sym, 0, 10, size=30, family=t["font"], color=fg, w=80, align="center")
    mono(b, f, rx + 200, dy + 432, "02 / 06", t)
    b.add("node.set", ids=ids(f), props={"height": dy + 540})
    return f


def opt_work_posters(b, t, x0):
    f = page_frame(b, "Work · B — Poster grid", x0, t, 2000)
    y = head(b, f, t, 40, "01", "Work", "Option B — large poster tiles instead of an index table.")
    for i, (name, sector, role, year, img) in enumerate(WORK_ROWS[:4]):
        px, py = col_x((i % 2) * 6), y + (i // 2) * 600
        act = i == 0
        tile = b.frame(f, f"poster {name}", px, py, span(6), 470, fill=t["ink"], clip=True)
        b.image(tile, img, 0, 0, span(6), 470, name="image", preset=None if act else "blackAndWhite",
                tone=None if act else t["accent"], tone_blend="multiply", tone_opacity=0.75)
        b.text(tile, f"0{i + 1}", 20, 6, size=150, family=t["font"], weight=700, color=t["on_accent"] if not act else "#FFFFFF",
               tracking=-8)
        rule(b, f, t, px, py + 470, span(6), heavy=True)
        helv(b, f, name, px, py + 486, t, size=40, weight=700, tracking=-1.8)
        helv(b, f, f"{sector}  ·  {role}  ·  {year}", px, py + 536, t, size=15, color=t["gray"])
        helv(b, f, "View case  →", px + span(6) - 200, py + 496, t, size=16, weight=500, w=200, align="right",
             color=t["accent_text"])
    b.add("node.set", ids=ids(f), props={"height": y + 1200 + 40})
    return f


def opt_activity_bars(b, t, x0):
    f = page_frame(b, "Activity · B — Monthly bars + repositories", x0, t, 2000)
    y = head(b, f, t, 40, "04", "Activity", "Option B — commits per month on the grid, plus a live repository list.")
    rnd = random.Random(5)
    months = ["Dec", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov"]
    base = y + 300
    for i, m in enumerate(months):
        hgt = 40 + rnd.random() * 200 + (60 if i == 11 else 0)
        cur = i == 11
        b.rect(f, "bar", col_x(i), base - hgt, 95, hgt, fill=t["accent"] if cur else t["ink"])
        b.text(f, str(int(hgt / 2.4)), col_x(i), base - hgt - 24, size=12, family=MONO,
               color=t["accent_text"] if cur else t["gray"])
        mono(b, f, col_x(i), base + 12, m, t, color=t["accent_text"] if cur else None)
    rule(b, f, t, 40, base, 1360, heavy=True)
    mono(b, f, col_x(0), base + 40, "Commits per month — sample data", t)
    ry = base + 100
    rule(b, f, t, 40, ry, 1360, heavy=True)
    for lab, ci in [("Repository", 0), ("Description", 4), ("Language", 9), ("Link", 11)]:
        mono(b, f, col_x(ci), ry + 16, lab, t)
    repos = [("Portfolio", "This site — SvelteKit 5, Tailwind 4, Cloudflare Pages", "TypeScript"),
             ("InstaFakeDetectAPI", "ML API that flags fake Instagram accounts", "Python"),
             ("InstaAng", "Angular client for InstafakeDetect", "TypeScript"),
             ("InstaDroid", "Android client for InstafakeDetect", "Kotlin"),
             ("arch", "Arch Linux dev-environment setup script", "Shell")]
    lang_c = {"TypeScript": t["accent"], "Python": t["ink"], "Kotlin": t["gray"], "Shell": t["soft"]}
    for i, (repo, desc, lang) in enumerate(repos):
        yy = ry + 44 + i * 60
        rule(b, f, t, 40, yy, 1360, soft=i > 0)
        helv(b, f, repo, col_x(0), yy + 18, t, size=20, weight=700, tracking=-0.5)
        helv(b, f, desc, col_x(4), yy + 20, t, size=16, w=span(5))
        b.rect(f, "lang", col_x(9), yy + 24, 12, 12, fill=lang_c[lang])
        helv(b, f, lang, col_x(9) + 20, yy + 20, t, size=15)
        helv(b, f, "GitHub ↗", col_x(11), yy + 20, t, size=15, weight=500, color=t["accent_text"])
    rule(b, f, t, 40, ry + 44 + len(repos) * 60, 1360)
    b.add("node.set", ids=ids(f), props={"height": ry + 44 + len(repos) * 60 + 80})
    return f


# ---------------------------------------------------------------------------
# Mobile
# ---------------------------------------------------------------------------

def mobile(b, t, x0):
    MW = 390
    f = b.frame(None, f"F · {t['name']} — Mobile", x0, 0, MW, 6000, fill=t["bg"], clip=True)
    for i in range(4):
        b.rect(f, "column", 20 + i * 90, 0, 80, 6000, fill=t["ink"], opacity=0.04 if t["dark"] else 0.03)
    helv(b, f, "Akshay Kalathil", 20, 22, t, size=15, weight=500)
    helv(b, f, "Index", 300, 22, t, size=15, color=t["gray"], w=70, align="right")
    b.rect(f, "rule", 20, 58, 350, 2, fill=t["ink"])
    b.text(f, "Akshay", 12, 70, size=112, family=t["font"], weight=700, color=t["ink"], tracking=-7, line="84%")
    b.text(f, "Kalathil", 12, 164, size=112, family=t["font"], weight=700, color=t["ink"], tracking=-7, line="84%")
    b.rect(f, "accent", 300, 280, 70, 70, fill=t["accent"])
    b.text(f, "↓", 314, 284, size=48, family=t["font"], weight=300, color=t["on_accent"])
    b.rect(f, "rule", 20, 370, 350, 1, fill=t["ink"])
    helv(b, f, "Full-stack developer building web and mobile products with Next.js, Django and Node.js — "
               "currently at Fintract Global.", 20, 388, t, size=22, weight=500, line="122%", tracking=-0.5, w=350)
    row = b.stack(f, "ctas", 20, 534, gap=10)
    btn(b, row, "Email me  →", t, size=14)
    btn(b, row, "Résumé  ↓", t, primary=False, size=14)
    portrait(b, f, t, 20, 614, 350, 230)
    # status
    for i, (k, v) in enumerate([("Now", "SDE · Fintract"), ("Focus", "Web · Mobile · APIs")]):
        mono(b, f, 20 + i * 180, 864, k, t, size=10)
        helv(b, f, v, 20 + i * 180, 882, t, size=15, weight=500)
    y = 940

    def mhead(y, num, title):
        b.rect(f, "rule", 20, y, 350, 2, fill=t["ink"])
        b.text(f, num, 16, y + 14, size=56, family=t["font"], weight=700, color=t["accent"], tracking=-3)
        b.text(f, title, 100, y + 14, size=56, family=t["font"], weight=700, color=t["ink"], tracking=-3)
        return y + 96

    # projects with tab chips
    y = mhead(y, "02", "Projects")
    tabs = b.stack(f, "tabs", 20, y, gap=0)
    for i, nm in enumerate(["Fintract", "Tuning", "Zealyug", "Lejhro"]):
        b.pill(tabs, nm, fill=t["accent"] if i == 0 else "none", color=t["on_accent"] if i == 0 else t["ink"],
               family=t["font"], size=14, weight=500, pad=(12, 14), radius=0, stroke=t["ink"], sw=1, center=False)
    y += 64
    p = PROJECTS[0]
    b.image(f, p["hero"], 20, y, 350, 190, name="case hero", stroke=t["ink"], sw=1)
    mono(b, f, 20, y + 206, "Case 01 — Fintech", t, color=t["accent_text"], size=10)
    helv(b, f, p["name"], 20, y + 224, t, size=34, weight=700, tracking=-1.5)
    helv(b, f, p["overview"], 20, y + 270, t, size=15, w=350, line="150%")
    y = dl(b, f, t, 20, y + 380, 350, [("Role", p["role"]), ("Timeline", p["timeline"]), ("Stack", p["stack"]),
                                       ("Link", p["link"])], label_w=84, size=14, row_h=48)
    mono(b, f, 20, y + 20, "What I worked on*", t, color=t["accent_text"], size=10)
    for j, it in enumerate(p["did"]):
        r = helv(b, f, f"0{j + 1}   {it}", 20, y + 44 + j * 30, t, size=15, w=350)
        b.style(r, 0, 2, textFills=[t["gray"]])
    y += 44 + 4 * 30 + 60

    # timeline rail
    y = mhead(y, "03", "Timeline")
    ents = [("Now", "Fintract Global", "SDE, Tech team", "work", True), ("2025", "VIT Vellore", "Integrated M.Tech, CSE", "edu", False),
            ("2023", "Lejhro", "Full-stack intern", "work", False), ("2023", "Zealyug", "Frontend intern", "work", False),
            ("2022", "Formi", "Marketing intern", "work", False), ("2020", "DPS Whitefield", "Class 12 · 88.4%", "edu", False)]
    b.rect(f, "rail", 84, y, 2, len(ents) * 84, fill=t["ink"])
    for i, (yr, org, role, kind, cur) in enumerate(ents):
        ey = y + i * 84
        helv(b, f, yr, 20, ey + 2, t, size=18, weight=700, color=t["accent_text"] if cur else t["ink"])
        if kind == "work":
            b.rect(f, "dot", 77, ey + 4, 16, 16, fill=t["accent"] if cur else t["ink"])
        else:
            b.rect(f, "dot", 77, ey + 4, 16, 16, fill=t["bg"], stroke=t["ink"], strokeWeight=2, strokeAlign="inside")
        helv(b, f, org, 110, ey, t, size=19, weight=700, tracking=-0.5)
        helv(b, f, role, 110, ey + 26, t, size=14, color=t["gray"])
    y += len(ents) * 84 + 40

    # activity
    y = mhead(y, "04", "Activity")
    heatmap(b, f, t, 20, y, 21, cell=13, gap=3.4, labels=False)
    y += 20 + 7 * 16.4 + 20
    for i, (v, lab) in enumerate([("1,248", "contributions"), ("23 d", "longest streak")]):
        helv(b, f, v, 20 + i * 180, y, t, size=36, weight=700, tracking=-1.5, color=t["accent_text"] if i == 0 else t["ink"])
        mono(b, f, 20 + i * 180, y + 44, lab, t, size=10)
    y += 110
    # contact
    b.rect(f, "contact", 0, y, MW, 300, fill=t["accent"])
    b.text(f, "Write me.", 14, y + 30, size=92, family=t["font"], weight=700, color=t["on_accent"], tracking=-5)
    helv(b, f, EMAIL, 20, y + 160, t, size=22, weight=500, color=t["on_accent"], underline=True)
    helv(b, f, "LinkedIn ↗    GitHub ↗    Blog ↗", 20, y + 220, t, size=15, weight=500, color=t["on_accent"])
    b.add("node.set", ids=ids(f), props={"height": y + 300})
    return f


# ---------------------------------------------------------------------------


def build(png_dir: Path) -> B:
    b = B()
    frames = []
    b.page("01 · F detailed — Signal Red", "#BDBBB4")
    frames.append(("F-red-desktop", full_page(b, RED, 0, "Desktop")))
    frames.append(("F-red-mobile", mobile(b, RED, 1520)))
    b.page("02 · Colour schemes", "#BDBBB4")
    for i, p in enumerate(PALETTES):
        frames.append((f"scheme-{i + 1}-{p['name'].split()[0].lower()}", palette_preview(b, p, i * 1520)))
    b.page("03 · Section layout options", "#BDBBB4")
    frames.append(("opt-timeline-B-rail", opt_timeline_rail(b, RED, 0)))
    frames.append(("opt-timeline-C-table", opt_timeline_table(b, RED, 1520)))
    frames.append(("opt-projects-B-sidelist", opt_projects_sidelist(b, RED, 3040)))
    frames.append(("opt-projects-C-filmstrip", opt_projects_filmstrip(b, RED, 4560)))
    frames.append(("opt-work-B-posters", opt_work_posters(b, RED, 6080)))
    frames.append(("opt-activity-B-bars", opt_activity_bars(b, RED, 7600)))
    b.page("04 · F detailed — Night Acid", "#050505")
    frames.append(("F-night-desktop", full_page(b, NIGHT, 0, "Desktop")))
    frames.append(("F-night-mobile", mobile(b, NIGHT, 1520)))
    png_dir.mkdir(parents=True, exist_ok=True)
    for name, ref in frames:
        b.add("file.export", ids=ids(ref), format="png", scale=1, path=str(png_dir / f"{name}.png"))
    return b


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    build(HERE / "exports-f").dump(OUT / "f.json")
    print(OUT / "f.json")
