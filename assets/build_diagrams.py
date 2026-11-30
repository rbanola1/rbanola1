"""Builds the two profile diagrams as SVG: experience-map.svg and background-timeline.svg.
Run: python build_diagrams.py  (writes next to this file)."""
import html
import os

OUT = os.path.dirname(os.path.abspath(__file__))
FONT = "'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
BG, CARD, EDGE, TXT, MUT = "#0B1220", "#121C30", "#26344F", "#EEF3FA", "#AEBBD0"
BRAND = "#4ADE9B"


def esc(s):
    return html.escape(s)


def text_w(s, size, bold=False):
    return len(s) * size * (0.55 if bold else 0.47)


def wrap(s, size, maxw, bold=False):
    lines, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if not cur or text_w(t, size, bold) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def svg_open(w, h):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'font-family="{FONT}">',
        "<defs>"
        '<radialGradient id="core" cx="50%" cy="40%" r="65%">'
        '<stop offset="0%" stop-color="#1F4B5E"/><stop offset="100%" stop-color="#0E2233"/></radialGradient>'
        '<linearGradient id="axis" x1="0" x2="1"><stop offset="0%" stop-color="#26344F"/>'
        f'<stop offset="100%" stop-color="{BRAND}"/></linearGradient>'
        "</defs>",
        f'<rect width="{w}" height="{h}" rx="18" fill="{BG}"/>',
    ]


# ---------------------------------------------------------------- experience map
LEFT = [
    ("Revenue Operations", BRAND, ["CRM Architecture", "Lifecycle & Lead Scoring",
                                   "Forecasting & Sales Velocity", "KPI & BI Dashboards",
                                   "Data Quality & Hygiene"]),
    ("GTM Strategy", "#7CB8FF", ["ICP & Segmentation", "Outbound Plays & Sequences",
                                 "Signals & Intent", "Pricing & Positioning", "Product Launches"]),
    ("Channel Sales", "#B9A2FF", ["Distributors", "B2B Marketplaces", "Partner Programs"]),
]
RIGHT = [
    ("Systems Integration", "#5EE0D0", ["HubSpot Sales & Service Hub", "ERP & Accounting Sync",
                                        "Ecommerce to Fulfilment", "Support Ticket Automation"]),
    ("Finance & P&L", "#E9C46A", ["Cash Flow Projections", "Demand Planning", "Business Cases & ROI"]),
    ("Industries", "#F4A88A", ["Biotech & Life Sciences", "SaaS & EdTech", "Healthcare & MedTech",
                               "Manufacturing", "Infrastructure"]),
]


def build_map():
    W, PAD, CW, GAP, HEAD, ROW = 1000, 26, 318, 20, 56, 31
    card_h = lambda n: HEAD + n * ROW + 14

    def col_h(groups):
        return sum(card_h(len(g[2])) for g in groups) + GAP * (len(groups) - 1)

    H = max(col_h(LEFT), col_h(RIGHT)) + 2 * PAD
    cx, cy, r = W / 2, H / 2, 82
    out = svg_open(W, H)
    links, cards = [], []

    for groups, side in ((LEFT, -1), (RIGHT, 1)):
        x = PAD if side < 0 else W - PAD - CW
        y = PAD + (H - 2 * PAD - col_h(groups)) / 2
        for title, col, items in groups:
            h = card_h(len(items))
            ex = x + CW if side < 0 else x
            ey = y + h / 2
            sx = cx + side * r
            links.append(
                f'<path d="M{sx},{cy} C{sx + side * 70},{cy} {ex - side * 70},{ey} {ex},{ey}" '
                f'fill="none" stroke="{col}" stroke-width="2.2" stroke-opacity="0.75"/>'
                f'<circle cx="{ex}" cy="{ey}" r="5" fill="{BG}" stroke="{col}" stroke-width="2.2"/>')
            cards.append(f'<rect x="{x}" y="{y}" width="{CW}" height="{h}" rx="12" fill="{CARD}" stroke="{EDGE}"/>')
            cards.append(f'<rect x="{x}" y="{y}" width="{CW}" height="4" rx="2" fill="{col}"/>')
            cards.append(f'<text x="{x + 20}" y="{y + 36}" font-size="19" font-weight="700" fill="{col}">{esc(title)}</text>')
            cards.append(f'<line x1="{x + 20}" y1="{y + HEAD - 6}" x2="{x + CW - 20}" y2="{y + HEAD - 6}" stroke="{EDGE}"/>')
            for i, it in enumerate(items):
                ty = y + HEAD + 20 + i * ROW
                cards.append(f'<circle cx="{x + 25}" cy="{ty - 5.5}" r="3" fill="{col}"/>')
                cards.append(f'<text x="{x + 38}" y="{ty}" font-size="16.5" fill="{TXT}">{esc(it)}</text>')
            y += h + GAP

    out += links + cards
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r + 12}" fill="none" stroke="{BRAND}" stroke-opacity="0.18" stroke-width="8"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#core)" stroke="{BRAND}" stroke-width="2"/>')
    out.append(f'<text x="{cx}" y="{cy - 4}" text-anchor="middle" font-size="24" font-weight="700" fill="{TXT}">RevOps</text>')
    out.append(f'<text x="{cx}" y="{cy + 24}" text-anchor="middle" font-size="18" font-weight="600" fill="{BRAND}">&amp; GTM</text>')
    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------------- background timeline
