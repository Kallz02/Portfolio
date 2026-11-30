"""Direction F, round 6: Racing Green + OLED, Rethink Sans, Projects P2, clickable T2 timeline with a
right-hand detail panel (work and education), and the assembled full page (light + OLED).

    python3 design/figcraft/build_f_v6.py
    figcraft-cli run design/figcraft/build/f-v6.json --out design/figcraft/portfolio-f-round6.figcraft
"""

from __future__ import annotations

from pathlib import Path

from build_f import (LOGO, MONO, btn, col_x, head, helv, ids, mono, page_frame, rule, sec_activity,
                     sec_capabilities, sec_contact, sec_header, sec_hero, sec_lab, sec_work_index, span, year_x)
from build_f_more import DATES, ENTRIES, bar
from build_f_v4 import IF, arch_vertical, clients_row, numbered, tabs_thumbs, themed
from build_f_v5 import GREENS, milestones, strip
from figlib import B, shadow

HERE = Path(__file__).resolve().parent
OUT = HERE / "build"
FONTS = HERE / "assets" / "fonts"
FONT = ("Rethink Sans", "RethinkSans.ttf", 252)

RACING, RACING_OLED = GREENS[1]
LIGHT = themed(RACING, FONT[0], FONT[2])
DARK = themed(RACING_OLED, FONT[0], FONT[2])

# ---------------------------------------------------------------------------
# Full details for every timeline entry (sample copy marked *)
# ---------------------------------------------------------------------------

DETAIL = {
    "Fintract Global": dict(kind="work", tag="Full-time", logo="fg", title="SDE, Tech team", org="Fintract Global",
                            dates="May 2023 — Present", length="3 yrs 7 mos",
                            facts=[("Team", "Tech team"), ("Type", "Full-time"), ("Domain", "Fintech · open banking")],
                            chips=["Next.js", "Django", "Node.js", "MongoDB"],
                            points=["Product screens and flows in Next.js*", "Django services and REST APIs*",
                                    "Data models in MongoDB*"],
                            link="fintractglobal.com ↗"),
    "Lejhro": dict(kind="work", tag="Internship", logo="lej", title="Full-stack intern", org="Lejhro",
                   dates="May — Aug 2023", length="4 mos",
                   facts=[("Team", "Engineering"), ("Type", "Internship"), ("Domain", "Technology consulting")],
                   chips=["Next.js", "Node.js"],
                   points=["Company website in Next.js*", "Node.js backend features*", "Shipped to production*"],
                   link="lejhro.com ↗"),
    "Zealyug": dict(kind="work", tag="Internship", logo="zeal", title="Frontend intern", org="Zealyug",
                    dates="May — Jun 2023", length="2 mos",
                    facts=[("Team", "Frontend"), ("Type", "Internship"), ("Domain", "Hiring platform")],
                    chips=["React", "Redux", "Node.js"],
                    points=["React screens for the hiring flow*", "State management with Redux*", "API integration*"],
                    link="zealyug.com ↗"),
    "Formi": dict(kind="work", tag="Internship", logo="formi", title="Marketing intern", org="Formi",
                  dates="Apr — Jul 2022", length="4 mos",
                  facts=[("Team", "Marketing"), ("Type", "Internship"), ("Domain", "Growth")],
                  chips=["Growth", "Content"],
                  points=["Campaign and content work*", "Growth experiments*"], link=None),
    "VIT Vellore": dict(kind="edu", tag="Education", logo="vit", title="Integrated M.Tech, Computer Science",
                        org="VIT Vellore", dates="2020 — 2025", length="5-year programme",
                        facts=[("Degree", "Integrated M.Tech"), ("Branch", "Computer Science & Engineering"),
                               ("Score", "CGPA 7.35 (tentative)")],
                        chips=[],
                        points=["Coursework and projects in CS*", "Built InstafakeDetect during the programme*"],
                        link="vit.ac.in ↗"),
    "Delhi Public School": dict(kind="edu", tag="Education", logo="dps", title="Class 12 (CBSE) · PCMC",
                                org="Delhi Public School, Whitefield", dates="2018 — 2020", length="2 years",
                                facts=[("Board", "CBSE"), ("Stream", "PCMC"), ("Score", "88.4%")],
                                chips=["Physics", "Chemistry", "Maths", "Computer Science"],
                                points=[], link=None),
    "Chrysalis High": dict(kind="edu", tag="Education", logo="ch", title="Class 10 (CBSE)",
                           org="Chrysalis High, Whitefield", dates="2017 — 2018", length="Class 10",
                           facts=[("Board", "CBSE"), ("Score", "82.8%")], chips=[], points=[], link=None),
}
ORDER = [e[0] for e in ENTRIES]


