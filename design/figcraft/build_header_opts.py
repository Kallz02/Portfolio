"""Sticky header options — desktop (1440 × 900 viewport, scrolled to Projects) and mobile (390 × 844,
scrolled to Timeline). OLED theme.

    python3 design/figcraft/build_header_opts.py
    ~/.dsh/crafts/bin/figcraft-cli run design/figcraft/build/header.json --out design/figcraft/header-options.figcraft
"""

from __future__ import annotations

from pathlib import Path

from build_f import MONO, helv, ids, mono, page_frame
from build_f_v6 import FONT, sec_projects_p2
from build_f_v7 import mob_c
from build_final import D
from figlib import B

HERE = Path(__file__).resolve().parent
OUT = HERE / "build"
FONTS = HERE / "assets" / "fonts"
SECTIONS = [("01", "Capabilities"), ("02", "Projects"), ("03", "Timeline"), ("04", "Activity"), ("05", "Contact")]


def toggle(b, f, t, x, y, s=36):
    box = b.frame(f, "theme toggle", x, y, s, s, fill=t["bg"], stroke=t["ink"], strokeWeight=1.5, strokeAlign="inside")
    i = s * 0.45
    b.rect(box, "half", (s - i) / 2, (s - i) / 2, i / 2, i, fill=t["ink"])
    b.rect(box, "outline", (s - i) / 2, (s - i) / 2, i, i, fill="none", stroke=t["ink"], strokeWeight=1.5,
           strokeAlign="inside")


def progress(b, f, t, y, w=1440, x=0, p=0.42):
    b.rect(f, "progress track", x, y, w, 1, fill=t["soft"])
    b.rect(f, "progress", x, y - 1, w * p, 3, fill=t["accent"])


def note(b, f, t, text, w=1440, y=None, h=40):
    nb = b.frame(f, "note", 0, (y if y is not None else 900 - h), w, h, fill=t["accent"])
    b.text(nb, text, 16, 13, size=12, family=MONO, color=t["on_accent"], upper=True, w=w - 32)


def desk(b, t, x0, label):
    f = page_frame(b, label, x0, t, 900)
    sec_projects_p2(b, f, t, 70, "02")
    return f


# ---------------------------------------------------------------------------
# Desktop options
# ---------------------------------------------------------------------------

def d_a(b, t, x0):  # current
    f = desk(b, t, x0, "Desktop · A — current: full 4-column bar")
    b.rect(f, "bar", 0, 0, 1440, 86, fill=t["bg"])
    for i, (a, c) in enumerate([("Akshay Kalathil", "Portfolio, 2026"), ("Full-stack developer", "Web, mobile, APIs"),
                                ("Index", "Capabilities, Projects, Timeline, Activity"), ("Contact", "akshay@akshayk.dev")]):
        helv(b, f, a, 40 + i * 345, 24, t, size=15, weight=500)
        helv(b, f, c, 40 + i * 345, 44, t, size=15, color=t["gray"])
    toggle(b, f, t, 1356, 22, 44)
    b.rect(f, "rule", 40, 84, 1360, 2, fill=t["ink"])
    b.rect(f, "progress", 40, 84, 1360 * 0.42, 2, fill=t["accent"])
    note(b, f, t, "A · Current — 86 px, always on; repeats the hero's info on every screen")
    return f


def d_b(b, t, x0):  # slim bar
    f = desk(b, t, x0, "Desktop · B — slim bar")
    b.rect(f, "bar", 0, 0, 1440, 52, fill=t["bg"])
    helv(b, f, "Akshay Kalathil", 40, 16, t, size=15, weight=700)
    row = b.stack(f, "index", 420, 18, gap=28)
    for n, s in SECTIONS:
        on = s == "Projects"
        b.text(row, f"{n} {s}", 0, 0, size=12, family=MONO, color=t["accent_text"] if on else t["gray"], upper=True,
               underline=on)
    toggle(b, f, t, 1364, 8, 36)
    progress(b, f, t, 51)
    note(b, f, t, "B · Slim bar — 52 px; shows only after the hero; name, mono index (active in green), toggle")
    return f


def d_c(b, t, x0):  # running head
    f = desk(b, t, x0, "Desktop · C — running head")
    b.rect(f, "bar", 0, 0, 1440, 60, fill=t["bg"])
    helv(b, f, "AK", 40, 15, t, size=26, weight=700, tracking=-1.2)
    helv(b, f, "02", 155, 15, t, size=26, weight=700, color=t["accent_text"], tracking=-1)
    helv(b, f, "Projects", 200, 15, t, size=26, weight=700, tracking=-1)
    mono(b, f, 1150, 25, "02 / 05", t)
    for i, a in enumerate(["↑", "↓"]):
        box = b.frame(f, "step", 1230 + i * 44, 12, 36, 36, fill=t["bg"], stroke=t["ink"], strokeWeight=1.5,
                      strokeAlign="inside")
        b.text(box, a, 0, 8, size=15, family=MONO, color=t["ink"], w=36, align="center")
    toggle(b, f, t, 1364, 12, 36)
    progress(b, f, t, 59)
    note(b, f, t, "C · Running head — 60 px; the current section's number + title, like a book's page header; "
                  "↑ ↓ jump sections")
    return f


