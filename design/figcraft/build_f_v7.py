"""Direction F, round 7: page without the Work section, plus variations for every open item:
F activity (6), G theme default (4), I mobile timeline (4), J timeline panel extras (5).

    python3 design/figcraft/build_f_v7.py
    figcraft-cli run design/figcraft/build/f-v7.json --out design/figcraft/portfolio-f-round7.figcraft
"""

from __future__ import annotations

import random
from pathlib import Path

from build_f import (LOGO, MONO, col_x, head, heatmap, helv, ids, mono, opt_activity_bars, page_frame, rule,
                     sec_activity, sec_capabilities, sec_contact, sec_header, sec_hero, sec_lab, span)
from build_f_more import ENTRIES
from build_f_v6 import DARK, DETAIL, FONT, LIGHT, detail_panel, mobile_timeline, sec_projects_p2, sec_timeline_detail
from figlib import B, shadow

HERE = Path(__file__).resolve().parent
OUT = HERE / "build"
FONTS = HERE / "assets" / "fonts"

NAV = dict(header_index="Projects, Timeline, Activity, Lab", index_items=["Projects", "Timeline", "Activity", "Lab", "Contact"],
           tl_num="02")
L = dict(LIGHT, **NAV)
D = dict(DARK, **NAV)

REPOS = [("Portfolio", "This site — SvelteKit 5, Tailwind 4, Cloudflare Pages", "TypeScript"),
         ("InstaFakeDetectAPI", "ML API that flags fake Instagram accounts", "Python"),
         ("InstaAng", "Angular client for InstafakeDetect", "TypeScript"),
         ("InstaDroid", "Android client for InstafakeDetect", "Kotlin"),
         ("arch", "Arch Linux dev-environment setup script", "Shell"),
         ("WebsocketBallGame", "Small multiplayer game over WebSockets", "JavaScript")]
COMMITS = [("fe8cbcb", "29 Nov 2026", "Portfolio", "Upgrade to Tailwind CSS 4 and drop material-tailwind"),
           ("7a233d6", "29 Nov 2026", "Portfolio", "Remove blog and email backend, upgrade to Svelte 5 + SvelteKit 3"),
           ("ef67291", "04 Jun 2024", "Portfolio", "Fix responsiveness and new post errors"),
           ("7c16323", "24 Feb 2024", "Portfolio", "Some changes")]


def lang_color(t, lang):
    return {"TypeScript": t["accent"], "Python": t["ink"], "Kotlin": t["gray"], "Shell": t["soft"],
            "JavaScript": t["gray"]}[lang]


def undecided(b, f, t, y, code, text):
    tag = b.stack(f, "undecided", col_x(9), y + 120)
    b.pill(tag, f"UNDECIDED {code} · {text}", fill="#F2B70533" if not t["dark"] else "#F2B70522", color=t["ink"],
           family=MONO, size=11, pad=(6, 10), radius=0, stroke="#C99400", sw=1)


# ---------------------------------------------------------------------------
# Full page without Work
# ---------------------------------------------------------------------------

def full_page(b, t, x0, label):
    f = page_frame(b, label, x0, t, 14000)
    y = sec_header(b, f, t)
    y = sec_hero(b, f, t, y)
    y = sec_projects_p2(b, f, t, y, "01")
    y = sec_timeline_detail(b, f, t, y, "Fintract Global", "02")
    a0 = y
    y = sec_activity(b, f, t, y, "03")
    undecided(b, f, t, a0, "F", "activity — showing A")
    y = sec_capabilities(b, f, t, y, "04")
    y = sec_lab(b, f, t, y, "05")
    y = sec_contact(b, f, t, y, "06")
    b.add("node.set", ids=ids(f), props={"height": y})
    return f


# ---------------------------------------------------------------------------
# F — Activity options
# ---------------------------------------------------------------------------

def frame_for(b, t, x0, label, fn, h=1600):
    f = page_frame(b, label, x0, t, h)
    y = fn(b, f, t, 40)
    b.add("node.set", ids=ids(f), props={"height": y - 50})
    return f


