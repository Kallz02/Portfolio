"""Direction F, round 4: projects A1–A5 with full case detail (architecture, clients),
combined timelines T1–T4, teal light/dark schemes, dark mode in context, and fonts.

    python3 design/figcraft/build_f_v4.py
    figcraft-cli run design/figcraft/build/f-v4.json --out design/figcraft/portfolio-f-round4.figcraft
"""

from __future__ import annotations

from pathlib import Path

from build_f import (LOGO, MONO, TABS, WORK_ROWS, arch_diagram, btn, col_x, dl, head, helv, ids, mono,
                     page_frame, palette, rule, span, year_x)
from build_f_more import DATES, ENTRIES, TEAL, bar, scheme_hero
from figlib import PICS, B, shadow

HERE = Path(__file__).resolve().parent
OUT = HERE / "build"
FONTS = HERE / "assets" / "fonts"

# ---------------------------------------------------------------------------
# Teal schemes
# ---------------------------------------------------------------------------

TL1 = dict(TEAL, name="Teal · Concrete")
TL2 = palette("Teal · Paper", "#EFEDE6", "#F8F6F0", "#111513", "#85847D", "#D8D4CA", "#0F766E", "#F8F6F0")
TL3 = palette("Teal · White", "#F6F7F6", "#FFFFFF", "#0B1213", "#848B8A", "#DDE2E0", "#0A8F84", "#FFFFFF",
              accent_text="#077A70")
TL4 = palette("Teal · Mint tint", "#E6EEEA", "#F1F6F3", "#0B1512", "#7C8883", "#CBD8D2", "#006B61", "#F1F6F3")
TD1 = palette("Ink Teal", "#0D0F0F", "#161919", "#E9ECEB", "#8A9190", "#262B2A", "#2DD4BF", "#04110F", dark=True)
TD2 = palette("Deep Petrol", "#091614", "#0F201D", "#E1EEEA", "#82978F", "#1D332E", "#34D3B4", "#04110F", dark=True)
TD3 = palette("Graphite Teal", "#171716", "#201F1E", "#EDEBE6", "#8F8D87", "#2E2D2B", "#14B8A6", "#0A0A09", dark=True)
TD4 = palette("Midnight Teal", "#0A1120", "#111A2C", "#E5ECF5", "#8792A6", "#1F2A40", "#2EC4B6", "#06101E", dark=True)
TD5 = palette("OLED Teal", "#000000", "#0C0C0C", "#F2F2F0", "#8C8C88", "#222222", "#00C2A8", "#000000", dark=True)
TD6 = palette("Slate Teal", "#1B2124", "#232A2E", "#E8EDEF", "#8E9AA0", "#313A3F", "#5EEAD4", "#0B1214", dark=True)
LIGHT_TEALS = [TL1, TL2, TL3, TL4]
DARK_TEALS = [TD1, TD2, TD3, TD4, TD5, TD6]

FONT_KEEP = [("Schibsted Grotesk", "SchibstedGrotesk.ttf", 252), ("Geist", "Geist.ttf", 254),
             ("Instrument Sans", "InstrumentSans.ttf", 262)]
FONT_NEW = [("Hanken Grotesk", "HankenGrotesk.ttf", 258), ("Onest", "Onest.ttf", 250),
            ("Host Grotesk", "HostGrotesk.ttf", 254), ("Rethink Sans", "RethinkSans.ttf", 252),
            ("Albert Sans", "AlbertSans.ttf", 256), ("Funnel Sans", "FunnelSans.ttf", 250),
            ("Familjen Grotesk", "FamiljenGrotesk.ttf", 256), ("DM Sans", "DMSans.ttf", 254)]
FONT_NOTES = {
    "Schibsted Grotesk": "Kept · newspaper grotesk, confident",
    "Geist": "Kept · technical, modern",
    "Instrument Sans": "Kept · refined, slightly warm",
    "Hanken Grotesk": "Neutral, open, very readable",
    "Onest": "Geometric-humanist, friendly tech",
    "Host Grotesk": "Crisp contemporary grotesk",
    "Rethink Sans": "Sharp, product-UI feel",
    "Albert Sans": "Scandinavian, geometric warmth",
    "Funnel Sans": "Distinctive, modern display flavour",
    "Familjen Grotesk": "Editorial grotesk with character",
    "DM Sans": "Low-contrast, soft geometric",
}
BASE_FONT = "Schibsted Grotesk"


def themed(t, font=BASE_FONT, size=252):
    return dict(t, font=font, hero_size=size, font_vars=None)


# ---------------------------------------------------------------------------
# InstafakeDetect — full case content
# ---------------------------------------------------------------------------

IF = dict(
    name="InstafakeDetect", sector="ML · Side project", role="Solo — model, API and clients", kind="Side project",
    platform="API · Web · Android", stack="Python · scikit-learn · React · Angular · Android",
    link="GitHub ↗   Live ↗",
    overview="A machine-learning API that flags fake Instagram accounts, with three clients built on top of it: "
             "React, Angular and an Android app.",
    did=["Trained a classifier on public account features", "Served predictions through a REST API",
         "Built the React and Angular web clients", "Built the InstaDroid Android client"],
    highlights=["One API, three clients", "Live demos for both web clients", "Open source on GitHub"],
    clients=[("React client", "instareact.akshayk.dev", PICS / "instaReact-min.png"),
             ("Angular client", "instang.akshayk.dev", PICS / "instang-min.png"),
             ("Android client", "InstaDroid · demo video", PICS / "instadroid-min.webp")],
)
ACTIVE = 4  # tab index of InstafakeDetect