def detail_panel(b, f, t, x, y, w, org, h=660, pager="links"):
    d = DETAIL[org]
    p = b.frame(f, f"detail {org}", x, y, w, h, fill=t["paper"], stroke=t["ink"], strokeWeight=1.5,
                strokeAlign="inside", effects=shadow("#00000022", 0, 18, 36))
    b.rect(p, "accent top", 0, 0, w, 8, fill=t["accent"])
    b.image(p, LOGO[d["logo"]], 24, 32, 60, 60, name="logo", preset="blackAndWhite")
    tg = b.stack(p, "tag", 100, 34)
    b.pill(tg, d["tag"], fill=t["accent"] if d["kind"] == "work" else "none", color=t["on_accent"] if d["kind"] == "work" else t["ink"],
           family=MONO, size=11, pad=(5, 10), radius=0, stroke=None if d["kind"] == "work" else t["ink"], sw=1)
    b.text(p, f"{d['dates']}  ·  {d['length']}", 100, 70, size=11, family=MONO, color=t["accent_text"], upper=True)
    helv(b, p, d["title"], 24, 116, t, size=28, weight=700, tracking=-0.8, w=w - 48, line="112%")
    oy = 116 + (70 if len(d["title"]) > 24 else 40)
    helv(b, p, d["org"], 24, oy, t, size=17, color=t["gray"], w=w - 48)
    fy = oy + 44
    for i, (k, v) in enumerate(d["facts"]):
        rule(b, p, t, 24, fy + i * 48, w - 48, soft=i > 0)
        mono(b, p, 24, fy + i * 48 + 17, k, t)
        helv(b, p, v, 120, fy + i * 48 + 14, t, size=15, weight=500, w=w - 144)
    fy += len(d["facts"]) * 48
    rule(b, p, t, 24, fy, w - 48)
    if d["chips"]:
        chips = b.stack(p, "chips", 24, fy + 16, w=w - 48, wrap=True, gap=6)
        for c in d["chips"]:
            b.pill(chips, c, fill="none", color=t["ink"], family=MONO, size=11, pad=(5, 9), radius=0, stroke=t["ink"], sw=1)
        fy += 72 if len(d["chips"]) > 3 else 56
    if d["points"]:
        mono(b, p, 24, fy + 8, "What I did*" if d["kind"] == "work" else "Highlights*", t, color=t["accent_text"])
        numbered(b, p, t, 24, fy + 32, w - 48, d["points"], size=14, gap=28)
        fy += 32 + len(d["points"]) * 28
    if d["link"]:
        helv(b, p, d["link"], 24, fy + 18, t, size=15, weight=500, color=t["accent_text"])
    # prev / next
    i = ORDER.index(org)
    prv = ORDER[i - 1] if i > 0 else None
    nxt = ORDER[i + 1] if i < len(ORDER) - 1 else None
    if pager == "links":
        rule(b, p, t, 24, h - 60, w - 48)
        if prv:
            helv(b, p, f"← {prv}", 24, h - 42, t, size=14, weight=500)
        if nxt:
            helv(b, p, f"{nxt} →", w - 24 - 200, h - 42, t, size=14, weight=500, w=200, align="right")
    elif pager == "arrows":
        b.text(p, f"{i + 1} / {len(ORDER)}", w - 24 - 150, 40, size=11, family=MONO, color=t["gray"])
        for k, sym in enumerate(["←", "→"]):
            bx = b.frame(p, "arrow", w - 24 - 76 + k * 40, 32, 36, 36, fill=t["ink"] if k else "none",
                         stroke=t["ink"], strokeWeight=1.5, strokeAlign="inside")
            helv(b, bx, sym, 0, 7, t, size=16, weight=500, w=36, align="center", color=t["bg"] if k else t["ink"])
    return y + h


