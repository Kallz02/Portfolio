"""Build portfolio-ui-options.figcraft: an audit of the current site and three
redesign directions (desktop 1440 + mobile 390 each).

    python3 design/figcraft/build_options.py
    figcraft-cli run design/figcraft/build/options.json --out design/figcraft/portfolio-ui-options.figcraft
"""

from __future__ import annotations

from pathlib import Path

from figlib import PICS, STATIC, B, shadow

HERE = Path(__file__).resolve().parent
OUT = HERE / "build"

# ---------------------------------------------------------------------------
# Content (shared by every option, taken from the current site)
# ---------------------------------------------------------------------------

EMAIL = "akshay@akshayk.dev"
PHOTO = PICS / "IMG_4296.jpg"

EXPERIENCE = [
    ("Fintract Global", "SDE, Tech team", "May 2023 — Present", ["Next.js", "Django", "MongoDB"], STATIC / "exp" / "fg.jpg"),
    ("Lejhro", "Full-stack intern", "May — Aug 2023", ["Next.js", "Node.js"], STATIC / "exp" / "lej.png"),
    ("Zealyug", "Frontend intern", "May — Jun 2023", ["React", "Redux", "Node.js"], STATIC / "exp" / "zeal.jpeg"),
    ("Formi", "Marketing intern", "Apr — Jul 2022", ["Growth", "Content"], STATIC / "exp" / "formi.png"),
]
EDUCATION = ("VIT Vellore", "Integrated M.Tech, Computer Science", "2020 — 2025", STATIC / "exp" / "vit.jpg")

WORK = [
    ("Fintract Global", "Open banking platform", "Next.js · Django · MongoDB", "fintractglobal.com", PICS / "pro" / "fin2.webp"),
    ("Tuning Thoughts", "Product website", "React · Node.js", "tuning-thoughts.com", PICS / "pro" / "tune.webp"),
    ("Zealyug", "Marketing site and dashboard", "React · Redux · Node.js", "zealyug.com", PICS / "pro" / "zeal.webp"),
    ("Lejhro", "Company website", "Next.js · Node.js", "lejhro.com", PICS / "pro" / "lej1.webp"),
]

SIDE = [
    ("ML · API", "InstafakeDetect", "API that flags fake Instagram accounts, with Angular and Android clients.", "Code ↗   Live ↗"),
    ("Realtime", "WebSocket Ball Game", "A small multiplayer game over WebSockets.", "Code ↗   Live ↗"),
    ("Tooling", "arch_setup.sh", "One script that sets up my Arch dev environment.", "Code ↗"),
    ("Web", "This portfolio", "SvelteKit 5, prerendered on Cloudflare Pages.", "Code ↗"),
]

STACK = [
    ("Frontend", ["Next.js", "React", "TypeScript", "SvelteKit", "Angular"]),
    ("Backend", ["Node.js", "Django", "Postgres", "MySQL", "MongoDB"]),
    ("Mobile", ["Kotlin", "Jetpack Compose", "Java"]),
    ("Infra & ML", ["Docker", "Kubernetes", "AWS", "Linux", "Python", "scikit-learn"]),
]

HEADLINE_A = "I build web &\nmobile products\nthat ship."
SUB = "Full-stack developer working with Next.js, Django and Node.js. Currently building fintech products at Fintract Global."

MONO = "JetBrains Mono"


def menu_icon(b: B, parent, x, y, color, w=22):
    for i in range(3):
        b.rect(parent, "menu line", x, y + i * 7, w, 2, fill=color, cornerRadius=1)


def section_label(b: B, parent, x, y, text, color, family=MONO, size=13):
    b.text(parent, text, x, y, size=size, color=color, family=family, tracking=1.2, upper=True)


# ===========================================================================
# 00 · Audit of the current site
# ===========================================================================

AUDIT_ISSUES = [
    ("Navigation", "Three navs on mobile (header, a sticky blue strip and a bottom bar) repeat the same links."),
    ("Hierarchy", "No clear first action: no email or contact button in the hero, the résumé hides in the header."),
    ("Color", "Navy background, teal offset shadows and six badge colours (yellow, purple, blue, red…) all compete."),
    ("Motion", "The project strip scrolls by itself; it is hard to read and to click."),
    ("Content", "Work appears twice (carousel + timeline). Typos: “Programing”, “MogoDB”, “brigthness”."),
    ("Layout", "Experience timeline zig-zags with large empty gaps; Tech boxes use a lot of space for a few words."),
    ("Consistency", "Light and dark themes use different accents; card shadows, radii and borders vary per section."),
]


def audit(b: B, shots: Path):
    b.page("00 · Current site audit", "#E9E7E1")
    f = b.frame(None, "AUDIT · Current site", 0, 0, 1640, 1500, fill="#F6F5F1", cornerRadius=24)
    b.text(f, "Current site — what's not working", 64, 56, size=40, family="Inter", weight=600, color="#161616", tracking=-1)
    b.text(f, "Screenshots of akshayk.dev as deployed today (desktop dark, mobile light).", 64, 112, size=16, color="#6B6964")
    b.image(f, shots / "home-1440-dark.png", 64, 170, 420, 1265, radius=12, stroke="#D9D6CE", name="desktop dark")
    b.image(f, shots / "home-390-light.png", 516, 170, 236, 1265, radius=12, stroke="#D9D6CE", name="mobile light")
    y = 176
    for i, (head, body) in enumerate(AUDIT_ISSUES, 1):
        b.ellipse(f, "issue dot", 800, y + 2, 28, 28, fill="#161616")
        b.text(f, str(i), 800, y + 7, size=13, family=MONO, color="#F6F5F1", w=28, align="center")
        b.text(f, head, 846, y, size=20, weight=600, color="#161616")
        b.text(f, body, 846, y + 32, size=16, color="#55534E", w=720, line="150%")
        y += 128
    b.rect(f, "fix box", 800, y + 20, 776, 250, fill="#ECEAE3", cornerRadius=16)
    b.text(f, "Every option below fixes these the same way", 828, y + 44, size=18, weight=600, color="#161616")
    fixes = (
        "• One navigation: top bar on desktop, compact bar + menu on mobile\n"
        "• Hero with name, one-line value, “Email me” and “Résumé” buttons\n"
        "• One accent colour per theme, matched in light and dark\n"
        "• Work shown once: experience list + 4 shipped products, no auto-scroll\n"
        "• Compact stack, side projects as small cards, typos fixed\n"
        "• Email CTA at the end of every page; Blog links to blog.akshayk.dev"
    )
    b.text(f, fixes, 828, y + 84, size=15, color="#3F3D39", w=720, line="170%")
    return f