def arch_vertical(b, f, t, x, y, w):
    """Compact top-down architecture for narrow columns."""
    cw = (w - 40) / 3
    centers = []
    for i, (name, sub, _) in enumerate(IF["clients"]):
        bx = x + i * (cw + 20)
        box = b.frame(f, name, bx, y, cw, 72, fill=t["paper"], stroke=t["ink"], strokeWeight=1.5, strokeAlign="inside")
        helv(b, box, name, 14, 14, t, size=16, weight=700)
        b.text(box, sub.split(" ")[0], 14, 42, size=10, family=MONO, color=t["gray"])
        centers.append(bx + cw / 2)
        b.rect(f, "drop", bx + cw / 2 - 1, y + 72, 2, 32, fill=t["ink"])
    b.rect(f, "bus", centers[0], y + 102, centers[-1] - centers[0], 2, fill=t["ink"])
    mid = x + w / 2
    b.rect(f, "down", mid - 1, y + 104, 2, 34, fill=t["ink"])
    helv(b, f, "↓", mid - 8, y + 122, t, size=20, weight=500)
    aw = min(380, w * 0.62)
    api = b.frame(f, "api", mid - aw / 2, y + 150, aw, 76, fill=t["accent"])
    helv(b, api, "InstafakeDetect API", 18, 14, t, size=18, weight=700, color=t["on_accent"])
    b.text(api, "REST · predictions", 18, 46, size=11, family=MONO, color=t["on_accent"])
    b.rect(f, "down", mid - 1, y + 226, 2, 30, fill=t["ink"])
    helv(b, f, "↓", mid - 8, y + 240, t, size=20, weight=500)
    mdl = b.frame(f, "model", mid - aw / 2, y + 266, aw, 70, fill=t["ink"])
    helv(b, mdl, "ML model", 18, 13, t, size=18, weight=700, color=t["bg"])
    b.text(mdl, "scikit-learn classifier", 18, 42, size=11, family=MONO, color=t["gray"])
    return y + 336


def clients_row(b, f, t, x, y, w, ratio=0.56, caption=True, bw_=False):
    gw = (w - 40) / 3
    for i, (name, sub, img) in enumerate(IF["clients"]):
        gx = x + i * (gw + 20)
        b.image(f, img, gx, y, gw, gw * ratio, name=name, stroke=t["ink"], sw=1,
                preset="blackAndWhite" if bw_ else None)
        if caption:
            helv(b, f, name, gx, y + gw * ratio + 12, t, size=16, weight=700)
            b.text(f, sub, gx, y + gw * ratio + 36, size=11, family=MONO, color=t["gray"])
    return y + gw * ratio + (64 if caption else 0)


def numbered(b, f, t, x, y, w, items, size=16, gap=36, ruled=False):
    for j, it in enumerate(items):
        ry = y + j * gap
        if ruled:
            rule(b, f, t, x, ry, w, soft=j > 0)
        r = helv(b, f, f"0{j + 1}   {it}", x, ry + (12 if ruled else 0), t, size=size, w=w, weight=500 if ruled else None)
        b.style(r, 0, 2, textFills=[t["accent_text"]])
    return y + len(items) * gap


def text_block(b, f, t, x, y, w, label, body=None, items=None):
    rule(b, f, t, x, y, w, heavy=True)
    mono(b, f, x, y + 16, label, t, color=t["accent_text"])
    if body:
        helv(b, f, body, x, y + 44, t, size=16, w=w, line="150%")
    if items:
        numbered(b, f, t, x, y + 44, w, items, size=15, gap=46)
    return y + 44 + (4 * 46 if items else 120)


# --- tab styles ------------------------------------------------------------

def tabs_filled(b, f, t, y):
    rule(b, f, t, 40, y, 1360, heavy=True)
    for i, name in enumerate(TABS):
        cx = col_x(i * 2)
        act = i == ACTIVE
        if act:
            b.rect(f, "active tab", cx, y + 2, span(2) + (20 if i < 5 else 0), 70, fill=t["accent"])
        ink = t["on_accent"] if act else t["ink"]
        b.text(f, f"0{i + 1}", cx + 14, y + 16, size=12, family=MONO, color=ink if act else t["gray"])
        helv(b, f, name, cx + 14, y + 38, t, size=17, weight=500, color=ink)
        if i:
            b.rect(f, "tab rule", cx - 10, y + 2, 1, 70, fill=t["soft"])
    rule(b, f, t, 40, y + 72, 1360)
    return y + 72


def tabs_bignum(b, f, t, y):
    for i, name in enumerate(TABS):
        cx = col_x(i * 2)
        act = i == ACTIVE
        helv(b, f, f"0{i + 1}", cx, y, t, size=84, weight=700, tracking=-5, color=t["accent_text"] if act else t["soft"])
        helv(b, f, name, cx + 2, y + 92, t, size=15, weight=700 if act else 500, color=t["ink"] if act else t["gray"])
        if act:
            b.rect(f, "active bar", cx, y + 124, span(2), 6, fill=t["accent"])
    rule(b, f, t, 40, y + 130, 1360)
    return y + 130