STAGES = [
    ("2016–17", "EdTech SaaS", [("", ["Territory Growth", "Churn Reduction"])]),
    ("2018–21", "Infrastructure & SaaS", [("", ["$1.2M P&L", "40+ Channel Partners"])]),
    ("2021–22", "Pharma", [("", ["Product Launches", "Forecasting"])]),
    ("2023–24", "MBA", [("", ["Major: Business Analytics", "Minor: Operations"]),
                        ("INTERNSHIPS", ["Power BI", "ETL Tools", "Forecasting", "Project Management",
                                         "Six Sigma", "CRM Management"])]),
    ("2024–Now", "Biotech", [("", ["RevOps Stack", "GTM Engine", "Channel Build-Out"])]),
]
STAGE_COL = ["#7CB8FF", "#B9A2FF", "#F4A88A", "#E9C46A", BRAND]


def build_timeline():
    W, PAD, GAP = 1000, 22, 12
    CW = (W - 2 * PAD - GAP * 4) / 5
    AX, TOP, IN = 84, 116, 14
    HS, FS, LH = 18, 16, 25

    bodies = []
    for (_, head, blocks) in STAGES:
        rows = [("head", l) for l in wrap(head, HS, CW - 2 * IN, True)]
        for label, items in blocks:
            if label:
                rows.append(("label", label))
            for it in items:
                for j, l in enumerate(wrap(it, FS, CW - 2 * IN - 14)):
                    rows.append(("item" if j == 0 else "cont", l))
        bodies.append(rows)

    def rows_h(rows):
        h = 16
        for kind, _ in rows:
            h += {"head": 26, "label": 30, "item": LH, "cont": LH - 3}[kind]
        return h + 18

    H = TOP + max(rows_h(r) for r in bodies) + PAD
    out = svg_open(W, H)
    out.append(f'<line x1="{PAD}" y1="{AX}" x2="{W - PAD}" y2="{AX}" stroke="url(#axis)" stroke-width="3" stroke-linecap="round"/>')

    for i, ((year, _, _), rows) in enumerate(zip(STAGES, bodies)):
        col = STAGE_COL[i]
        x = PAD + i * (CW + GAP)
        mx = x + CW / 2
        now = i == len(STAGES) - 1
        out.append(f'<text x="{mx}" y="{AX - 26}" text-anchor="middle" font-size="22" font-weight="700" fill="{TXT}">{esc(year)}</text>')
        out.append(f'<line x1="{mx}" y1="{AX}" x2="{mx}" y2="{TOP}" stroke="{col}" stroke-width="2" stroke-opacity="0.8"/>')
        if now:
            out.append(f'<circle cx="{mx}" cy="{AX}" r="13" fill="{BRAND}" fill-opacity="0.18"/>')
        out.append(f'<circle cx="{mx}" cy="{AX}" r="7" fill="{BG}" stroke="{col}" stroke-width="3"/>')
        h = max(rows_h(r) for r in bodies)
        out.append(f'<rect x="{x}" y="{TOP}" width="{CW}" height="{h}" rx="12" fill="{CARD}" stroke="{col if now else EDGE}"/>')
        out.append(f'<rect x="{x}" y="{TOP}" width="{CW}" height="4" rx="2" fill="{col}"/>')
        y = TOP + 16
        for kind, line in rows:
            if kind == "head":
                y += 26
                out.append(f'<text x="{x + IN}" y="{y - 4}" font-size="{HS}" font-weight="700" fill="{col}">{esc(line)}</text>')
            elif kind == "label":
                y += 30
                out.append(f'<text x="{x + IN}" y="{y - 4}" font-size="12.5" font-weight="700" letter-spacing="1.4" fill="{MUT}">{esc(line)}</text>')
            else:
                y += LH if kind == "item" else LH - 3
                if kind == "item":
                    out.append(f'<circle cx="{x + IN + 3}" cy="{y - 9.5}" r="2.8" fill="{col}"/>')
                out.append(f'<text x="{x + IN + 14}" y="{y - 4}" font-size="{FS}" fill="{TXT}">{esc(line)}</text>')
    out.append("</svg>")
    return "\n".join(out)


if __name__ == "__main__":
    for name, svg in (("experience-map.svg", build_map()), ("background-timeline.svg", build_timeline())):
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(svg)
        print("wrote", name)