def repo_cards(b, f, t, x, y, w, cols=3, n=6):
    cw = (w - (cols - 1) * 20) / cols
    for i, (name, desc, lang) in enumerate(REPOS[:n]):
        cx, cy = x + (i % cols) * (cw + 20), y + (i // cols) * 170
        card = b.frame(f, f"repo {name}", cx, cy, cw, 150, fill=t["paper"], stroke=t["ink"], strokeWeight=1,
                       strokeAlign="inside")
        b.text(card, "Kallz02 /", 18, 16, size=11, family=MONO, color=t["gray"])
        helv(b, card, name, 18, 34, t, size=20, weight=700, tracking=-0.5, w=cw - 36)
        helv(b, card, desc, 18, 66, t, size=14, color=t["gray"], w=cw - 36, line="140%")
        b.rect(card, "lang", 18, 120, 10, 10, fill=lang_color(t, lang))
        b.text(card, lang, 36, 117, size=11, family=MONO, color=t["ink"])
        helv(b, card, "↗", cw - 36, 112, t, size=16, color=t["accent_text"])
    return y + ((n + cols - 1) // cols) * 170


def act_c(b, f, t, y):
    y = head(b, f, t, y, "03", "Activity", "C — contribution heatmap and stats on top, pinned repositories below.")
    rule(b, f, t, col_x(0), y, span(8), heavy=True)
    mono(b, f, col_x(0), y + 16, "Contributions — last 12 months", t)
    hb = heatmap(b, f, t, col_x(0), y + 52, 52)
    mono(b, f, col_x(0), hb + 16, "Sample data — replaced by the GitHub API at build time", t)
    for i, (v, lab) in enumerate([("1,248", "contributions"), ("23 days", "longest streak"), ("6", "pinned repos")]):
        sy = y + i * 90
        rule(b, f, t, col_x(8), sy, span(4), heavy=i == 0, soft=i > 0)
        helv(b, f, v, col_x(8), sy + 12, t, size=44, weight=700, tracking=-2, color=t["accent_text"] if i == 0 else t["ink"])
        mono(b, f, col_x(8), sy + 64, lab, t)
    ry = y + 300
    rule(b, f, t, 40, ry, 1360, heavy=True)
    mono(b, f, col_x(0), ry + 16, "Pinned repositories", t, color=t["accent_text"])
    helv(b, f, "All repositories on GitHub  ↗", col_x(8), ry + 12, t, size=15, weight=500, w=span(4), align="right",
         color=t["accent_text"])
    return repo_cards(b, f, t, 40, ry + 50, 1360) + 90


def act_d(b, f, t, y):
    y = head(b, f, t, y, "03", "Activity", "D — a commit log as the centrepiece, with a 26-week strip and a language bar.")
    mono(b, f, col_x(0), y, "Last 26 weeks", t)
    heatmap(b, f, t, col_x(2), y - 20, 26, cell=16, gap=4, labels=False)
    bx, tot = col_x(8), 1400 - col_x(8)
    for name, pct, c in [("TypeScript", 0.38, t["accent"]), ("Python", 0.24, t["ink"]), ("Kotlin", 0.12, t["gray"]),
                         ("Other", 0.26, t["soft"])]:
        b.rect(f, "lang", bx, y + 10, tot * pct, 22, fill=c)
        bx += tot * pct
    lg = b.stack(f, "legend", col_x(8), y + 44, gap=18)
    for name, pct, c in [("TypeScript", 0.38, t["accent"]), ("Python", 0.24, t["ink"]), ("Kotlin", 0.12, t["gray"]),
                         ("Other", 0.26, t["soft"])]:
        b.text(lg, f"■ {name} {int(pct * 100)}%", 0, 0, size=11, family=MONO, color=t["ink"])
    ly = y + 180
    log = b.frame(f, "commit log", 40, ly, 1360, 330, fill=t["ink"])
    b.text(log, "$ git log --oneline --all  # github.com/Kallz02", 28, 24, size=14, family=MONO, color=t["gray"])
    for i, (h, d, repo, msg) in enumerate(COMMITS):
        ry = 70 + i * 56
        b.text(log, h, 28, ry, size=15, family=MONO, color="#3FB56A")
        b.text(log, d, 140, ry, size=15, family=MONO, color=t["gray"])
        b.text(log, f"Kallz02/{repo}", 300, ry, size=15, family=MONO, color=t["bg"])
        helv(b, log, msg, 520, ry - 2, t, size=17, color=t["bg"], w=800)
        b.rect(log, "rule", 28, ry + 36, 1304, 1, fill=t["gray"], opacity=0.3)
    b.text(log, "▍", 28, 296, size=16, family=MONO, color="#3FB56A")
    return ly + 330 + 110


def act_e(b, f, t, y):
    y = head(b, f, t, y, "03", "Activity", "E — pinned repositories only. No numbers, nothing to fake, always accurate.")
    return repo_cards(b, f, t, 40, y, 1360) + 90


def act_f(b, f, t, y):
    y = head(b, f, t, y, "03", "Activity", "F — one compact band: full-width heatmap, four numbers, the latest commit.")
    heatmap(b, f, t, 40, y - 20, 80, cell=13, gap=3.9, labels=False)
    sy = y + 150
    for i, (v, lab) in enumerate([("1,248", "Contributions"), ("23 d", "Longest streak"), ("TypeScript", "Top language"),
                                  ("6", "Pinned repos")]):
        cx = col_x(i * 3)
        rule(b, f, t, cx, sy, span(3), heavy=True)
        helv(b, f, v, cx, sy + 12, t, size=40, weight=700, tracking=-2, color=t["accent_text"] if i == 0 else t["ink"])
        mono(b, f, cx, sy + 62, lab, t)
    cy = sy + 120
    rule(b, f, t, 40, cy, 1360, soft=True)
    mono(b, f, col_x(0), cy + 20, "Latest", t, color=t["accent_text"])
    h, d, repo, msg = COMMITS[0]
    b.text(f, f"{h}  ·  {d}  ·  Kallz02/{repo}", col_x(2), cy + 20, size=13, family=MONO, color=t["gray"])
    helv(b, f, msg, col_x(6), cy + 16, t, size=17, weight=500, w=span(6))
    return cy + 70 + 110


def act_a(b, f, t, y):
    return sec_activity(b, f, t, y, "03")


# ---------------------------------------------------------------------------
# G — Theme toggles
# ---------------------------------------------------------------------------

def toggle_seg3(active):
    def draw(b, f, t, y):
        x = 1250
        for i, lab in enumerate(["Light", "Dark", "Auto"]):
            on = lab == active
            cell = b.frame(f, f"theme {lab}", x + i * 50, y + 26, 50, 34, fill=t["ink"] if on else "none",
                           stroke=t["ink"], strokeWeight=1.5, strokeAlign="inside")
            b.text(cell, lab, 0, 10, size=10, family=MONO, color=t["bg"] if on else t["ink"], w=50, align="center",
                   upper=True)
    return draw


def toggle_square(b, f, t, y):
    box = b.frame(f, "theme toggle", 1356, y + 22, 44, 44, fill="none", stroke=t["ink"], strokeWeight=1.5,
                  strokeAlign="inside")
    b.rect(box, "half", 12, 12, 10, 20, fill=t["ink"])
    b.rect(box, "outline", 12, 12, 20, 20, fill="none", stroke=t["ink"], strokeWeight=1.5, strokeAlign="inside")


def theme_frame(b, t, x0, label, toggle, note):
    tt = dict(t, toggle=toggle)
    f = page_frame(b, label, x0, tt, 1200)
    y = sec_header(b, f, tt)
    y = sec_hero(b, f, tt, y)
    nb = b.frame(f, "note", 40, y - 40, 1360, 56, fill=tt["accent"])
    b.text(nb, note, 20, 18, size=13, family=MONO, color=tt["on_accent"], upper=True, w=1320)
    b.add("node.set", ids=ids(f), props={"height": y + 30})
    return f


# ---------------------------------------------------------------------------
# I — Mobile timeline options
# ---------------------------------------------------------------------------

def m_frame(b, t, x0, label, h=1500):
    f = b.frame(None, label, x0, 0, 390, h, fill=t["bg"], clip=True)
    for i in range(4):
        b.rect(f, "column", 20 + i * 90, 0, 80, h, fill=t["ink"], opacity=0.04 if t["dark"] else 0.03)
    b.rect(f, "rule", 20, 24, 350, 2, fill=t["ink"])
    b.text(f, "02", 16, 38, size=56, family=t["font"], weight=700, color=t["accent"], tracking=-3)
    b.text(f, "Timeline", 100, 38, size=56, family=t["font"], weight=700, color=t["ink"], tracking=-3)
    return f


def m_detail(b, f, t, x, y, w, org, h=360):
    d = DETAIL[org]
    card = b.frame(f, f"detail {org}", x, y, w, h, fill=t["paper"], stroke=t["ink"], strokeWeight=1.5,
                   strokeAlign="inside")
    b.rect(card, "top", 0, 0, w, 6, fill=t["accent"])
    b.image(card, LOGO[d["logo"]], 16, 22, 44, 44, name="logo", preset="blackAndWhite")
    b.text(card, f"{d['tag']}  ·  {d['dates']}", 72, 24, size=9, family=MONO, color=t["accent_text"], upper=True, w=w - 88)
    b.text(card, d["length"], 72, 42, size=9, family=MONO, color=t["gray"], upper=True)
    helv(b, card, d["title"], 16, 82, t, size=22, weight=700, tracking=-0.6, w=w - 32)
    helv(b, card, d["org"], 16, 112, t, size=14, color=t["gray"], w=w - 32)
    fy = 146
    for i, (k, v) in enumerate(d["facts"]):
        b.rect(card, "rule", 16, fy + i * 40, w - 32, 1, fill=t["soft"])
        b.text(card, k, 16, fy + i * 40 + 12, size=9, family=MONO, color=t["gray"], upper=True)
        helv(b, card, v, 96, fy + i * 40 + 10, t, size=13, weight=500, w=w - 112)
    fy += len(d["facts"]) * 40 + 10
    if d["chips"]:
        chips = b.stack(card, "chips", 16, fy, w=w - 32, wrap=True, gap=5)
        for c in d["chips"]:
            b.pill(chips, c, fill="none", color=t["ink"], family=MONO, size=10, pad=(4, 7), radius=0, stroke=t["ink"], sw=1)
    if d["link"]:
        helv(b, card, d["link"], 16, h - 34, t, size=13, weight=500, color=t["accent_text"])
    return y + h


def mob_b(b, t, x0):
    f = m_frame(b, t, x0, "Mobile timeline · B — Year chips + list + bottom sheet", 1000)
    mono(b, f, 20, 116, "Pick a year", t)
    for i, yr in enumerate([2020, 2021, 2022, 2023, 2024, 2025]):
        on = yr == 2023
        c = b.frame(f, f"chip {yr}", 20 + i * 66, 140, 60, 40, fill=t["accent"] if on else "none", stroke=t["ink"],
                    strokeWeight=1, strokeAlign="inside")
        b.text(c, str(yr), 0, 11, size=15, family=t["font"], weight=700, color=t["on_accent"] if on else t["ink"],
               w=60, align="center")
    y = 206
    for org in ["Fintract Global", "Lejhro", "Zealyug", "VIT Vellore"]:
        d = DETAIL[org]
        b.rect(f, "rule", 20, y, 350, 1, fill=t["soft"])
        b.image(f, LOGO[d["logo"]], 20, y + 14, 40, 40, name="logo", preset="blackAndWhite")
        helv(b, f, d["org"].split(",")[0], 72, y + 12, t, size=16, weight=700, w=260)
        helv(b, f, d["title"], 72, y + 36, t, size=13, color=t["gray"], w=260)
        helv(b, f, "›", 350, y + 18, t, size=22, color=t["gray"])
        y += 70
    b.rect(f, "scrim", 0, 470, 390, 530, fill="#000000", opacity=0.45)
    sheet = b.frame(f, "sheet", 0, 520, 390, 480, fill=t["bg"], stroke=t["ink"], strokeWeight=1.5, strokeAlign="inside")
    b.rect(sheet, "handle", 175, 10, 40, 4, fill=t["gray"])
    m_detail(b, sheet, t, 20, 30, 350, "Fintract Global", h=380)
    b.text(sheet, "Swipe down to close  ·  ← → next entry", 20, 430, size=10, family=MONO, color=t["gray"], upper=True)
    return f


def mob_c(b, t, x0):
    f = m_frame(b, t, x0, "Mobile timeline · C — Scrollable mini Gantt + card", 970)
    mono(b, f, 20, 116, "Swipe the chart sideways · tap a bar", t)
    g = b.frame(f, "gantt scroller", 20, 140, 350, 380, fill=t["paper"], stroke=t["ink"], strokeWeight=1, strokeAlign="inside",
                clip=True)
    yw = 84
    off = -3 * yw + 10  # scrolled to 2020
    for i, yr in enumerate(range(2017, 2027)):
        xx = off + i * yw
        b.rect(g, "yr", xx, 0, 1, 380, fill=t["soft"])
        b.text(g, str(yr), xx + 6, 10, size=12, family=t["font"], weight=700, color=t["accent_text"] if yr == 2026 else t["ink"])
    for i, (o, role, s, e, lg, kind, cur, det) in enumerate(ENTRIES):
        ry = 44 + i * 46
        bx0, bx1 = off + (s - 2017) * yw, off + (e - 2017) * yw
        sel = o == "Fintract Global"
        if sel:
            b.rect(g, "ring", bx0 - 4, ry - 4, bx1 - bx0 + 8, 34, fill="none", stroke=t["accent"], strokeWeight=2.5,
                   strokeAlign="inside")
        if kind == "edu":
            b.rect(g, "bar", bx0, ry, max(bx1 - bx0, 10), 26, fill="none", stroke=t["ink"], strokeWeight=1.5, strokeAlign="inside")
        else:
            b.rect(g, "bar", bx0, ry, max(bx1 - bx0, 10), 26, fill=t["accent"] if cur else t["ink"])
        b.text(g, o.split()[0], max(bx1, bx0 + 10) + 6 if not cur else bx0 + 8, ry + 6, size=11, family=t["font"],
               weight=700, color=t["on_accent"] if cur else t["ink"])
    b.rect(f, "track", 20, 532, 350, 3, fill=t["soft"])
    b.rect(f, "thumb", 120, 531, 150, 5, fill=t["accent"])
    m_detail(b, f, t, 20, 560, 350, "Fintract Global", h=380)
    return f


def mob_d(b, t, x0):
    f = m_frame(b, t, x0, "Mobile timeline · D — Work / Education tabs + accordion", 960)
    for i, lab in enumerate(["Work · 4", "Education · 3"]):
        on = i == 0
        c = b.frame(f, lab, 20 + i * 175, 124, 175, 44, fill=t["ink"] if on else "none", stroke=t["ink"],
                    strokeWeight=1.5, strokeAlign="inside")
        b.text(c, lab, 0, 13, size=14, family=t["font"], weight=700, color=t["bg"] if on else t["ink"], w=175, align="center")
    y = 190
    for org in ["Fintract Global", "Lejhro", "Zealyug", "Formi"]:
        d = DETAIL[org]
        open_ = org == "Fintract Global"
        b.rect(f, "rule", 20, y, 350, 1, fill=t["ink"] if open_ else t["soft"])
        b.text(f, d["dates"], 20, y + 14, size=9, family=MONO, color=t["accent_text"] if open_ else t["gray"], upper=True)
        helv(b, f, d["org"], 20, y + 32, t, size=19, weight=700, tracking=-0.5)
        helv(b, f, d["title"], 20, y + 58, t, size=13, color=t["gray"])
        helv(b, f, "–" if open_ else "+", 340, y + 28, t, size=22, w=30, align="right",
             color=t["accent_text"] if open_ else t["ink"])
        y += 90
        if open_:
            y = m_detail(b, f, t, 20, y, 350, org, h=360) + 16
    b.rect(f, "rule", 20, y, 350, 1, fill=t["soft"])
    return f


# ---------------------------------------------------------------------------
# J — Timeline panel extras
# ---------------------------------------------------------------------------

J_OPTS = [("J1", "row", "links", "J1 — milestones row + previous/next links (current)"),
          ("J2", None, "links", "J2 — no milestones; previous/next links kept"),
          ("J3", "row", None, "J3 — milestones kept; no previous/next (click bars only)"),
          ("J4", None, None, "J4 — minimal: neither milestones nor previous/next"),
          ("J5", "strip", "arrows", "J5 — milestones on the year strip; arrow buttons + counter in the panel")]


def j_frame(b, t, x0, code, ms, pager, note):
    f = page_frame(b, f"Timeline · {code}", x0, t, 1400)
    y = sec_timeline_detail(b, f, t, 40, "Fintract Global", "02", ms=ms, pager=pager, note=note)
    b.add("node.set", ids=ids(f), props={"height": y - 60})
    return f


# ---------------------------------------------------------------------------


def build(png_dir: Path) -> B:
    b = B()
    b.load_font(FONTS / FONT[1])
    frames = []
    b.page("01 · Full page — no Work section", "#C6C9C2")
    frames.append(("page-light", full_page(b, L, 0, "Full page · light")))
    frames.append(("page-oled", full_page(b, D, 1520, "Full page · OLED")))
    b.page("02 · F — Activity options", "#C6C9C2")
    for i, (code, fn) in enumerate([("A", act_a), ("C", act_c), ("D", act_d), ("E", act_e), ("F", act_f)]):
        frames.append((f"activity-{code}", frame_for(b, L, i * 1520, f"Activity · {code}", fn)))
    frames.append(("activity-B", opt_activity_bars(b, L, 5 * 1520)))
    b.page("03 · G — Theme default", "#C6C9C2")
    frames.append(("theme-G1-system-light", theme_frame(b, L, 0, "Theme · G1 follow system (system = light)",
                                                         toggle_seg3("Auto"), "G1 · Follows the device setting — Light / Dark / Auto control; Auto selected")))
    frames.append(("theme-G1-system-dark", theme_frame(b, D, 1520, "Theme · G1 follow system (system = dark)",
                                                        toggle_seg3("Auto"), "G1 · Same control on a device set to dark — the page opens in OLED")))
    frames.append(("theme-G2-light-first", theme_frame(b, L, 3040, "Theme · G2 light first", toggle_square,
                                                        "G2 · Always opens light — one square toggle switches to OLED")))
    frames.append(("theme-G3-oled-first", theme_frame(b, D, 4560, "Theme · G3 OLED first", toggle_square,
                                                       "G3 · Always opens OLED — one square toggle switches to light")))
    b.page("04 · I — Mobile timeline", "#C6C9C2")
    frames.append(("mobile-A", mobile_timeline(b, L, 0, "Mobile timeline · A — Rail + tap to expand")))
    frames.append(("mobile-B", mob_b(b, L, 460)))
    frames.append(("mobile-C", mob_c(b, L, 920)))
    frames.append(("mobile-D", mob_d(b, L, 1380)))
    b.page("05 · J — Timeline panel extras", "#C6C9C2")
    for i, (code, ms, pager, note) in enumerate(J_OPTS):
        frames.append((f"timeline-{code}", j_frame(b, L, i * 1520, code, ms, pager, note)))
    png_dir.mkdir(parents=True, exist_ok=True)
    for name, ref in frames:
        b.add("file.export", ids=ids(ref), format="png", scale=1, path=str(png_dir / f"{name}.png"))
    return b


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    build(HERE / "exports-f-v7").dump(OUT / "f-v7.json")
    print(OUT / "f-v7.json")