def tabs_thumbs(b, f, t, y):
    thumbs = [WORK_ROWS[0][4], WORK_ROWS[1][4], WORK_ROWS[2][4], WORK_ROWS[3][4], PICS / "instaReact-min.png",
              PICS / "websock-min.webp"]
    for i, name in enumerate(TABS):
        cx = col_x(i * 2)
        act = i == ACTIVE
        b.image(f, thumbs[i], cx, y, span(2), 110, name="thumb", preset=None if act else "blackAndWhite",
                stroke=t["accent"] if act else t["soft"], sw=4 if act else 1)
        b.text(f, f"0{i + 1}", cx, y + 122, size=11, family=MONO, color=t["accent_text"] if act else t["gray"])
        helv(b, f, name, cx + 30, y + 120, t, size=15, weight=700 if act else 500, color=t["ink"] if act else t["gray"])
    rule(b, f, t, 40, y + 160, 1360, heavy=True)
    return y + 160


def tabs_segmented(b, f, t, y):
    sw_ = 1360 / 6
    for i, name in enumerate(TABS):
        cx = 40 + i * sw_
        act = i == ACTIVE
        b.rect(f, "segment", cx, y, sw_, 60, fill=t["ink"] if act else "none", stroke=t["ink"], strokeWeight=1.5,
               strokeAlign="inside")
        helv(b, f, name, cx, y + 20, t, size=16, weight=700 if act else 500, color=t["bg"] if act else t["ink"],
             w=sw_, align="center")
    return y + 60


def tabs_underline(b, f, t, y):
    tabs = b.stack(f, "tabs", col_x(0), y, gap=40)
    for i, name in enumerate(TABS):
        act = i == ACTIVE
        r = helv(b, tabs, f"0{i + 1} {name}", 0, 0, t, size=20, weight=700 if act else 500,
                 color=t["ink"] if act else t["gray"], underline=act)
        b.style(r, 0, 2, textFills=[t["accent_text"] if act else t["gray"]])
    rule(b, f, t, 40, y + 50, 1360)
    return y + 50


def pager(b, f, t, y):
    rule(b, f, t, 40, y, 1360, heavy=True)
    helv(b, f, "←  Previous: Lejhro", col_x(0), y + 24, t, size=18, weight=500)
    mono(b, f, 0, y + 28, "05 / 06", t, w=1440, align="center")
    helv(b, f, "Next: WS Ball Game  →", col_x(8), y + 24, t, size=18, weight=500, w=span(4), align="right")
    rule(b, f, t, 40, y + 70, 1360)
    return y + 70


# --- project variants --------------------------------------------------------

def pa1(b, t, x0, label="Projects · A1 — Filled tabs + spec column + architecture"):
    f = page_frame(b, label, x0, t, 3000)
    y = head(b, f, t, 40, "02", "Projects", "A1 — filled tabs; spec column on the left; architecture, clients and story on the right.")
    y = tabs_filled(b, f, t, y) + 48
    mw = span(3)
    mono(b, f, col_x(0), y, f"Case 05 — {IF['sector']}", t, color=t["accent_text"])
    helv(b, f, IF["name"], col_x(0), y + 24, t, size=40, weight=700, tracking=-1.8, w=mw)
    dl(b, f, t, col_x(0), y + 100, mw, [("Role", IF["role"]), ("Type", IF["kind"]), ("Platform", IF["platform"]),
                                        ("Stack", IF["stack"]), ("Links", IF["link"])], label_w=96, size=14, row_h=64)
    rx, rw = col_x(3), 1400 - col_x(3)
    rule(b, f, t, rx, y, rw, heavy=True)
    mono(b, f, rx, y + 16, "Architecture", t, color=t["accent_text"])
    ay = arch_diagram(b, f, t, rx, y + 56, rw)
    rule(b, f, t, rx, ay, rw, heavy=True)
    mono(b, f, rx, ay + 16, "Clients", t, color=t["accent_text"])
    cy = clients_row(b, f, t, rx, ay + 50, rw)
    cw = (rw - 40) / 3
    for i, (lab, body, items) in enumerate([("Overview", IF["overview"], None), ("What I built*", None, IF["did"]),
                                            ("Highlights", None, IF["highlights"])]):
        text_block(b, f, t, rx + i * (cw + 20), cy + 20, cw, lab, body, items)
    py = cy + 290
    mono(b, f, rx, py - 26, "* Sample copy — to be replaced with your own notes.", t)
    end = pager(b, f, t, py + 10)
    b.add("node.set", ids=ids(f), props={"height": end + 60})
    return f


def pa2(b, t, x0):
    f = page_frame(b, "Projects · A2 — Big-number tabs + full-width architecture", x0, t, 3000)
    y = head(b, f, t, 40, "02", "Projects", "A2 — oversized numbered tabs; the architecture is the hero, clients below.")
    y = tabs_bignum(b, f, t, y) + 40
    panel = b.frame(f, "diagram panel", 40, y, 1360, 470, fill=t["paper"], stroke=t["ink"], strokeWeight=1,
                    strokeAlign="inside")
    mono(b, panel, 24, 22, "Architecture", t, color=t["accent_text"])
    arch_diagram(b, panel, t, 300, 60, 1020)
    cap = b.frame(f, "caption", 40, y + 470 - 170, span(6), 170, fill=t["accent"])
    mono(b, cap, 24, 22, f"Case 05 — {IF['sector']}", t, color=t["on_accent"])
    helv(b, cap, IF["name"], 22, 52, t, size=68, weight=700, tracking=-3.5, color=t["on_accent"])
    fy = y + 510
    for i, (k, v) in enumerate([("Role", "Solo"), ("Platform", IF["platform"]), ("Stack", IF["stack"]), ("Links", IF["link"])]):
        cx = col_x(i * 3)
        rule(b, f, t, cx, fy, span(3), heavy=True)
        mono(b, f, cx, fy + 18, k, t)
        helv(b, f, v, cx, fy + 40, t, size=19, weight=700, w=span(3), tracking=-0.3,
             color=t["accent_text"] if k == "Links" else t["ink"])
    ty = fy + 140
    rule(b, f, t, col_x(0), ty, span(6), heavy=True)
    mono(b, f, col_x(0), ty + 18, "Overview", t, color=t["accent_text"])
    helv(b, f, IF["overview"], col_x(0), ty + 46, t, size=26, weight=500, w=span(6), line="135%", tracking=-0.5)
    rule(b, f, t, col_x(6), ty, span(6), heavy=True)
    mono(b, f, col_x(6), ty + 18, "What I built*", t, color=t["accent_text"])
    numbered(b, f, t, col_x(6), ty + 46, span(6), IF["did"], size=19, gap=52, ruled=True)
    gy = ty + 290
    rule(b, f, t, 40, gy, 1360, heavy=True)
    mono(b, f, col_x(0), gy + 16, "Clients", t, color=t["accent_text"])
    end = clients_row(b, f, t, 40, gy + 50, 1360)
    b.add("node.set", ids=ids(f), props={"height": end + 60})
    return f