# ===========================================================================
# Option A · Paper & Ink (refined neo-brutalism)
# ===========================================================================

A_LIGHT = dict(bg="#F4F0E8", surface="#FFFDF8", ink="#141414", muted="#5C5A55", accent="#FF5A1F",
               tint="#FFE1D2", on_accent="#141414", shadow="#141414", band="#141414", band_text="#F4F0E8")
A_DARK = dict(bg="#141414", surface="#1E1D1B", ink="#F4F0E8", muted="#A8A49B", accent="#FF6B35",
              tint="#3A2216", on_accent="#141414", shadow="#FF6B35", band="#FF6B35", band_text="#141414")
A_FONT = "Mabry Pro"


def a_card(b: B, parent, name, x, y, w, h, t, *, off=6, radius=16, fill=None):
    return b.frame(parent, name, x, y, w, h, fill=fill or t["surface"], stroke=t["ink"],
                   strokeWeight=2, strokeAlign="inside", cornerRadius=radius,
                   effects=shadow(t["shadow"], off, off))


def a_button(b: B, parent, label, t, *, primary=True, size=18, w=None, h=None):
    return b.pill(parent, label, fill=t["accent"] if primary else t["surface"],
                  color=t["on_accent"] if primary else t["ink"], family=A_FONT, size=size,
                  pad=(14, 26), stroke=t["ink"], sw=2, effects=shadow(t["shadow"], 4, 4), w=w, h=h)


def a_chip(b: B, parent, label, t, size=12):
    return b.pill(parent, label, family=MONO, size=size, color=t["ink"], pad=(5, 11),
                  stroke=t["ink"], sw=1.5)


def a_header(b: B, f, t, x0, y0, label, title, size=56):
    section_label(b, f, x0, y0, label, t["accent"])
    b.text(f, title, x0, y0 + 26, size=size, family=A_FONT, color=t["ink"], tracking=-1.5)