def sec_timeline_detail(b, f, t, y, org="Fintract Global", num="03", ms="row", pager="links", note=None):
    y = head(b, f, t, y, num, "Timeline", note or "Click any bar — work or education — and its full details open on the right.")
    ax0, ax1 = col_x(0) + 48, col_x(8) - 20
    s_, e_ = DETAIL_SPAN[org]
    # strip with the selected entry's years tinted
    cw = (ax1 - ax0) / 10
    for i, yr in enumerate(range(2017, 2027)):
        cx = ax0 + i * cw
        on = s_ < yr + 1 and e_ > yr
        b.rect(f, "year cell", cx, y, cw, 60, fill=t["accent"] if on else "none", opacity=1 if on else None)
        helv(b, f, str(yr), cx + 8, y + 18, t, size=22, weight=700, tracking=-1, color=t["on_accent"] if on else t["ink"])
        b.rect(f, "col", cx, y, 1, 560, fill=t["soft"])
    rule(b, f, t, ax0, y + 60, ax1 - ax0, heavy=True)
    gy = y + 84
    for i, (o, role, s, e, lg, kind, cur, det) in enumerate(ENTRIES):
        ry = gy + i * 58
        bx0, bx1 = year_x(s, ax0, ax1, 2017.0, 2027.0), year_x(e, ax0, ax1, 2017.0, 2027.0)
        sel = o == org
        b.image(f, LOGO[lg], bx0 - 38, ry, 30, 30, name="logo", preset="blackAndWhite")
        if sel:
            b.rect(f, "selected ring", bx0 - 6, ry - 6, max(bx1 - bx0, 14) + 12, 42, fill="none", stroke=t["accent"],
                   strokeWeight=3, strokeAlign="inside")
        bar(b, f, t, bx0, ry, max(bx1 - bx0, 14), 30, kind, cur)
        inside = (bx1 - bx0) > (len(o) * 7.6 + 24)
        if inside:
            helv(b, f, o, bx0 + 12, ry + 7, t, size=14, weight=700 if sel else 500,
                 color=t["on_accent"] if cur else (t["ink"] if kind == "edu" else t["bg"]))
        else:
            helv(b, f, o, max(bx1, bx0 + 14) + 10, ry + 7, t, size=14, weight=700 if sel else 500,
                 color=t["ink"] if sel else t["gray"])
        if sel:  # connector toward the panel
            b.rect(f, "connector", max(bx1, bx0 + 14) + 6, ry + 15, col_x(8) + 20 - max(bx1, bx0 + 14) - 6, 1,
                   fill=t["accent"], dashes=[4, 4])
    my = gy + len(ENTRIES) * 58 + 6
    if ms == "row":
        milestones(b, f, t, ax0, ax1, my, label=False)
    elif ms == "strip":
        for yr, lab in [(2018 + 3 / 12, "Class 10"), (2020 + 3 / 12, "Class 12"), (2023 + 4 / 12, "First job"),
                        (2025 + 6 / 12, "M.Tech")]:
            xx = year_x(yr, ax0, ax1, 2017.0, 2027.0)
            b.rect(f, "milestone", xx - 7, y + 53, 14, 14, fill=t["ink"], rotation=45)
        my -= 40
    hint = "↖ Click a bar for details" + ("  ·  ← → keys move between entries" if pager else "")
    if ms == "strip":
        hint += "  ·  ◆ milestones on the year strip"
    mono(b, f, ax0, my + 44, hint, t)
    end = detail_panel(b, f, t, col_x(8) + 20, y - 10, 1400 - col_x(8) - 20, org, pager=pager)
    return max(end, my + 70) + 110