def pa3(b, t, x0):
    f = page_frame(b, "Projects · A3 — Thumbnail tabs + story / architecture split", x0, t, 3000)
    y = head(b, f, t, 40, "02", "Projects", "A3 — tabs carry a thumbnail; the story sits left, the system diagram right.")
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
    b.add("node.set", ids=ids(f), props={"height": max(cy, y + 620) + 60})
    return f


def pa4(b, t, x0):
    f = page_frame(b, "Projects · A4 — Segmented control + figures + accordion + architecture", x0, t, 3000)
    y = head(b, f, t, 40, "02", "Projects", "A4 — segmented control; diagram and clients left, key figures and accordion right.")
    y = tabs_segmented(b, f, t, y) + 40
    lw = span(7)
    panel = b.frame(f, "diagram panel", col_x(0), y, lw, 400, fill=t["paper"], stroke=t["ink"], strokeWeight=1,
                    strokeAlign="inside")
    mono(b, panel, 20, 18, "Architecture", t, color=t["accent_text"])
    arch_vertical(b, panel, t, 24, 52, lw - 48)
    cy = clients_row(b, f, t, col_x(0), y + 420, lw)
    rx = col_x(7) + 20
    rw = 1400 - rx
    mono(b, f, rx, y, f"Case 05 — {IF['sector']}", t, color=t["accent_text"])
    helv(b, f, IF["name"], rx, y + 22, t, size=52, weight=700, tracking=-2.5, w=rw)
    for i, (v, lab) in enumerate([("3", "Clients"), ("1", "REST API"), ("ML", "scikit-learn")]):
        fx = rx + i * (rw / 3)
        rule(b, f, t, fx, y + 100, rw / 3 - 12, heavy=True)
        helv(b, f, v, fx, y + 112, t, size=56, weight=700, tracking=-3, color=t["accent_text"] if i == 0 else t["ink"])
        mono(b, f, fx, y + 180, lab, t)
    ay = y + 230
    acc = [("Overview", IF["overview"], None), ("What I built*", None, IF["did"]), ("Highlights", None, None),
           ("Links", None, None)]
    for i, (lab, body, items) in enumerate(acc):
        open_ = body is not None or items is not None
        rule(b, f, t, rx, ay, rw, heavy=i == 0)
        helv(b, f, lab, rx, ay + 18, t, size=20, weight=700)
        helv(b, f, "–" if open_ else "+", rx + rw - 30, ay + 12, t, size=26, weight=500, w=30, align="right",
             color=t["accent_text"] if open_ else t["ink"])
        if body:
            helv(b, f, body, rx, ay + 56, t, size=16, w=rw, line="150%")
            ay += 150
        elif items:
            numbered(b, f, t, rx, ay + 58, rw, items, size=15, gap=32)
            ay += 58 + 4 * 32 + 16
        else:
            ay += 62
    rule(b, f, t, rx, ay, rw)
    b.add("node.set", ids=ids(f), props={"height": max(ay, cy) + 80})
    return f


def pa5(b, t, x0):
    f = page_frame(b, "Projects · A5 — Underline tabs + sideways clients + architecture", x0, t, 3000)
    y = head(b, f, t, 40, "02", "Projects", "A5 — quiet underline tabs; client screens scroll sideways; full-width system diagram.")
    y = tabs_underline(b, f, t, y) + 40
    gx = 40
    for (name, sub, img), wpx in zip(IF["clients"], [760, 760, 520]):
        b.image(f, img, gx, y, wpx, 428, name=name, stroke=t["ink"], sw=1)
        mono(b, f, gx, y + 442, f"{name} — {sub}", t)
        gx += wpx + 20
    b.rect(f, "scroll track", 40, y + 480, 1360, 2, fill=t["soft"])
    b.rect(f, "scroll thumb", 40, y + 478, 620, 6, fill=t["accent"])
    mono(b, f, 1200, y + 496, "Drag or scroll  →", t, w=200, align="right")
    my = y + 540
    for i, (k, v) in enumerate([("Role", "Solo"), ("Platform", IF["platform"]), ("Stack", IF["stack"]), ("Links", IF["link"])]):
        cx = col_x(i * 3)
        rule(b, f, t, cx, my, span(3), heavy=True)
        mono(b, f, cx, my + 18, k, t)
        helv(b, f, v, cx, my + 40, t, size=19, weight=500, w=span(3), color=t["accent_text"] if k == "Links" else t["ink"])
    ty = my + 140
    helv(b, f, IF["name"], col_x(0) - 4, ty, t, size=92, weight=700, tracking=-5)
    helv(b, f, IF["overview"], col_x(7), ty + 10, t, size=20, w=span(5), line="145%")
    ay = ty + 150
    rule(b, f, t, 40, ay, 1360, heavy=True)
    mono(b, f, col_x(0), ay + 16, "Architecture", t, color=t["accent_text"])
    ay = arch_diagram(b, f, t, col_x(2), ay + 56, 1400 - col_x(2))
    rule(b, f, t, 40, ay, 1360, heavy=True)
    mono(b, f, col_x(0), ay + 16, "What I built*", t, color=t["accent_text"])
    numbered(b, f, t, col_x(2), ay + 16, span(5), IF["did"][:2], size=18, gap=40)
    numbered(b, f, t, col_x(7), ay + 16, span(5), IF["did"][2:], size=18, gap=40)
    b.add("node.set", ids=ids(f), props={"height": ay + 140})
    return f