def option_a_desktop(b: B, x0: float):
    t = A_LIGHT
    W, H = 1440, 4170
    f = b.frame(None, "A · Paper & Ink — Desktop (light)", x0, 0, W, H, fill=t["bg"], clip=True)
    # nav
    b.text(f, "Akshay Kalathil", 64, 28, size=22, family=A_FONT, color=t["ink"])
    nav = b.stack(f, "nav links", 520, 30, gap=40)
    for item in ["Work", "Projects", "Stack", "Blog ↗"]:
        b.text(nav, item, 0, 0, size=17, family=A_FONT, color=t["ink"])
    right = b.stack(f, "nav actions", 1076, 18, w=300, gap=12, align="max", cross="center")
    tog = b.frame(right, "theme toggle", 0, 0, 44, 44, fill=t["surface"], stroke=t["ink"], strokeWeight=2,
                  strokeAlign="inside", cornerRadius=22)
    b.ellipse(tog, "moon", 13, 13, 18, 18, fill=t["ink"])
    b.ellipse(tog, "moon cut", 19, 10, 15, 15, fill=t["surface"])
    b.pill(right, "Résumé ↓", fill=t["surface"], color=t["ink"], family=A_FONT, size=16, pad=(10, 20),
           stroke=t["ink"], sw=2)
    b.rect(f, "nav rule", 0, 82, W, 2, fill=t["ink"])

    # hero
    tag = b.stack(f, "status", 64, 140)
    b.pill(tag, "●  Currently SDE at Fintract Global", fill=t["tint"], color=t["ink"], family=MONO, size=13,
           pad=(8, 14), stroke=t["ink"], sw=1.5)
    b.text(f, HEADLINE_A, 64, 196, size=92, family=A_FONT, color=t["ink"], line="100%", tracking=-3, w=800)
    b.text(f, SUB, 64, 500, size=21, family=A_FONT, color=t["muted"], line="145%", w=600)
    cta = b.stack(f, "hero ctas", 64, 620, gap=18, cross="center")
    a_button(b, cta, "Email me  →", t)
    a_button(b, cta, "Résumé  ↓", t, primary=False)
    b.text(cta, "GitHub ↗", 0, 0, size=15, family=MONO, color=t["ink"])
    b.text(cta, "LinkedIn ↗", 0, 0, size=15, family=MONO, color=t["ink"])
    b.image(f, PHOTO, 900, 136, 476, 560, radius=24, stroke=t["ink"], sw=2, name="portrait",
            effects=shadow(t["shadow"], 10, 10))
    st = b.frame(f, "sticker", 830, 640, 10, 10, layout="horizontal", padding=[10, 18, 10, 18],
                 sizingH="hug", sizingV="hug", fill=t["accent"], stroke=t["ink"], strokeWeight=2,
                 strokeAlign="inside", cornerRadius=999, rotation=-6)
    b.text(st, "Web  ✦  Mobile  ✦  Backend", 0, 0, size=16, family=A_FONT, color=t["ink"])

    # tech band
    b.rect(f, "band", 0, 780, W, 64, fill=t["band"])
    b.text(f, "NEXT.JS  ✦  DJANGO  ✦  NODE.JS  ✦  REACT  ✦  TYPESCRIPT  ✦  SVELTEKIT  ✦  KOTLIN  ✦  DOCKER  ✦  AWS  ✦  POSTGRES",
           0, 802, size=15, family=MONO, color=t["band_text"], w=W, align="center", tracking=2)

    # experience
    a_header(b, f, t, 64, 916, "01 / Experience", "Where I've worked")
    y = 1030
    for company, role, dates, stack_, logo in EXPERIENCE:
        c = a_card(b, f, f"exp {company}", 64, y, 1312, 104, t)
        b.image(c, logo, 24, 24, 56, 56, radius=12, stroke=t["ink"], sw=1.5, name="logo")
        b.text(c, company, 100, 22, size=24, family=A_FONT, color=t["ink"])
        b.text(c, role, 100, 56, size=16, family=A_FONT, color=t["muted"])
        chips = b.stack(c, "stack", 560, 37, gap=8)
        for s in stack_:
            a_chip(b, chips, s, t)
        b.text(c, dates, 1028, 42, size=14, family=MONO, color=t["ink"], w=260, align="right")
        y += 124
    school, deg, yrs, logo = EDUCATION
    c = b.frame(f, "education", 64, y, 1312, 88, fill="none", stroke=t["ink"], strokeWeight=2,
                strokeAlign="inside", cornerRadius=16, dashes=[8, 6])
    b.image(c, logo, 24, 20, 48, 48, radius=10, name="logo")
    b.text(c, f"{school}  ·  {deg}", 92, 32, size=18, family=A_FONT, color=t["ink"])
    b.text(c, yrs, 1028, 34, size=14, family=MONO, color=t["muted"], w=260, align="right")

    # selected work
    a_header(b, f, t, 64, 1690, "02 / Selected work", "Things I've shipped")
    for i, (name, kind, stack_, url, img) in enumerate(WORK):
        cx, cy = 64 + (i % 2) * 676, 1810 + (i // 2) * 510
        c = a_card(b, f, f"work {name}", cx, cy, 636, 470, t, off=8, radius=20)
        b.image(c, img, 16, 16, 604, 330, radius=12, stroke=t["ink"], sw=2, name="screenshot")
        b.text(c, name, 24, 366, size=28, family=A_FONT, color=t["ink"])
        b.text(c, f"{kind}  ·  {stack_}", 24, 408, size=13, family=MONO, color=t["muted"])
        arrow = b.frame(c, "open", 556, 376, 56, 56, fill=t["accent"], stroke=t["ink"], strokeWeight=2,
                        strokeAlign="inside", cornerRadius=28)
        b.text(arrow, "↗", 0, 14, size=22, family="Inter", color=t["ink"], w=56, align="center")

    # side projects
    a_header(b, f, t, 64, 2870, "03 / Side projects", "Weekend builds")
    for i, (kind, name, desc, links) in enumerate(SIDE):
        c = a_card(b, f, f"side {name}", 64 + i * 334, 2990, 310, 210, t, off=4)
        section_label(b, c, 22, 22, kind, t["accent"], size=12)
        b.text(c, name, 22, 50, size=23, family=A_FONT, color=t["ink"])
        b.text(c, desc, 22, 86, size=15, family=A_FONT, color=t["muted"], w=266, line="140%")
        b.text(c, links, 22, 170, size=13, family=MONO, color=t["ink"])

    # stack
    a_header(b, f, t, 64, 3290, "04 / Stack", "Tools I reach for")
    for i, (group, items) in enumerate(STACK):
        gx = 64 + i * 334
        b.text(f, group, gx, 3404, size=18, family=A_FONT, color=t["ink"])
        chips = b.stack(f, f"stack {group}", gx, 3440, w=300, wrap=True, gap=8)
        for s in items:
            a_chip(b, chips, s, t, size=13)

    # contact
    c = a_card(b, f, "contact", 64, 3620, 1312, 400, t, off=10, radius=28, fill=t["accent"])
    section_label(b, c, 56, 52, "05 / Contact", t["ink"])
    b.text(c, "Got an idea?\nLet's build it.", 56, 88, size=76, family=A_FONT, color=t["ink"], line="100%", tracking=-2.5)
    b.text(c, EMAIL, 56, 270, size=34, family=A_FONT, color=t["ink"], underline=True)
    btns = b.stack(c, "contact ctas", 820, 270, gap=14)
    b.pill(btns, "Email me  →", fill=t["ink"], color=t["bg"], family=A_FONT, size=18, pad=(14, 26),
           stroke=t["ink"], sw=2)
    b.pill(btns, "LinkedIn ↗", fill=t["surface"], color=t["ink"], family=A_FONT, size=18, pad=(14, 26),
           stroke=t["ink"], sw=2)
    # footer
    b.rect(f, "footer rule", 0, 4080, W, 2, fill=t["ink"])
    b.text(f, "© 2026 Akshay Kalathil", 64, 4112, size=14, family=MONO, color=t["muted"])
    b.text(f, "GitHub   LinkedIn   Instagram   Blog ↗", 976, 4112, size=14, family=MONO, color=t["ink"], w=400, align="right")
    return f


def option_a_mobile(b: B, x0: float):
    t = A_DARK
    W, H = 390, 1584
    f = b.frame(None, "A · Paper & Ink — Mobile (dark)", x0, 0, W, H, fill=t["bg"], clip=True)
    b.text(f, "Akshay Kalathil", 20, 22, size=19, family=A_FONT, color=t["ink"])
    menu_icon(b, f, 348, 24, t["ink"])
    b.rect(f, "rule", 0, 66, W, 2, fill=t["ink"])
    tag = b.stack(f, "status", 20, 92)
    b.pill(tag, "●  SDE at Fintract Global", fill=t["tint"], color=t["ink"], family=MONO, size=12,
           pad=(6, 12), stroke=t["ink"], sw=1.5)
    b.text(f, "I build web & mobile products that ship.", 20, 136, size=46, family=A_FONT, color=t["ink"],
           line="102%", tracking=-1.5, w=350)
    b.text(f, SUB, 20, 300, size=16, family=A_FONT, color=t["muted"], line="150%", w=350)
    col = b.stack(f, "ctas", 20, 424, vertical=True, gap=14)
    a_button(b, col, "Email me  →", t, w=350, h=56)
    a_button(b, col, "Résumé  ↓", t, primary=False, w=350, h=56)
    b.image(f, PHOTO, 20, 584, 350, 300, radius=20, stroke=t["ink"], sw=2, name="portrait",
            effects=shadow(t["shadow"], 8, 8))
    b.rect(f, "band", 0, 924, W, 48, fill=t["band"])
    b.text(f, "NEXT.JS ✦ DJANGO ✦ NODE.JS ✦ REACT", 0, 940, size=13, family=MONO, color=t["band_text"],
           w=W, align="center", tracking=1.5)
    section_label(b, f, 20, 1010, "01 / Experience", t["accent"], size=12)
    b.text(f, "Where I've worked", 20, 1032, size=34, family=A_FONT, color=t["ink"], tracking=-1)
    y = 1094
    for company, role, dates, stack_, logo in EXPERIENCE[:3]:
        c = a_card(b, f, f"exp {company}", 20, y, 350, 138, t, off=5)
        b.image(c, logo, 16, 16, 44, 44, radius=10, stroke=t["ink"], sw=1.5, name="logo")
        b.text(c, company, 72, 16, size=20, family=A_FONT, color=t["ink"])
        b.text(c, role, 72, 44, size=14, family=A_FONT, color=t["muted"])
        b.text(c, dates, 16, 74, size=12, family=MONO, color=t["ink"])
        chips = b.stack(c, "stack", 16, 98, gap=6)
        for s in stack_:
            a_chip(b, chips, s, t, size=11)
        y += 156
    return f


# ===========================================================================
# Option B · Editorial (quiet, typographic)
# ===========================================================================

B_LIGHT = dict(bg="#FAF9F6", ink="#1A1A19", body="#3D3C39", muted="#75726C", faint="#A6A29A",
               line="#E5E2DA", accent="#2B4ACB")
B_DARK = dict(bg="#111110", ink="#EDEBE6", body="#C9C6BE", muted="#8F8C85", faint="#5E5C57",
              line="#2A2927", accent="#8FA3FF")
SERIF = "Playfair Display"
SANS = "Inter"

B_STATEMENT = "I design and build fast, careful software for the web and mobile — currently in fintech at Fintract Global."


def b_section(b: B, f, t, y, label, *, x0=160, x1=1280):
    b.rect(f, "rule", x0, y, x1 - x0, 1, fill=t["line"])
    b.text(f, label, x0, y + 40, size=13, family=SANS, color=t["muted"], tracking=1.6, upper=True, weight=500)


def option_b_desktop(b: B, x0: float):
    t = B_LIGHT
    W, H = 1440, 3000
    f = b.frame(None, "B · Editorial — Desktop (light)", x0, 0, W, H, fill=t["bg"], clip=True)
    b.text(f, "Akshay Kalathil", 160, 30, size=16, family=SANS, weight=600, color=t["ink"])
    nav = b.stack(f, "nav", 880, 30, w=400, gap=32, align="max")
    for item in ["Work", "Projects", "Writing ↗", "Résumé"]:
        b.text(nav, item, 0, 0, size=16, family=SANS, color=t["body"])
    b.rect(f, "nav rule", 160, 80, 1120, 1, fill=t["line"])

    b.image(f, PHOTO, 160, 152, 64, 64, radius=32, name="avatar")
    b.text(f, "Akshay Kalathil", 244, 160, size=16, family=SANS, weight=600, color=t["ink"])
    b.text(f, "Full-stack developer", 244, 186, size=16, family=SANS, color=t["muted"])
    s = b.text(f, B_STATEMENT, 160, 262, size=66, family=SERIF, color=t["ink"], line="114%", tracking=-1.2, w=1060)
    b.emphasize(s, B_STATEMENT, "fast, careful", fontStyle="Italic", textFills=[t["accent"]])
    links = b.stack(f, "links", 160, 610, gap=32)
    for item in ["Email ↗", "GitHub ↗", "LinkedIn ↗", "Résumé ↗"]:
        b.text(links, item, 0, 0, size=17, family=SANS, color=t["ink"], underline=True)

    # experience
    b_section(b, f, t, 712, "Experience")
    y = 752
    for company, role, dates, stack_, _ in EXPERIENCE + [(EDUCATION[0], EDUCATION[1], EDUCATION[2], [], None)]:
        b.text(f, dates, 400, y, size=15, family=SANS, color=t["muted"], w=190)
        r = b.text(f, f"{role}, {company}", 600, y - 2, size=18, family=SANS, color=t["ink"])
        b.emphasize(r, f"{role}, {company}", company, fontWeight=600)
        b.text(f, " · ".join(stack_), 960, y, size=15, family=SANS, color=t["muted"], w=320, align="right")
        b.rect(f, "row rule", 400, y + 44, 880, 1, fill=t["line"])
        y += 66

    # selected work
    b_section(b, f, t, 1130, "Selected work")
    for i, (name, kind, stack_, url, img) in enumerate(WORK):
        cx, cy = 400 + (i % 2) * 460, 1170 + (i // 2) * 360
        b.image(f, img, cx, cy, 420, 218, radius=6, stroke=t["line"], name=f"work {name}")
        b.text(f, name, cx, cy + 238, size=28, family=SERIF, color=t["ink"])
        b.text(f, f"{kind} · {stack_}", cx, cy + 280, size=14, family=SANS, color=t["muted"], w=420)

    # side projects
    b_section(b, f, t, 1900, "Side projects")
    y = 1940
    for kind, name, desc, links_ in SIDE:
        b.text(f, name, 400, y, size=18, family=SANS, weight=600, color=t["ink"])
        b.text(f, desc, 640, y + 1, size=16, family=SANS, color=t["body"], w=460)
        b.text(f, links_.replace("   ", "  "), 1120, y + 1, size=15, family=SANS, color=t["accent"], w=160, align="right")
        b.rect(f, "row rule", 400, y + 44, 880, 1, fill=t["line"])
        y += 66

    # stack
    b_section(b, f, t, 2240, "Stack")
    y = 2280
    for group, items in STACK:
        b.text(f, group, 400, y, size=16, family=SANS, weight=600, color=t["ink"])
        b.text(f, ", ".join(items), 600, y, size=16, family=SANS, color=t["body"], w=680)
        y += 42

    # contact
    b.rect(f, "rule", 160, 2500, 1120, 1, fill=t["line"])
    h = b.text(f, "Let's talk.", 160, 2560, size=88, family=SERIF, color=t["ink"], tracking=-2)
    b.emphasize(h, "Let's talk.", "talk.", fontStyle="Italic")
    b.text(f, "The quickest way to reach me is email — I usually reply within a day or two.", 160, 2690,
           size=18, family=SANS, color=t["body"], w=760)
    b.text(f, EMAIL, 160, 2740, size=40, family=SERIF, style="Italic", color=t["accent"], underline=True)
    b.rect(f, "rule", 160, 2880, 1120, 1, fill=t["line"])
    b.text(f, "© 2026 Akshay Kalathil", 160, 2916, size=14, family=SANS, color=t["muted"])
    b.text(f, "GitHub · LinkedIn · Instagram · Writing ↗", 780, 2916, size=14, family=SANS, color=t["muted"], w=500, align="right")
    return f


def option_b_mobile(b: B, x0: float):
    t = B_DARK
    W, H = 390, 1380
    f = b.frame(None, "B · Editorial — Mobile (dark)", x0, 0, W, H, fill=t["bg"], clip=True)
    b.text(f, "Akshay Kalathil", 20, 24, size=15, family=SANS, weight=600, color=t["ink"])
    b.text(f, "Menu", 320, 24, size=15, family=SANS, color=t["body"], w=50, align="right")
    b.rect(f, "rule", 20, 64, 350, 1, fill=t["line"])
    b.image(f, PHOTO, 20, 96, 48, 48, radius=24, name="avatar")
    b.text(f, "Akshay Kalathil", 80, 100, size=15, family=SANS, weight=600, color=t["ink"])
    b.text(f, "Full-stack developer", 80, 122, size=15, family=SANS, color=t["muted"])
    s = b.text(f, B_STATEMENT, 20, 176, size=34, family=SERIF, color=t["ink"], line="118%", w=350)
    b.emphasize(s, B_STATEMENT, "fast, careful", fontStyle="Italic", textFills=[t["accent"]])
    links = b.stack(f, "links", 20, 400, w=350, gap=18, wrap=True)
    for item in ["Email ↗", "GitHub ↗", "LinkedIn ↗", "Résumé ↗"]:
        b.text(links, item, 0, 0, size=16, family=SANS, color=t["ink"], underline=True)
    b.rect(f, "rule", 20, 480, 350, 1, fill=t["line"])
    b.text(f, "Experience", 20, 508, size=12, family=SANS, color=t["muted"], tracking=1.6, upper=True, weight=500)
    y = 548
    for company, role, dates, stack_, _ in EXPERIENCE[:4]:
        b.text(f, dates, 20, y, size=13, family=SANS, color=t["muted"])
        r = b.text(f, f"{role}, {company}", 20, y + 22, size=17, family=SANS, color=t["ink"])
        b.emphasize(r, f"{role}, {company}", company, fontWeight=600)
        b.text(f, " · ".join(stack_), 20, y + 48, size=13, family=SANS, color=t["muted"])
        b.rect(f, "rule", 20, y + 80, 350, 1, fill=t["line"])
        y += 100
    b.text(f, "Selected work", 20, y + 28, size=12, family=SANS, color=t["muted"], tracking=1.6, upper=True, weight=500)
    name, kind, stack_, url, img = WORK[0]
    b.image(f, img, 20, y + 64, 350, 220, radius=6, stroke=t["line"], name="work")
    b.text(f, name, 20, y + 300, size=24, family=SERIF, color=t["ink"])
    b.text(f, f"{kind} · {stack_}", 20, y + 336, size=13, family=SANS, color=t["muted"])
    return f


# ===========================================================================
# Option C · Midnight bento (dark-first, product feel)
# ===========================================================================

C_DARK = dict(bg="#0A0B0F", s1="#111318", s2="#181B22", line="#232733", ink="#EDEFF4", body="#B4BAC6",
              muted="#7D8494", accent="#7C6CFF", on_accent="#FFFFFF", glow="#7C6CFF", ok="#34D399")
C_LIGHT = dict(bg="#F4F5F7", s1="#FFFFFF", s2="#F0F1F4", line="#E2E4E9", ink="#0E1116", body="#3A404C",
               muted="#646B78", accent="#5B4BEB", on_accent="#FFFFFF", glow="#5B4BEB", ok="#059669")


def c_tile(b: B, parent, name, x, y, w, h, t, radius=24, fill=None):
    return b.frame(parent, name, x, y, w, h, fill=fill or t["s1"], stroke=t["line"], strokeWeight=1,
                   strokeAlign="inside", cornerRadius=radius, clip=True)


def c_chip(b: B, parent, label, t, size=13):
    return b.pill(parent, label, fill=t["s2"], color=t["body"], family=MONO, size=size, pad=(6, 12),
                  stroke=t["line"], radius=8)


def c_button(b: B, parent, label, t, primary=True, w=None, h=None, size=16):
    if primary:
        return b.pill(parent, label, fill=t["accent"], color=t["on_accent"], family=SANS, size=size, weight=600,
                      pad=(13, 22), radius=12, effects=shadow(t["glow"] + "55", 0, 8, 24), w=w, h=h)
    return b.pill(parent, label, fill=t["s2"], color=t["ink"], family=SANS, size=size, weight=500,
                  pad=(13, 22), radius=12, stroke=t["line"], w=w, h=h)


def c_header(b: B, f, t, x, y, label, title, size=40):
    b.text(f, label, x, y, size=13, family=MONO, color=t["accent"], tracking=1.2, upper=True)
    b.text(f, title, x, y + 26, size=size, family=SANS, weight=600, color=t["ink"], tracking=-1.2)


def c_now(b: B, tile, t, small=False):
    b.ellipse(tile, "live", 22, 26, 8, 8, fill=t["ok"])
    b.text(tile, "NOW", 38, 21, size=12, family=MONO, color=t["muted"], tracking=1.2)
    b.text(tile, "SDE at\nFintract Global", 22, 50, size=16 if small else 18, family=SANS, weight=600,
           color=t["ink"], line="130%")
    b.text(tile, "since May 2023", 22, 102 if small else 104, size=13, family=MONO, color=t["muted"])


def option_c_desktop(b: B, x0: float):
    t = C_DARK
    W, H = 1440, 3300
    f = b.frame(None, "C · Midnight bento — Desktop (dark)", x0, 0, W, H, fill=t["bg"], clip=True)
    b.rect(f, "glow", 220, -260, 1000, 700, cornerRadius=500, opacity=0.5,
                  fills=[{"type": "radialGradient", "stops": [t["glow"] + "40", t["glow"] + "00"]}])
    nav = c_tile(b, f, "nav pill", 410, 24, 620, 56, t, radius=999)
    b.ellipse(nav, "monogram", 8, 8, 40, 40, fill=t["accent"])
    b.text(nav, "AK", 8, 18, size=14, family=SANS, weight=700, color=t["on_accent"], w=40, align="center")
    links = b.stack(nav, "links", 72, 18, gap=30)
    for item in ["Work", "Projects", "Stack", "Blog ↗"]:
        b.text(links, item, 0, 0, size=15, family=SANS, color=t["body"])
    rb = b.stack(nav, "resume", 500, 8)
    b.pill(rb, "Résumé", fill=t["s2"], color=t["ink"], family=SANS, size=14, weight=500, pad=(10, 18),
           stroke=t["line"], radius=999)

    # bento hero
    t1 = c_tile(b, f, "intro", 120, 120, 700, 440, t)
    b.text(t1, "Full-stack developer", 40, 40, size=13, family=MONO, color=t["muted"], tracking=1.2, upper=True)
    b.text(t1, "Building web & mobile products end to end.", 40, 76, size=58, family=SANS, weight=600,
           color=t["ink"], line="106%", tracking=-2.4, w=620)
    b.text(t1, "Next.js, Django and Node.js. Currently shipping fintech at Fintract Global.", 40, 232,
           size=18, family=SANS, color=t["body"], line="150%", w=560)
    cta = b.stack(t1, "ctas", 40, 334, gap=12)
    c_button(b, cta, "Email me  →", t)
    c_button(b, cta, "Résumé", t, primary=False)
    b.image(f, PHOTO, 840, 120, 480, 280, radius=24, stroke=t["line"], name="portrait")
    now = c_tile(b, f, "now", 840, 420, 230, 140, t)
    c_now(b, now, t)
    el = c_tile(b, f, "elsewhere", 1090, 420, 230, 140, t)
    b.text(el, "ELSEWHERE", 22, 21, size=12, family=MONO, color=t["muted"], tracking=1.2)
    b.text(el, "GitHub ↗\nLinkedIn ↗\nBlog ↗", 22, 46, size=16, family=SANS, color=t["ink"], line="150%")
    st = c_tile(b, f, "stack", 120, 580, 1200, 112, t)
    b.text(st, "STACK", 32, 46, size=12, family=MONO, color=t["muted"], tracking=1.2)
    chips = b.stack(st, "chips", 120, 38, gap=8)
    for s in ["Next.js", "React", "TypeScript", "SvelteKit", "Node.js", "Django", "Postgres", "MongoDB", "Kotlin", "Docker", "AWS"]:
        c_chip(b, chips, s, t)

    # experience
    c_header(b, f, t, 120, 780, "Experience", "Where I've worked")
    card = c_tile(b, f, "experience", 120, 870, 1200, 456, t)
    y = 8
    rows = EXPERIENCE + [(EDUCATION[0], EDUCATION[1], EDUCATION[2], [], EDUCATION[3])]
    for i, (company, role, dates, stack_, logo) in enumerate(rows):
        b.image(card, logo, 32, y + 22, 44, 44, radius=10, stroke=t["line"], name="logo")
        b.text(card, role, 96, y + 20, size=17, family=SANS, weight=600, color=t["ink"])
        b.text(card, company, 96, y + 46, size=15, family=SANS, color=t["muted"])
        chips = b.stack(card, "stack", 540, y + 30, gap=8)
        for s in stack_:
            c_chip(b, chips, s, t, size=12)
        b.text(card, dates, 940, y + 34, size=13, family=MONO, color=t["muted"], w=228, align="right")
        if i < len(rows) - 1:
            b.rect(card, "divider", 32, y + 88, 1136, 1, fill=t["line"])
        y += 88

    # selected work
    c_header(b, f, t, 120, 1410, "Selected work", "Things I've shipped")
    for i, (name, kind, stack_, url, img) in enumerate(WORK):
        cx, cy = 120 + (i % 2) * 610, 1500 + (i // 2) * 450
        c = c_tile(b, f, f"work {name}", cx, cy, 590, 430, t)
        win = b.frame(c, "browser", 20, 20, 550, 300, fill=t["s2"], cornerRadius=14, clip=True,
                      stroke=t["line"], strokeWeight=1, strokeAlign="inside")
        for d in range(3):
            b.ellipse(win, "dot", 14 + d * 14, 10, 8, 8, fill=t["line"])
        b.text(win, url, 0, 7, size=11, family=MONO, color=t["muted"], w=550, align="center")
        b.image(win, img, 0, 28, 550, 272, name="screenshot")
        b.text(c, name, 24, 344, size=21, family=SANS, weight=600, color=t["ink"])
        b.text(c, f"{kind} · {stack_}", 24, 376, size=13, family=MONO, color=t["muted"])
        arr = b.frame(c, "open", 522, 348, 44, 44, fill=t["s2"], stroke=t["line"], strokeWeight=1,
                      strokeAlign="inside", cornerRadius=22)
        b.text(arr, "↗", 0, 11, size=18, family=SANS, color=t["ink"], w=44, align="center")

    # side projects
    c_header(b, f, t, 120, 2440, "Side projects", "Weekend builds")
    for i, (kind, name, desc, links_) in enumerate(SIDE):
        c = c_tile(b, f, f"side {name}", 120 + i * 305, 2530, 285, 196, t, radius=20)
        tagb = b.stack(c, "tag", 20, 20)
        b.pill(tagb, kind, fill=t["accent"] + "22", color=t["accent"], family=MONO, size=11, pad=(4, 9), radius=6)
        b.text(c, name, 20, 60, size=18, family=SANS, weight=600, color=t["ink"])
        b.text(c, desc, 20, 90, size=14, family=SANS, color=t["muted"], w=245, line="145%")
        b.text(c, links_, 20, 158, size=13, family=MONO, color=t["body"])

    # contact
    c = c_tile(b, f, "contact", 120, 2810, 1200, 330, t, radius=28)
    b.rect(c, "glow", 200, -120, 800, 520, cornerRadius=400,
           fills=[{"type": "radialGradient", "stops": [t["glow"] + "55", t["glow"] + "00"]}])
    b.text(c, "Let's build something.", 0, 64, size=52, family=SANS, weight=600, color=t["ink"],
           tracking=-2, w=1200, align="center")
    b.text(c, "The best way to reach me is email.", 0, 138, size=18, family=SANS, color=t["body"], w=1200, align="center")
    b.text(c, EMAIL, 0, 176, size=26, family=MONO, color=t["ink"], w=1200, align="center")
    row = b.stack(c, "ctas", 0, 236, w=1200, gap=12, align="center")
    c_button(b, row, "Email me  →", t)
    c_button(b, row, "LinkedIn ↗", t, primary=False)
    b.text(f, "© 2026 Akshay Kalathil", 120, 3210, size=13, family=MONO, color=t["muted"])
    b.text(f, "Built with SvelteKit · Cloudflare Pages", 820, 3210, size=13, family=MONO, color=t["muted"], w=500, align="right")
    return f


def option_c_mobile(b: B, x0: float):
    t = C_LIGHT
    W, H = 390, 1490
    f = b.frame(None, "C · Midnight bento — Mobile (light)", x0, 0, W, H, fill=t["bg"], clip=True)
    nav = c_tile(b, f, "nav", 16, 16, 358, 56, t, radius=999)
    b.ellipse(nav, "monogram", 8, 8, 40, 40, fill=t["accent"])
    b.text(nav, "AK", 8, 18, size=14, family=SANS, weight=700, color=t["on_accent"], w=40, align="center")
    b.text(nav, "Akshay Kalathil", 60, 17, size=16, family=SANS, weight=600, color=t["ink"])
    menu_icon(b, nav, 314, 20, t["ink"], w=20)
    t1 = c_tile(b, f, "intro", 16, 88, 358, 350, t)
    b.text(t1, "Full-stack developer", 24, 26, size=12, family=MONO, color=t["muted"], tracking=1.2, upper=True)
    b.text(t1, "Building web & mobile products end to end.", 24, 56, size=36, family=SANS, weight=600,
           color=t["ink"], line="108%", tracking=-1.4, w=310)
    b.text(t1, "Next.js, Django and Node.js. Currently shipping fintech at Fintract Global.", 24, 196,
           size=15, family=SANS, color=t["body"], line="150%", w=310)
    col = b.stack(t1, "ctas", 24, 270, gap=10)
    c_button(b, col, "Email me  →", t, w=150, h=48, size=15)
    c_button(b, col, "Résumé", t, primary=False, w=150, h=48, size=15)
    b.image(f, PHOTO, 16, 454, 358, 220, radius=24, stroke=t["line"], name="portrait")
    now = c_tile(b, f, "now", 16, 690, 171, 134, t)
    c_now(b, now, t, small=True)
    el = c_tile(b, f, "elsewhere", 203, 690, 171, 134, t)
    b.text(el, "ELSEWHERE", 20, 21, size=12, family=MONO, color=t["muted"], tracking=1.2)
    b.text(el, "GitHub ↗\nLinkedIn ↗\nBlog ↗", 20, 46, size=15, family=SANS, color=t["ink"], line="150%")
    st = c_tile(b, f, "stack", 16, 840, 358, 172, t)
    b.text(st, "STACK", 20, 20, size=12, family=MONO, color=t["muted"], tracking=1.2)
    chips = b.stack(st, "chips", 20, 48, w=318, wrap=True, gap=6)
    for s in ["Next.js", "React", "TypeScript", "Node.js", "Django", "Postgres", "Kotlin", "Docker"]:
        c_chip(b, chips, s, t, size=12)
    b.text(f, "EXPERIENCE", 16, 1048, size=12, family=MONO, color=t["accent"], tracking=1.2)
    b.text(f, "Where I've worked", 16, 1070, size=28, family=SANS, weight=600, color=t["ink"], tracking=-0.8)
    card = c_tile(b, f, "experience", 16, 1122, 358, 3 * 84 + 8, t)
    y = 4
    for i, (company, role, dates, stack_, logo) in enumerate(EXPERIENCE[:3]):
        b.image(card, logo, 18, y + 20, 40, 40, radius=10, stroke=t["line"], name="logo")
        b.text(card, role, 72, y + 18, size=15, family=SANS, weight=600, color=t["ink"])
        b.text(card, f"{company} · {dates}", 72, y + 42, size=13, family=SANS, color=t["muted"])
        if i < 2:
            b.rect(card, "divider", 18, y + 82, 322, 1, fill=t["line"])
        y += 84
    return f


# ===========================================================================
# Overview board (palettes + type) — the quick comparison
# ===========================================================================

def swatch_row(b: B, parent, x, y, colors, label, ink, edge="#00000022"):
    b.text(parent, label, x, y, size=12, family=MONO, color=ink, tracking=1, upper=True)
    for i, (name, hexv) in enumerate(colors):
        cx = x + i * 92
        b.rect(parent, f"swatch {name}", cx, y + 24, 80, 56, fill=hexv, cornerRadius=10,
               stroke=edge, strokeWeight=1, strokeAlign="inside")
        b.text(parent, name, cx, y + 88, size=11, family=MONO, color=ink)
        b.text(parent, hexv.upper(), cx, y + 104, size=11, family=MONO, color=ink, opacity=0.6)


def overview(b: B):
    b.page("01 · Options at a glance", "#E9E7E1")
    f = b.frame(None, "OVERVIEW · Three directions", 0, 0, 1800, 1000, fill="#F6F5F1", cornerRadius=24)
    b.text(f, "Three directions", 64, 56, size=40, family=SANS, weight=600, color="#161616", tracking=-1)
    b.text(f, "Same content and the same UX fixes; they differ in personality, colour and type.", 64, 110,
           size=17, color="#6B6964")
    cols = [
        ("A", "Paper & Ink", "Refined neo-brutalism — keeps today's personality (thick borders, hard shadows) "
         "but with one warm accent and calm paper background.",
         A_FONT, "Mabry Pro + JetBrains Mono",
         [("bg", A_LIGHT["bg"]), ("surface", A_LIGHT["surface"]), ("ink", A_LIGHT["ink"]), ("accent", A_LIGHT["accent"]), ("tint", A_LIGHT["tint"])],
         [("bg", A_DARK["bg"]), ("surface", A_DARK["surface"]), ("ink", A_DARK["ink"]), ("accent", A_DARK["accent"]), ("tint", A_DARK["tint"])],
         "Closest to the current site · playful · most memorable"),
        ("B", "Editorial", "Quiet and typographic — serif statement, hairline lists, lots of white space. "
         "Reads like a well-set magazine page.",
         SERIF, "Playfair Display + Inter",
         [("bg", B_LIGHT["bg"]), ("ink", B_LIGHT["ink"]), ("body", B_LIGHT["body"]), ("line", B_LIGHT["line"]), ("accent", B_LIGHT["accent"])],
         [("bg", B_DARK["bg"]), ("ink", B_DARK["ink"]), ("body", B_DARK["body"]), ("line", B_DARK["line"]), ("accent", B_DARK["accent"])],
         "Most elegant · content-first · easiest to maintain"),
        ("C", "Midnight bento", "Dark-first product look — bento grid hero, browser-framed screenshots, "
         "one violet accent with a soft glow.",
         SANS, "Inter + JetBrains Mono",
         [("bg", C_LIGHT["bg"]), ("surface", C_LIGHT["s1"]), ("line", C_LIGHT["line"]), ("ink", C_LIGHT["ink"]), ("accent", C_LIGHT["accent"])],
         [("bg", C_DARK["bg"]), ("surface", C_DARK["s1"]), ("line", C_DARK["line"]), ("ink", C_DARK["ink"]), ("accent", C_DARK["accent"])],
         "Most “tech product” · modern · great on dark mode"),
    ]
    for i, (code, name, desc, fam, fam_label, light, dark, verdict) in enumerate(cols):
        x = 64 + i * 568
        card = b.frame(f, f"option {code}", x, 170, 536, 780, fill="#FFFFFF", cornerRadius=20,
                       stroke="#E2DFD7", strokeWeight=1, strokeAlign="inside")
        b.text(card, f"OPTION {code}", 32, 32, size=12, family=MONO, color="#8A877F", tracking=1.4)
        b.text(card, name, 32, 54, size=34, family=fam, weight=600 if fam == SANS else None, color="#161616",
               tracking=-0.8)
        b.text(card, desc, 32, 108, size=15, color="#55534E", w=472, line="150%")
        swatch_row(b, card, 32, 210, light, "Light", "#161616")
        dk = b.frame(card, "dark swatches", 16, 350, 504, 150, fill=dark[0][1], cornerRadius=14)
        swatch_row(b, dk, 16, 14, dark, "Dark", dict(dark)["ink"], edge="#FFFFFF30")
        b.text(card, "TYPE", 32, 526, size=12, family=MONO, color="#8A877F", tracking=1.4)
        b.text(card, "Aa", 32, 548, size=72, family=fam, weight=600 if fam == SANS else None, color="#161616")
        b.text(card, fam_label, 150, 576, size=15, color="#55534E")
        b.rect(card, "rule", 32, 666, 472, 1, fill="#ECE9E2")
        b.text(card, verdict, 32, 690, size=15, weight=600, color="#161616", w=472)
    return f


# ===========================================================================


def build(shots: Path, png_dir: Path) -> B:
    b = B()
    b.load_font(STATIC / "MabryPro-Regular.ttf")
    frames = [("00-audit", audit(b, shots)), ("01-overview", overview(b))]
    b.page("02 · Option A — Paper & Ink", "#D8D4CB")
    frames += [("A-desktop", option_a_desktop(b, 0)), ("A-mobile", option_a_mobile(b, 1520))]
    b.page("03 · Option B — Editorial", "#DCDAD5")
    frames += [("B-desktop", option_b_desktop(b, 0)), ("B-mobile", option_b_mobile(b, 1520))]
    b.page("04 · Option C — Midnight bento", "#1B1D22")
    frames += [("C-desktop", option_c_desktop(b, 0)), ("C-mobile", option_c_mobile(b, 1520))]
    # Export inside the session so the loaded Mabry Pro font is used.
    png_dir.mkdir(parents=True, exist_ok=True)
    for name, ref in frames:
        b.add("file.export", ids=[{"$ref": ref, "field": "id"}], format="png", scale=1,
              path=str(png_dir / f"{name}.png"))
    return b


if __name__ == "__main__":
    import sys

    shots = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "assets" / "current"
    OUT.mkdir(exist_ok=True)
    build(shots, HERE / "exports").dump(OUT / "options.json")
    print(OUT / "options.json")