DETAIL_SPAN = {e[0]: (e[2], e[3]) for e in ENTRIES}


def sec_projects_p2(b, f, t, y, num="02"):
    y = head(b, f, t, y, num, "Projects", "Thumbnail tabs; the story sits left, the system diagram right.")
    y = tabs_thumbs(b, f, t, y) + 40
    mono(b, f, col_x(0), y, f"Case 05 — {IF['sector']}", t, color=t["accent_text"])
    helv(b, f, "Instafake\nDetect", col_x(0) - 4, y + 24, t, size=104, weight=700, tracking=-6, line="88%")
    helv(b, f, IF["overview"], col_x(0), y + 230, t, size=19, w=span(5), line="145%")
    numbered(b, f, t, col_x(0), y + 340, span(5), IF["did"], size=17, gap=44, ruled=True)
    row = b.stack(f, "ctas", col_x(0), y + 540, gap=12)
    btn(b, row, "View on GitHub  ↗", t)
    btn(b, row, "Live demo  ↗", t, primary=False)
    px = col_x(6)
    panel = b.frame(f, "diagram panel", px, y, span(6), 400, fill=t["paper"], stroke=t["ink"], strokeWeight=1,
                    strokeAlign="inside")
    mono(b, panel, 20, 18, "Architecture", t, color=t["accent_text"])
    arch_vertical(b, panel, t, 24, 52, span(6) - 48)
    cy = clients_row(b, f, t, px, y + 420, span(6), caption=True)
    return max(cy, y + 620) + 110


def undecided(b, f, t, y, code, text):
    tag = b.stack(f, "undecided", col_x(9), y + 120)
    b.pill(tag, f"UNDECIDED {code} · {text}", fill="#F2B70533" if not t["dark"] else "#F2B70522", color=t["ink"],
           family=MONO, size=11, pad=(6, 10), radius=0, stroke="#C99400", sw=1)


def full_page(b, t, x0, label):
    f = page_frame(b, label, x0, t, 14000)
    y = sec_header(b, f, t)
    y = sec_hero(b, f, t, y)
    w0 = y
    y = sec_work_index(b, f, t, y, "01")
    undecided(b, f, t, w0, "E", "work layout — showing A")
    y = sec_projects_p2(b, f, t, y, "02")
    y = sec_timeline_detail(b, f, t, y, "Fintract Global", "03")
    a0 = y
    y = sec_activity(b, f, t, y, "04")
    undecided(b, f, t, a0, "F", "activity — showing A")
    y = sec_capabilities(b, f, t, y, "05")
    y = sec_lab(b, f, t, y, "06")
    y = sec_contact(b, f, t, y, "07")
    b.add("node.set", ids=ids(f), props={"height": y})
    return f


def timeline_state(b, t, x0, org):
    f = page_frame(b, f"Timeline · selected — {org}", x0, t, 1400)
    y = sec_timeline_detail(b, f, t, 40, org)
    b.add("node.set", ids=ids(f), props={"height": y - 60})
    return f