def d_d(b, t, x0):  # corner index
    f = desk(b, t, x0, "Desktop · D — corner index, no bar")
    box = b.frame(f, "corner index", 1196, 20, 204, 214, fill=t["paper"], stroke=t["ink"], strokeWeight=1,
                  strokeAlign="inside")
    mono(b, box, 14, 14, "Index", t)
    for i, (n, s) in enumerate(SECTIONS):
        on = s == "Projects"
        if on:
            b.rect(box, "active", 0, 38 + i * 30, 204, 28, fill=t["accent"])
        b.text(box, f"{n}  {s}", 14, 44 + i * 30, size=14, family=t["font"], weight=600 if on else 400,
               color=t["on_accent"] if on else t["ink"])
    toggle(b, f, t, 1364, 244, 36)
    note(b, f, t, "D · Corner index — no bar at all; a small boxed index floats top-right, collapses to '02 ▾' "
                  "while scrolling")
    return f


def d_e(b, t, x0):  # bottom dock
    f = desk(b, t, x0, "Desktop · E — bottom dock")
    dock = b.stack(f, "dock", 0, 0, gap=0, cross="center")
    cell = lambda label, on=False, w=None: b.pill(dock, label, fill=t["accent"] if on else t["paper"],
                                                  color=t["on_accent"] if on else t["ink"], family=MONO, size=12,
                                                  pad=(14, 18), radius=0, stroke=t["ink"], sw=1, w=w)
    cell("AK")
    for n, s in SECTIONS:
        cell(f"{n} {s}".upper() if s == "Projects" else n, on=s == "Projects")
    cell("◐")
    b.add("node.set", ids=ids(dock), props={"x": 720 - 230, "y": 900 - 40 - 70})
    note(b, f, t, "E · Bottom dock — no top bar; a square dock floats bottom-centre; active section expands to "
                  "show its name")
    return f


def d_f(b, t, x0):  # hide on scroll
    f = desk(b, t, x0, "Desktop · F — hides on scroll")
    b.rect(f, "bar", 0, 0, 1440, 52, fill=t["bg"])
    helv(b, f, "Akshay Kalathil", 40, 16, t, size=15, weight=700)
    row = b.stack(f, "index", 420, 18, gap=28)
    for n, s in SECTIONS:
        on = s == "Projects"
        b.text(row, f"{n} {s}", 0, 0, size=12, family=MONO, color=t["accent_text"] if on else t["gray"], upper=True,
               underline=on)
    toggle(b, f, t, 1364, 8, 36)
    progress(b, f, t, 51)
    mono(b, f, 1180, 70, "↑ scrolling up — bar slides in", t, color=t["accent_text"])
    note(b, f, t, "F · Hide on scroll — the B bar slides away while you scroll down and returns when you scroll "
                  "up; only the 3 px progress line stays")
    return f


# ---------------------------------------------------------------------------
# Mobile options (on top of the mobile timeline screen)
# ---------------------------------------------------------------------------

def mob(b, t, x0, label):
    f = mob_c(b, t, x0)
    b.add("node.set", ids=ids(f), props={"name": label, "height": 844})
    b.rect(f, "renumber", 14, 36, 84, 64, fill=t["bg"])  # mob_c says 02; Timeline is 03 on the live site
    b.text(f, "03", 16, 38, size=56, family=t["font"], weight=700, color=t["accent"], tracking=-3)
    return f


def m_note(b, f, t, text):
    note(b, f, t, text, w=390, y=844 - 64, h=64)


def menu_btn(b, f, t, x, y, s=40, fill=None, color=None, label="Menu"):
    box = b.frame(f, "menu", x, y, s if label == "≡" else 64, s, fill=fill or t["bg"], stroke=t["ink"],
                  strokeWeight=1.5, strokeAlign="inside")
    b.text(box, label, 0, s / 2 - 7, size=12 if label != "≡" else 20, family=MONO, color=color or t["ink"],
           upper=True, w=(s if label == "≡" else 64), align="center")


def m_a(b, t, x0):
    f = mob(b, t, x0, "Mobile · A — current")
    b.rect(f, "bar", 0, 0, 390, 64, fill=t["bg"])
    helv(b, f, "Akshay Kalathil", 20, 14, t, size=15, weight=500)
    helv(b, f, "Portfolio, 2026", 20, 34, t, size=15, color=t["gray"])
    toggle(b, f, t, 326, 10, 44)
    b.rect(f, "rule", 20, 62, 350, 2, fill=t["ink"])
    m_note(b, f, t, "A · Current — 64 px, name + toggle, no way to jump sections")
    return f