# ---------------------------------------------------------------------------
# Timelines — combined options
# ---------------------------------------------------------------------------

def milestones(b, f, t, ax0, ax1, y, label=True):
    if label:
        mono(b, f, col_x(0), y + 2, "Milestones", t)
    for yr, lab in [(2018 + 3 / 12, "Class 10"), (2020 + 3 / 12, "Class 12"), (2023 + 4 / 12, "First job"),
                    (2025 + 6 / 12, "M.Tech")]:
        xx = year_x(yr, ax0, ax1, 2017.0, 2027.0)
        b.rect(f, "milestone", xx - 7, y, 14, 14, fill=t["accent"], rotation=45)
        mono(b, f, xx + 14, y + 2, lab, t, color=t["ink"])


def t1_swim_detail(b, t, x0, label="Timeline · T1 — Swimlanes + milestones + inline detail"):
    f = page_frame(b, label, x0, t, 2400)
    y = head(b, f, t, 40, "03", "Timeline", "T1 — A5's swimlanes, A2's milestones, and the selected row opens inline (A1/A4 detail).")
    gx0, gx1 = col_x(3), 1400
    for i, yr in enumerate(range(2017, 2027)):
        xx = year_x(yr, gx0, gx1, 2017.0, 2027.0)
        if i % 2 == 0:
            b.rect(f, "band", xx, y + 30, (gx1 - gx0) / 10, 1000, fill=t["ink"], opacity=0.035)
        helv(b, f, str(yr), xx + 8, y, t, size=15, weight=700, color=t["accent_text"] if yr == 2026 else t["ink"])
    rule(b, f, t, 40, y + 30, 1360, heavy=True)
    milestones(b, f, t, gx0, gx1, y + 50)
    ry = y + 90
    rule(b, f, t, 40, ry, 1360, soft=True)
    groups = [("Work", [e for e in ENTRIES if e[5] == "work"][::-1]), ("Education", [e for e in ENTRIES if e[5] == "edu"][::-1])]
    for g, items in groups:
        helv(b, f, g, col_x(0), ry + 18, t, size=22, weight=700, tracking=-0.6)
        ry += 60
        for org, role, s, e, lg, kind, cur, det in items:
            rule(b, f, t, 40, ry, 1360, soft=True)
            b.image(f, LOGO[lg], col_x(0), ry + 14, 44, 44, name="logo", preset="blackAndWhite")
            helv(b, f, org, col_x(0) + 60, ry + 14, t, size=18, weight=700, tracking=-0.4)
            helv(b, f, role, col_x(0) + 60, ry + 38, t, size=13, color=t["gray"])
            bx0, bx1 = year_x(s, gx0, gx1, 2017.0, 2027.0), year_x(e, gx0, gx1, 2017.0, 2027.0)
            bar(b, f, t, bx0, ry + 30, max(bx1 - bx0, 10), 12, kind, cur)
            mono(b, f, bx0, ry + 12, DATES[org], t, color=t["accent_text"] if cur else None, size=10)
            helv(b, f, "–" if cur else "+", 1370, ry + 16, t, size=22, color=t["accent_text"] if cur else t["gray"], w=30,
                 align="right")
            ry += 72
            if cur:  # inline detail
                panel = b.frame(f, "detail", col_x(0), ry, 1360, 170, fill=t["paper"], stroke=t["accent"],
                                strokeWeight=1.5, strokeAlign="inside")
                mono(b, panel, 24, 22, "May 2023 — Present  ·  Full-time", t, color=t["accent_text"])
                helv(b, panel, "Building open banking products across Next.js front ends and Django services.*",
                     24, 48, t, size=20, weight=500, w=span(6))
                chips = b.stack(panel, "chips", 24, 118, gap=8)
                for s_ in ["Next.js", "Django", "Node.js", "MongoDB"]:
                    b.pill(chips, s_, fill="none", color=t["ink"], family=MONO, size=12, pad=(6, 10), radius=0,
                           stroke=t["ink"], sw=1)
                for j, (k, v) in enumerate([("Company", "Fintract Global"), ("Team", "Tech team"), ("Site", "fintractglobal.com ↗")]):
                    mono(b, panel, span(7) + 20 + j * 170, 26, k, t)
                    helv(b, panel, v, span(7) + 20 + j * 170, 46, t, size=15, weight=500,
                         color=t["accent_text"] if v.endswith("↗") else t["ink"])
                ry += 190
        rule(b, f, t, 40, ry, 1360)
        ry += 10
    today = year_x(2026 + 10.9 / 12, gx0, gx1, 2017.0, 2027.0)
    b.rect(f, "today", today, y + 30, 2, ry - y - 30, fill=t["accent"])
    mono(b, f, today - 150, ry + 12, "Today — Nov 2026", t, color=t["accent_text"], w=146, align="right")
    b.add("node.set", ids=ids(f), props={"height": ry + 80})
    return f