def mobile_timeline(b, t, x0, label):
    W = 390
    f = b.frame(None, label, x0, 0, W, 1800, fill=t["bg"], clip=True)
    for i in range(4):
        b.rect(f, "column", 20 + i * 90, 0, 80, 1800, fill=t["ink"], opacity=0.04 if t["dark"] else 0.03)
    b.rect(f, "rule", 20, 24, 350, 2, fill=t["ink"])
    b.text(f, t.get("tl_num", "03"), 16, 38, size=56, family=t["font"], weight=700, color=t["accent"], tracking=-3)
    b.text(f, "Timeline", 100, 38, size=56, family=t["font"], weight=700, color=t["ink"], tracking=-3)
    mono(b, f, 20, 116, "Tap an entry for details", t)
    y = 150
    b.rect(f, "rail", 78, y, 2, 1520, fill=t["ink"])
    rows = [("Now", "Fintract Global"), ("2023", "Lejhro"), ("2023", "Zealyug"), ("2022", "Formi"),
            ("2025", "VIT Vellore"), ("2020", "Delhi Public School"), ("2018", "Chrysalis High")]
    for yr, org in rows:
        d = DETAIL[org]
        cur = org == "Fintract Global"
        helv(b, f, yr, 20, y + 2, t, size=16, weight=700, color=t["accent_text"] if cur else t["ink"])
        if d["kind"] == "work":
            b.rect(f, "dot", 72, y + 4, 14, 14, fill=t["accent"] if cur else t["ink"])
        else:
            b.rect(f, "dot", 72, y + 4, 14, 14, fill=t["bg"], stroke=t["ink"], strokeWeight=2, strokeAlign="inside")
        helv(b, f, d["org"].split(",")[0], 104, y, t, size=18, weight=700, tracking=-0.4)
        helv(b, f, d["title"], 104, y + 24, t, size=13, color=t["gray"], w=250)
        helv(b, f, "–" if cur or org == "VIT Vellore" else "+", 340, y, t, size=20, w=30, align="right",
             color=t["accent_text"] if cur else t["gray"])
        y += 64
        if cur or org == "VIT Vellore":
            ph = 300 if cur else 250
            card = b.frame(f, f"expanded {org}", 104, y - 8, 266, ph, fill=t["paper"], stroke=t["accent"],
                           strokeWeight=1.5, strokeAlign="inside")
            b.text(card, f"{d['dates']} · {d['length']}", 14, 14, size=9, family=MONO, color=t["accent_text"], upper=True, w=238)
            for i, (k, v) in enumerate(d["facts"]):
                b.text(card, k, 14, 44 + i * 40, size=9, family=MONO, color=t["gray"], upper=True)
                helv(b, card, v, 14, 58 + i * 40, t, size=13, weight=500, w=238)
            cy = 44 + len(d["facts"]) * 40 + 6
            if d["chips"]:
                chips = b.stack(card, "chips", 14, cy, w=238, wrap=True, gap=5)
                for c in d["chips"]:
                    b.pill(chips, c, fill="none", color=t["ink"], family=MONO, size=10, pad=(4, 7), radius=0, stroke=t["ink"], sw=1)
            if d["link"]:
                helv(b, card, d["link"], 14, ph - 34, t, size=13, weight=500, color=t["accent_text"])
            y += ph + 12
    b.add("node.set", ids=ids(f), props={"height": y + 40})
    return f


# ---------------------------------------------------------------------------


def build(png_dir: Path) -> B:
    b = B()
    b.load_font(FONTS / FONT[1])
    frames = []
    b.page("01 · Full page — Racing Green · Rethink Sans", "#C6C9C2")
    frames.append(("page-light", full_page(b, LIGHT, 0, "Full page · Racing Green (light)")))
    frames.append(("page-oled", full_page(b, DARK, 1520, "Full page · Racing Green (OLED)")))
    b.page("02 · Timeline — clickable states", "#C6C9C2")
    for i, org in enumerate(["Fintract Global", "Lejhro", "VIT Vellore", "Delhi Public School"]):
        frames.append((f"timeline-{i + 1}", timeline_state(b, LIGHT, i * 1520, org)))
    frames.append(("timeline-oled-vit", timeline_state(b, DARK, 4 * 1520, "VIT Vellore")))
    b.page("03 · Mobile timeline", "#C6C9C2")
    frames.append(("mobile-timeline-light", mobile_timeline(b, LIGHT, 0, "Mobile timeline · light")))
    frames.append(("mobile-timeline-oled", mobile_timeline(b, DARK, 460, "Mobile timeline · OLED")))
    png_dir.mkdir(parents=True, exist_ok=True)
    for name, ref in frames:
        b.add("file.export", ids=ids(ref), format="png", scale=1, path=str(png_dir / f"{name}.png"))
    return b


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    build(HERE / "exports-f-v6").dump(OUT / "f-v6.json")
    print(OUT / "f-v6.json")