def m_b(b, t, x0):
    f = mob(b, t, x0, "Mobile · B — compact bar + menu")
    b.rect(f, "bar", 0, 0, 390, 52, fill=t["bg"])
    helv(b, f, "AK", 20, 13, t, size=22, weight=700, tracking=-1)
    mono(b, f, 72, 20, "03 Timeline", t, color=t["accent_text"])
    menu_btn(b, f, t, 306, 6)
    progress(b, f, t, 51, w=390)
    m_note(b, f, t, "B · Compact bar — 52 px; initials, current section, Menu opens the full-screen index")
    return f


def m_c(b, t, x0):
    f = mob(b, t, x0, "Mobile · C — floating button")
    progress(b, f, t, 1, w=390)
    box = b.frame(f, "fab", 390 - 20 - 56, 844 - 64 - 20 - 56, 56, 56, fill=t["accent"])
    b.text(box, "≡", 0, 14, size=24, family=MONO, color=t["on_accent"], w=56, align="center")
    m_note(b, f, t, "C · No bar — a green square button bottom-right opens the index; thin progress line on top")
    return f


def m_d(b, t, x0):
    f = mob(b, t, x0, "Mobile · D — bottom tab bar")
    bar = b.frame(f, "tabs", 0, 844 - 64 - 60, 390, 60, fill=t["bg"])
    b.rect(bar, "rule", 0, 0, 390, 2, fill=t["ink"])
    for i, (n, s) in enumerate(SECTIONS):
        on = s == "Timeline"
        if on:
            b.rect(bar, "active", i * 78, 2, 78, 58, fill=t["accent"])
        b.text(bar, n, i * 78, 12, size=16, family=t["font"], weight=700, w=78, align="center",
               color=t["on_accent"] if on else t["ink"])
        b.text(bar, s[:8], i * 78, 36, size=9, family=MONO, upper=True, w=78, align="center",
               color=t["on_accent"] if on else t["gray"])
    m_note(b, f, t, "D · Bottom tabs — five numbered tabs, active in green; thumb-friendly")
    return f


def m_e(b, t, x0):
    f = mob(b, t, x0, "Mobile · E — running head")
    b.rect(f, "bar", 0, 0, 390, 56, fill=t["bg"])
    helv(b, f, "03", 20, 12, t, size=26, weight=700, color=t["accent_text"], tracking=-1)
    helv(b, f, "Timeline", 62, 12, t, size=26, weight=700, tracking=-1)
    menu_btn(b, f, t, 306, 8)
    progress(b, f, t, 55, w=390)
    m_note(b, f, t, "E · Running head — current section as the title; Menu opens the index")
    return f


def m_menu(b, t, x0):
    f = b.frame(None, "Mobile · menu overlay (B, C, E)", x0, 0, 390, 844, fill=t["bg"], clip=True)
    helv(b, f, "AK", 20, 13, t, size=22, weight=700, tracking=-1)
    menu_btn(b, f, t, 306, 6, label="Close")
    b.rect(f, "rule", 20, 60, 350, 2, fill=t["ink"])
    for i, (n, s) in enumerate(SECTIONS):
        y = 90 + i * 84
        on = s == "Timeline"
        helv(b, f, n, 20, y, t, size=48, weight=700, color=t["accent_text"], tracking=-2)
        helv(b, f, s, 100, y, t, size=48, weight=700, color=t["ink"] if not on else t["accent_text"], tracking=-2)
        b.rect(f, "rule", 20, y + 70, 350, 1, fill=t["soft"])
    mono(b, f, 20, 540, "Theme", t)
    toggle(b, f, t, 20, 562, 44)
    mono(b, f, 20, 640, "Contact", t)
    helv(b, f, "akshay@akshayk.dev", 20, 662, t, size=20, weight=500, underline=True)
    m_note(b, f, t, "Menu — full-screen index; tap a section to jump; also holds the theme toggle")
    return f


def build(png_dir: Path) -> B:
    b = B()
    b.load_font(FONTS / FONT[1])
    frames = []
    b.page("01 · Desktop header options", "#C6C9C2")
    for i, fn in enumerate([d_a, d_b, d_c, d_d, d_e, d_f]):
        frames.append((f"desktop-{'ABCDEF'[i]}", fn(b, D, i * 1520)))
    b.page("02 · Mobile header options", "#C6C9C2")
    for i, fn in enumerate([m_a, m_b, m_c, m_d, m_e, m_menu]):
        frames.append((f"mobile-{'ABCDEX'[i]}", fn(b, D, i * 460)))
    png_dir.mkdir(parents=True, exist_ok=True)
    for name, ref in frames:
        b.add("file.export", ids=ids(ref), format="png", scale=1, path=str(png_dir / f"{name}.png"))
    return b


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    build(HERE / "exports-header").dump(OUT / "header.json")
    print(OUT / "header.json")