def t2_gantt_focus(b, t, x0):
    f = page_frame(b, "Timeline · T2 — Year scrubber over a Gantt + year detail", x0, t, 2400)
    y = head(b, f, t, 40, "03", "Timeline", "T2 — A4's year strip drives A2's Gantt: the picked year lights up, details below.")
    ax0, ax1 = col_x(0) + 60, 1400
    cw = (ax1 - ax0) / 10
    sel = 2023
    for i, yr in enumerate(range(2017, 2027)):
        cx = ax0 + i * cw
        act = yr == sel
        if act:
            b.rect(f, "sel", cx, y, cw, 70, fill=t["accent"])
            b.rect(f, "sel band", cx, y + 70, cw, 520, fill=t["accent"], opacity=0.12)
        helv(b, f, str(yr), cx + 10, y + 16, t, size=34, weight=700, tracking=-1.5,
             color=t["on_accent"] if act else t["ink"])
        b.rect(f, "col", cx, y, 1, 590, fill=t["soft"])
    rule(b, f, t, ax0, y + 70, ax1 - ax0, heavy=True)
    for i, (org, role, s, e, lg, kind, cur, det) in enumerate(ENTRIES):
        ry = y + 96 + i * 64
        bx0, bx1 = year_x(s, ax0, ax1, 2017.0, 2027.0), year_x(e, ax0, ax1, 2017.0, 2027.0)
        in_sel = s < sel + 1 and e > sel
        b.image(f, LOGO[lg], bx0 - 42, ry - 2, 34, 34, name="logo", preset="blackAndWhite")
        bar(b, f, t, bx0, ry, max(bx1 - bx0, 16), 30, kind, cur)
        lab = f"{org} — {role}"
        if bx1 - bx0 > 330:
            helv(b, f, lab, bx0 + 12, ry + 7, t, size=14, weight=500,
                 color=t["on_accent"] if cur else t["ink"] if kind == "edu" else t["bg"])
        else:
            helv(b, f, lab, max(bx1, bx0 + 16) + 12, ry + 7, t, size=14, weight=700 if in_sel else 500,
                 color=t["ink"] if in_sel else t["gray"])
    my = y + 96 + 7 * 64 + 6
    milestones(b, f, t, ax0, ax1, my, label=False)
    dy = my + 70
    rule(b, f, t, 40, dy, 1360, heavy=True)
    helv(b, f, "2023", col_x(0) - 4, dy + 20, t, size=120, weight=700, tracking=-7, line="84%", color=t["accent_text"])
    helv(b, f, "Three roles began in one summer — during the 3rd year of the M.Tech at VIT Vellore.", col_x(4),
         dy + 30, t, size=22, weight=500, w=span(6), line="135%")
    cy = dy + 170
    for i, org in enumerate(["Fintract Global", "Lejhro", "Zealyug"]):
        e = next(x for x in ENTRIES if x[0] == org)
        cx = col_x(i * 4)
        rule(b, f, t, cx, cy, span(4), heavy=True)
        b.image(f, LOGO[e[4]], cx, cy + 24, 56, 56, name="logo", preset="blackAndWhite")
        mono(b, f, cx + 76, cy + 24, DATES[org], t, color=t["accent_text"] if e[6] else None)
        helv(b, f, e[1], cx + 76, cy + 44, t, size=22, weight=700, tracking=-0.5)
        helv(b, f, org, cx + 76, cy + 74, t, size=15, color=t["gray"])
        helv(b, f, e[7], cx, cy + 108, t, size=15, weight=500)
    b.add("node.set", ids=ids(f), props={"height": cy + 180})
    return f


