"""Editorial-style SVG assets for Hugo510's GitHub profile README.

Run:  python generate.py            (writes the SVGs next to this file)
Edit the data blocks below to change texts; everything is flat colour, no gradients.
"""
import os
from xml.sax.saxutils import escape as e

OUT = os.environ.get("OUT", os.path.dirname(os.path.abspath(__file__)))
os.makedirs(OUT, exist_ok=True)

PAPER = "#F3EFE6"
INK = "#141414"
GREY = "#5C5850"
RULE = "#141414"
RED = "#E0024D"
SERIF = "Georgia, 'Times New Roman', 'Liberation Serif', serif"
SANS = "'Helvetica Neue', Helvetica, Arial, 'Liberation Sans', sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
W = 880


def svg(w, h, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{e(label)}">\n{body}\n</svg>\n')


def write(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)


def wrap(text, n):
    out, cur = [], ""
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > n:
            out.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        out.append(cur)
    return out


# ------------------------------------------------------------------ masthead
def masthead():
    h = 420
    b = f'''<rect width="{W}" height="{h}" fill="{PAPER}"/>
<rect x="24" y="24" width="{W-48}" height="{h-48}" fill="none" stroke="{RULE}" stroke-width="1.5"/>
<line x1="24" y1="70" x2="{W-24}" y2="70" stroke="{RULE}" stroke-width="1.5"/>
<line x1="24" y1="74" x2="{W-24}" y2="74" stroke="{RULE}" stroke-width="0.6"/>
<text x="44" y="54" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{INK}">VOL. 2026 · Nº 510</text>
<text x="{W/2}" y="54" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{INK}">MEXICO</text>
<text x="{W-44}" y="54" text-anchor="end" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{INK}">GITHUB EDITION</text>
<text x="{W/2}" y="196" text-anchor="middle" font-family="{SERIF}" font-size="92" font-style="italic" letter-spacing="-2" fill="{INK}">Hugo Trujillo</text>
<line x1="{W/2-110}" y1="224" x2="{W/2+110}" y2="224" stroke="{RED}" stroke-width="3"/>
<text x="{W/2}" y="264" text-anchor="middle" font-family="{SANS}" font-size="16" letter-spacing="4" fill="{INK}">CO-FOUNDER &amp; COO AT CONCORA</text>
<text x="{W/2}" y="296" text-anchor="middle" font-family="{SERIF}" font-size="19" font-style="italic" fill="{GREY}">Backend, cloud and the systems that hold up in production.</text>
<line x1="24" y1="{h-74}" x2="{W-24}" y2="{h-74}" stroke="{RULE}" stroke-width="0.6"/>
<text x="44" y="{h-44}" font-family="{MONO}" font-size="11.5" letter-spacing="1.6" fill="{INK}">TYPESCRIPT · NODE.JS · GO · AWS</text>
<text x="{W/2}" y="{h-44}" text-anchor="middle" font-family="{MONO}" font-size="11.5" letter-spacing="1.6" fill="{RED}">●</text>
<text x="{W-44}" y="{h-44}" text-anchor="end" font-family="{MONO}" font-size="11.5" letter-spacing="1.6" fill="{INK}">10+ HACKATHONS · MX · US · FI</text>'''
    return svg(W, h, "Hugo Trujillo — Co-founder & COO at CONCORA. Backend, cloud and the systems that hold up in production.", b)


# ------------------------------------------------------------------ link buttons
def button(label, w=200):
    h = 44
    b = f'''<rect x="0.75" y="0.75" width="{w-1.5}" height="{h-1.5}" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>
<text x="18" y="27.5" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{INK}">{e(label)}</text>
<text x="{w-18}" y="28" text-anchor="end" font-family="{SERIF}" font-size="18" fill="{RED}">→</text>'''
    return svg(w, h, label, b)


# ------------------------------------------------------------------ section heads
def section(num, title, kicker):
    h = 96
    b = f'''<rect width="{W}" height="{h}" fill="{PAPER}"/>
<line x1="24" y1="24" x2="{W-24}" y2="24" stroke="{RULE}" stroke-width="1.5"/>
<line x1="24" y1="28" x2="{W-24}" y2="28" stroke="{RULE}" stroke-width="0.6"/>
<text x="24" y="68" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{RED}">§ {num:02d}</text>
<text x="80" y="72" font-family="{SERIF}" font-size="34" font-style="italic" fill="{INK}">{e(title)}</text>
<text x="{W-24}" y="68" text-anchor="end" font-family="{MONO}" font-size="11.5" letter-spacing="2" fill="{GREY}">{e(kicker.upper())}</text>'''
    return svg(W, h, f"Section {num}: {title}", b)


# ------------------------------------------------------------------ editor's letter (about)
ABOUT = ("I co-founded CONCORA, a platform where companies hire junior talent by watching how they "
         "solve real challenges instead of reading CVs. I built the platform from scratch and now run "
         "operations, while staying close to architecture, cloud and scalability. I enjoy backend systems "
         "and making things hold up in production. Lately: Go, event-driven systems and AWS CDK. "
         "Off-hours: hackathons, more than ten so far.")


def about():
    first, rest = ABOUT[0], ABOUT[1:]
    # first 3 lines are indented to make room for the drop cap
    words = rest.split()
    lines, cur, limit = [], "", 76
    for w in words:
        lim = limit if len(lines) < 3 else 86
        if cur and len(cur) + 1 + len(w) > lim:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    lines.append(cur)
    y0, lh = 64, 27
    t = []
    for i, l in enumerate(lines):
        x = 104 if i < 3 else 40
        t.append(f'<text x="{x}" y="{y0 + i*lh}" font-family="{SERIF}" font-size="18.5" fill="{INK}">{e(l)}</text>')
    h = y0 + len(lines) * lh + 34
    b = f'''<rect width="{W}" height="{h}" fill="{PAPER}"/>
<text x="38" y="{y0 + 2*lh + 4}" font-family="{SERIF}" font-size="96" fill="{RED}">{first}</text>
{''.join(t)}
<text x="{W-40}" y="{h-18}" text-anchor="end" font-family="{SERIF}" font-size="16" font-style="italic" fill="{GREY}">— H.T.</text>'''
    return svg(W, h, ABOUT, b)


# ------------------------------------------------------------------ project cards
PROJECTS = [
    ("fiado", "Hackatón México 2026", "Fiado",
     "The corner store's IOU notebook, collected with CoDi on top of the pey API. Built solo in four weeks.",
     "Python · AWS CDK · PWA"),
    ("hookforge", "Backend · Open source", "hookforge",
     "A modular, multi-tenant Go backend that ingests events and delivers them through webhooks.",
     "Go · PostgreSQL · Webhooks"),
    ("hiillos", "Junction 2026 · Espoo, Finland", "Hiillos",
     "Helping patients stay well at home after TMS treatment for depression.",
     "TypeScript · HealthTech"),
    ("spherex", "NASA Space Apps 2026", "SPHEREx Comparator",
     "Research and a proof of concept for reaching NASA SPHEREx data through IRSA. Built solo.",
     "Python · NASA data · CI"),
    ("tbfl", "Google Cloud x MLB", "TBFL",
     "Event-driven backend on Google Cloud for personalised MLB highlights. I led backend and cloud.",
     "Node.js · GCP · Pub/Sub"),
    ("concora", "Startup · In production", "CONCORA",
     "Companies post real challenges; junior candidates solve them; the best get hired.",
     "Next.js · Supabase · TypeScript"),
]


def card(num, kicker, title, desc, tags):
    w, h = 436, 250
    lines = wrap(desc, 44)[:3]
    d = "".join(f'<text x="28" y="{142 + i*24}" font-family="{SERIF}" font-size="17" fill="{INK}">{e(l)}</text>' for i, l in enumerate(lines))
    b = f'''<rect width="{w}" height="{h}" fill="{PAPER}"/>
<rect x="0.75" y="0.75" width="{w-1.5}" height="{h-1.5}" fill="none" stroke="{INK}" stroke-width="1.5"/>
<text x="28" y="44" font-family="{MONO}" font-size="11.5" letter-spacing="1.8" fill="{GREY}">{e(kicker.upper())}</text>
<text x="{w-28}" y="62" text-anchor="end" font-family="{SERIF}" font-size="46" font-style="italic" fill="{RED}">{num:02d}</text>
<text x="28" y="98" font-family="{SERIF}" font-size="34" font-style="italic" fill="{INK}">{e(title)}</text>
<line x1="28" y1="114" x2="92" y2="114" stroke="{INK}" stroke-width="1.5"/>
{d}
<line x1="28" y1="{h-46}" x2="{w-28}" y2="{h-46}" stroke="{INK}" stroke-width="0.6"/>
<text x="28" y="{h-22}" font-family="{MONO}" font-size="12" letter-spacing="1.2" fill="{INK}">{e(tags.upper())}</text>
<text x="{w-28}" y="{h-21}" text-anchor="end" font-family="{SERIF}" font-size="18" fill="{RED}">→</text>'''
    return svg(w, h, f"{title}: {desc}", b)


# ------------------------------------------------------------------ open source terminal (style C)
PRS = [
    ("#1424", "etcd-io/bbolt", "db: skip prefetch for Linux memory-backed filesystems", "OPEN"),
    ("#1324", "go-resty/resty", "feat(debug): expose request context in debug log callbacks", "OPEN"),
]


def terminal():
    h = 250
    rows = []
    y = 136
    for num, repo, title, st in PRS:
        t = title if len(title) <= 60 else title[:59] + "…"
        rows.append(
            f'<text x="44" y="{y}" font-family="{MONO}" font-size="14.5" fill="#D4D4D4" xml:space="preserve">'
            f'<tspan fill="#8A8A8A">{e(num)}</tspan>  <tspan fill="#F2F2F2">{e(repo.ljust(15))}</tspan>  {e(t)}</text>'
            f'<text x="{W-44}" y="{y}" text-anchor="end" font-family="{MONO}" font-size="14.5" fill="#7FB069">{st}</text>'
        )
        y += 30
    b = f'''<rect width="{W}" height="{h}" fill="#0C0C0C"/>
<text x="44" y="56" font-family="{MONO}" font-size="15" fill="#D4D4D4"><tspan fill="#7FB069">hugo@concora</tspan>:<tspan fill="#6CA0DC">~</tspan>$ gh search prs --author Hugo510</text>
<rect x="28" y="80" width="{W-56}" height="{h-120}" fill="none" stroke="#3A3A3A" stroke-width="1.2"/>
<rect x="48" y="72" width="168" height="16" fill="#0C0C0C"/>
<text x="56" y="85" font-family="{MONO}" font-size="12.5" fill="#8A8A8A">[ open source ]</text>
<text x="44" y="110" font-family="{MONO}" font-size="12" letter-spacing="1" fill="#5A5A5A" xml:space="preserve">PR     REPOSITORY       TITLE</text>
{''.join(rows)}
<rect x="44" y="{h-28}" width="9" height="17" fill="#D4D4D4"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1.1s" repeatCount="indefinite"/></rect>'''
    return svg(W, h, "Open source pull requests: " + "; ".join(f"{r} {n} {t} ({s})" for n, r, t, s in PRS), b)


# ------------------------------------------------------------------ hackathon dispatches
HACKS = [
    ("2026", [("Hackatón México", "CDMX", "Fiado"), ("Junction", "Espoo, FI", "Hiillos"), ("NASA Space Apps", "Remote", "SPHEREx")]),
    ("2025", [("HackHarvard", "Cambridge, US", "AyuSetuXR"), ("HackMIT", "Cambridge, US", "Space Mission"), ("HackMTY", "Monterrey", "Capital One")]),
    ("2024", [("HackMTY", "Monterrey", "WAM"), ("HackDGO", "Durango", ""), ("Talent Land", "Guadalajara", "")]),
]


def hackathons():
    row_h = 34
    y = 56
    parts = []
    for yr, evs in HACKS:
        parts.append(f'<text x="24" y="{y + 30}" font-family="{SERIF}" font-size="44" font-style="italic" fill="{INK}">{yr}</text>')
        for i, (name, place, proj) in enumerate(evs):
            yy = y + 14 + i * row_h
            parts.append(f'<text x="170" y="{yy}" font-family="{SERIF}" font-size="20" fill="{INK}">{e(name)}</text>')
            parts.append(f'<text x="470" y="{yy}" font-family="{MONO}" font-size="12.5" letter-spacing="1.4" fill="{GREY}">{e(place.upper())}</text>')
            if proj:
                parts.append(f'<text x="{W-24}" y="{yy}" text-anchor="end" font-family="{SERIF}" font-size="18" font-style="italic" fill="{RED}">{e(proj)}</text>')
        y += 14 + len(evs) * row_h + 10
        parts.append(f'<line x1="24" y1="{y - 18}" x2="{W-24}" y2="{y - 18}" stroke="{INK}" stroke-width="0.6"/>')
        y += 14
    h = y + 6
    head = f'''<rect width="{W}" height="{h}" fill="{PAPER}"/>
<text x="170" y="34" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{GREY}">EVENT</text>
<text x="470" y="34" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{GREY}">WHERE</text>
<text x="{W-24}" y="34" text-anchor="end" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{GREY}">PROJECT</text>'''
    label = "Hackathons. " + " ".join(f"{yr}: " + ", ".join(n for n, _, _ in evs) + "." for yr, evs in HACKS)
    return svg(W, h, label, head + "".join(parts))


# ------------------------------------------------------------------ colophon (toolbox)
COLOPHON = [
    ("Languages", "TypeScript, Go, Python, JavaScript"),
    ("Back end", "Node.js, Express, PostgreSQL, Supabase, Prisma"),
    ("Front end", "Next.js, React, Tailwind CSS"),
    ("Cloud & ops", "AWS (CDK), Docker, GitHub Actions, Vercel"),
]


def colophon():
    y = 46
    parts = []
    for k, v in COLOPHON:
        parts.append(f'<text x="24" y="{y}" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{GREY}">{e(k.upper())}</text>')
        parts.append(f'<text x="200" y="{y}" font-family="{SERIF}" font-size="19" fill="{INK}">{e(v)}</text>')
        parts.append(f'<line x1="24" y1="{y + 16}" x2="{W-24}" y2="{y + 16}" stroke="{INK}" stroke-width="0.4" stroke-dasharray="2 4"/>')
        y += 46
    h = y - 6
    label = "Colophon. " + " ".join(f"{k}: {v}." for k, v in COLOPHON)
    return svg(W, h, label, f'<rect width="{W}" height="{h}" fill="{PAPER}"/>' + "".join(parts))


def footer():
    h = 110
    b = f'''<rect width="{W}" height="{h}" fill="{PAPER}"/>
<line x1="24" y1="20" x2="{W-24}" y2="20" stroke="{RULE}" stroke-width="0.6"/>
<line x1="24" y1="24" x2="{W-24}" y2="24" stroke="{RULE}" stroke-width="1.5"/>
<text x="{W/2}" y="66" text-anchor="middle" font-family="{SERIF}" font-size="22" font-style="italic" fill="{INK}">— 30 —</text>
<text x="{W/2}" y="92" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{GREY}">PRINTED IN MEXICO · HUGO510</text>'''
    return svg(W, h, "End of page", b)


write("masthead.svg", masthead())
write("btn-linkedin.svg", button("LINKEDIN"))
write("btn-email.svg", button("EMAIL"))
write("btn-concora.svg", button("CONCORA.MX"))
for i, (t, k) in enumerate([("Editor's letter", "About"), ("Selected work", "Projects"),
                            ("Open source", "Pull requests"), ("Dispatches", "Hackathons"),
                            ("Colophon", "Toolbox")], 1):
    write(f"section-{i}.svg", section(i, t, k))
write("about.svg", about())
for i, p in enumerate(PROJECTS, 1):
    write(f"card-{p[0]}.svg", card(i, *p[1:]))
write("opensource.svg", terminal())
write("hackathons.svg", hackathons())
write("colophon.svg", colophon())
write("footer.svg", footer())
print("ok", len(os.listdir(OUT)))