def t3_calendar_panel(b, t, x0):
    f = page_frame(b, "Timeline · T3 — Year calendar + sticky detail panel", x0, t, 2400)
    y = head(b, f, t, 40, "03", "Timeline", "T3 — A3's calendar on the left; the picked card opens in a detail panel on the right.")
    gx0, gw = 40, span(9)
    cw = gw / 10
    for i, yr in enumerate(range(2017, 2027)):
        cx = gx0 + i * cw
        b.rect(f, "col rule", cx, y, 1, 560, fill=t["soft"])
        helv(b, f, str(yr), cx + 8, y + 14, t, size=26, weight=700, tracking=-1.2,
             color=t["accent_text"] if yr == 2026 else t["ink"])
    rule(b, f, t, gx0, y + 60, gw, heavy=True)
    rows = {"Chrysalis High": 0, "VIT Vellore": 0, "Delhi Public School": 1, "Formi": 1, "Fintract Global": 1,
            "Zealyug": 2, "Lejhro": 3}
    for org, role, s, e, lg, kind, cur, det in ENTRIES:
        c0, c1 = int(s) - 2017, int(e - 0.001) - 2017
        cx = gx0 + c0 * cw + 4
        wpx = (c1 - c0 + 1) * cw - 8
        ry = y + 76 + rows[org] * 116
        narrow = wpx < 140
        fill = t["accent"] if cur else (t["ink"] if kind == "work" else t["bg"])
        ink = t["on_accent"] if cur else (t["bg"] if kind == "work" else t["ink"])
        card = b.frame(f, f"card {org}", cx, ry, wpx, 104, fill=fill,
                       stroke=t["ink"] if kind == "edu" else (t["ink"] if cur else None),
                       strokeWeight=3 if cur else (1.5 if kind == "edu" else None),
                       strokeAlign="inside" if (kind == "edu" or cur) else None, clip=True)
        b.text(card, DATES[org], 10, 10, size=9, family=MONO, color=ink, tracking=0.5, upper=True, w=wpx - 20)
        helv(b, card, org, 10, 44 if narrow else 28, t, size=13 if narrow else 15, weight=700, color=ink, w=wpx - 20)
        helv(b, card, role, 10, 66 if narrow else 54, t, size=11, color=ink, w=wpx - 20)
    # detail panel
    px = col_x(9)
    pw = span(3)
    panel = b.frame(f, "detail panel", px, y, pw, 560, fill=t["paper"], stroke=t["ink"], strokeWeight=1.5,
                    strokeAlign="inside")
    b.rect(panel, "accent top", 0, 0, pw, 8, fill=t["accent"])
    b.image(panel, LOGO["fg"], 24, 32, 64, 64, name="logo", preset="blackAndWhite")
    mono(b, panel, 24, 112, "May 2023 — Present", t, color=t["accent_text"])
    helv(b, panel, "SDE, Tech team", 24, 134, t, size=26, weight=700, tracking=-0.8, w=pw - 48)
    helv(b, panel, "Fintract Global", 24, 170, t, size=16, color=t["gray"])
    rule(b, panel, t, 24, 210, pw - 48, soft=True)
    numbered(b, panel, t, 24, 226, pw - 48, ["Next.js product flows*", "Django services & APIs*", "MongoDB data models*"],
             size=14, gap=30)
    rule(b, panel, t, 24, 330, pw - 48, soft=True)
    chips = b.stack(panel, "chips", 24, 346, w=pw - 48, wrap=True, gap=6)
    for s_ in ["Next.js", "Django", "Node.js", "MongoDB"]:
        b.pill(chips, s_, fill="none", color=t["ink"], family=MONO, size=11, pad=(5, 8), radius=0, stroke=t["ink"], sw=1)
    helv(b, panel, "fintractglobal.com ↗", 24, 440, t, size=15, weight=500, color=t["accent_text"])
    mono(b, panel, 24, 476, "Selected — click any card", t)
    ly = y + 76 + 4 * 116 + 30
    for i, (lab, fill, st) in enumerate([("Work", t["ink"], None), ("Education", t["bg"], t["ink"]), ("Current", t["accent"], None)]):
        b.rect(f, "legend", col_x(i * 2), ly, 16, 16, fill=fill, stroke=st, strokeWeight=1.5 if st else None,
               strokeAlign="inside" if st else None)
        mono(b, f, col_x(i * 2) + 24, ly + 2, lab, t)
    b.add("node.set", ids=ids(f), props={"height": ly + 80})
    return f


def t4_axis_cards(b, t, x0):
    f = page_frame(b, "Timeline · T4 — Two-lane axis + card rail", x0, t, 2400)
    y = head(b, f, t, 40, "03", "Timeline", "T4 — A1's two lanes with logos and milestones; entries become a scrolling card rail.")
    ax0, ax1 = col_x(2), 1400
    for yr in range(2017, 2027):
        xx = year_x(yr, ax0, ax1, 2017.0, 2027.0)
        b.rect(f, "year", xx, y + 30, 1, 330, fill=t["soft"])
        helv(b, f, str(yr), xx + 8, y, t, size=15, weight=700, color=t["accent_text"] if yr == 2026 else t["ink"])
    rule(b, f, t, ax0, y + 30, ax1 - ax0)
    for lane, ly in [("Education", y + 50), ("Work", y + 190)]:
        helv(b, f, lane, col_x(0), ly + 10, t, size=24, weight=700, tracking=-0.8)
    rule(b, f, t, 40, y + 175, 1360, soft=True)
    lanes = {"Chrysalis High": (50, 0), "Delhi Public School": (50, 1), "VIT Vellore": (50, 0), "Formi": (190, 0),
             "Fintract Global": (190, 0), "Lejhro": (190, 1), "Zealyug": (190, 2)}
    for org, role, s, e, lg, kind, cur, det in ENTRIES:
        base, row = lanes[org]
        ry = y + base + 12 + row * 44
        bx0, bx1 = year_x(s, ax0, ax1, 2017.0, 2027.0), year_x(e, ax0, ax1, 2017.0, 2027.0)
        bar(b, f, t, bx0, ry, max(bx1 - bx0, 14), 28, kind, cur)
        b.image(f, LOGO[lg], bx0 + 2, ry + 2, 24, 24, name="logo", preset="blackAndWhite")
        lab = org
        if bx1 - bx0 > 300:
            helv(b, f, f"{org} — {role}", bx0 + 34, ry + 6, t, size=13, weight=500,
                 color=t["on_accent"] if cur else t["ink"])
        else:
            helv(b, f, lab, max(bx1, bx0 + 14) + 8, ry + 6, t, size=13, weight=500)
    milestones(b, f, t, ax0, ax1, y + 330, label=True)
    cy = y + 400
    rule(b, f, t, 40, cy, 1360, heavy=True)
    order = [e for e in ENTRIES][::-1]
    cx = 40
    for org, role, s, e, lg, kind, cur, det in order:
        cw = 300
        card = b.frame(f, f"card {org}", cx, cy + 30, cw, 230, fill=t["accent"] if cur else t["paper"],
                       stroke=t["ink"], strokeWeight=1, strokeAlign="inside")
        ink = t["on_accent"] if cur else t["ink"]
        b.image(card, LOGO[lg], 20, 20, 48, 48, name="logo", preset="blackAndWhite")
        b.text(card, ("Work" if kind == "work" else "Education") + "  ·  " + DATES[org], 20, 86, size=10, family=MONO,
               color=ink, tracking=0.5, upper=True)
        helv(b, card, role, 20, 108, t, size=20, weight=700, color=ink, w=cw - 40, tracking=-0.5)
        helv(b, card, org, 20, 160, t, size=14, color=ink, w=cw - 40)
        helv(b, card, det, 20, 190, t, size=13, weight=500, color=ink, w=cw - 40)
        cx += cw + 16
    b.rect(f, "rail track", 40, cy + 290, 1360, 2, fill=t["soft"])
    b.rect(f, "rail thumb", 40, cy + 288, 520, 6, fill=t["accent"])
    mono(b, f, 1200, cy + 306, "Scroll the rail  →", t, w=200, align="right")
    b.add("node.set", ids=ids(f), props={"height": cy + 360})
    return f


# ---------------------------------------------------------------------------
# Fonts
# ---------------------------------------------------------------------------

def font_board(b, t, x0):
    f = page_frame(b, "Fonts · Kept 3 + 8 in the same direction", x0, t, 4000)
    y = head(b, f, t, 40, "Aa", "Fonts", "Your three picks first, then eight similar grotesks. All free web fonts.")
    for fam, file, hs in FONT_KEEP + FONT_NEW:
        kept = (fam, file, hs) in FONT_KEEP
        rule(b, f, t, 40, y, 1360, heavy=True)
        mono(b, f, col_x(0), y + 18, fam, t, color=t["accent_text"], size=13)
        helv(b, f, FONT_NOTES[fam], col_x(0), y + 40, t, size=14, color=t["gray"], w=span(3))
        if kept:
            b.rect(f, "kept", col_x(0), y + 80, 54, 22, fill=t["accent"])
            b.text(f, "KEPT", col_x(0) + 8, y + 84, size=10, family=MONO, color=t["on_accent"], tracking=1)
        b.text(f, "Akshay Kalathil", col_x(3), y + 10, size=92, family=fam, weight=700, color=t["ink"], tracking=-4.5)
        b.text(f, "02 Projects · 2018—2026 · InstafakeDetect API", col_x(3), y + 120, size=28, family=fam, weight=500,
               color=t["ink"], tracking=-0.6)
        b.text(f, "Full-stack developer building web and mobile products with Next.js, Django and Node.js.",
               col_x(3), y + 164, size=17, family=fam, color=t["gray"], w=span(6))
        b.text(f, "Ag", col_x(10), y + 18, size=116, family=fam, weight=400, color=t["accent"], tracking=-3)
        y += 232
    rule(b, f, t, 40, y, 1360)
    b.add("node.set", ids=ids(f), props={"height": y + 60})
    return f


# ---------------------------------------------------------------------------


def build(png_dir: Path) -> B:
    b = B()
    for fam, file, hs in FONT_KEEP + FONT_NEW:
        b.load_font(FONTS / file)
    base = themed(TL1)
    frames = []
    b.page("01 · Projects — A1–A5 with full detail", "#BDC4C1")
    for i, fn in enumerate([pa1, pa2, pa3, pa4, pa5]):
        frames.append((f"projects-A{i + 1}", fn(b, base, i * 1520)))
    b.page("02 · Timeline — combined options T1–T4", "#BDC4C1")
    for i, fn in enumerate([t1_swim_detail, t2_gantt_focus, t3_calendar_panel, t4_axis_cards]):
        frames.append((f"timeline-T{i + 1}", fn(b, base, i * 1520)))
    b.page("03 · Teal — light schemes", "#BDC4C1")
    for i, p in enumerate(LIGHT_TEALS):
        frames.append((f"teal-light-{i + 1}", scheme_hero(b, themed(p), i * 1520)))
    b.page("04 · Teal — dark schemes", "#030505")
    for i, p in enumerate(DARK_TEALS):
        frames.append((f"teal-dark-{i + 1}", scheme_hero(b, themed(p), i * 1520)))
    b.page("05 · Dark mode in context", "#030505")
    frames.append(("dark-projects-A1-ink", pa1(b, themed(TD1), 0, label="Dark · Ink Teal — Projects A1")))
    frames.append(("dark-timeline-T1-petrol", t1_swim_detail(b, themed(TD2), 1520, label="Dark · Deep Petrol — Timeline T1")))
    b.page("06 · Fonts", "#BDC4C1")
    frames.append(("fonts-board", font_board(b, base, 0)))
    for i, (fam, file, hs) in enumerate(FONT_KEEP + FONT_NEW):
        frames.append((f"font-{i + 1:02d}", scheme_hero(b, themed(TL1, fam, hs), (i + 1) * 1520, label=f"Font · {fam}")))
    png_dir.mkdir(parents=True, exist_ok=True)
    for name, ref in frames:
        b.add("file.export", ids=ids(ref), format="png", scale=1, path=str(png_dir / f"{name}.png"))
    return b


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    build(HERE / "exports-f-v4").dump(OUT / "f-v4.json")
    print(OUT / "f-v4.json")
