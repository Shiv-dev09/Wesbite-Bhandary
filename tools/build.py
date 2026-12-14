"""Generates the static pages for bhandary.co.in into the repo given as argv[1]."""
import sys, pathlib, html

OUT = pathlib.Path(sys.argv[1])
EMAIL = "shivam@bhandary.co.in"
GITHUB = "https://github.com/Shiv-dev09"
LINKEDIN = ""  # fill in to show the LinkedIn icon

PAGES = [
    ("career", "Career", "01", "c1", "rise"),
    ("approach", "Approach", "02", "c2", "flow"),
    ("skills", "Skills", "03", "c3", "grid"),
    ("recognition", "Recognition", "04", "c4", "burst"),
]

ARROW = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'
MAIL = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m3.5 7.5 8.5 6 8.5-6"/></svg>'
COPY = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2.5"/><path d="M5 15V6.5A2.5 2.5 0 0 1 7.5 4H15"/></svg>'
GH = '<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.7c-2.78.6-3.37-1.34-3.37-1.34-.45-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.61.07-.61 1 .07 1.53 1.03 1.53 1.03.9 1.52 2.34 1.08 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.6 9.6 0 0 1 5 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.69-4.57 4.93.36.31.68.92.68 1.85v2.75c0 .27.18.58.69.48A10 10 0 0 0 12 2Z"/></svg>'
LI = '<svg width="19" height="19" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9.75h4v11H3v-11Zm6.5 0h3.83v1.5h.05c.53-1 1.84-2.05 3.79-2.05 4.05 0 4.8 2.67 4.8 6.13v5.42h-4v-4.8c0-1.15-.02-2.62-1.6-2.62-1.6 0-1.84 1.25-1.84 2.54v4.88h-4v-11Z"/></svg>'


def head(title, desc, path):
    url = "https://bhandary.co.in/" + path
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#f5f4f0">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,600;12..96,700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
<script>document.documentElement.classList.add('js')</script>
</head>
"""


def topbar(current=None):
    links = ['<a href="/"' + (' aria-current="page"' if current is None else '') + '>Home <small>00</small></a>']
    for slug, name, num, color, _ in PAGES:
        cur = ' aria-current="page"' if slug == current else ''
        links.append(f'<a href="/{slug}" style="--hover: var(--{color})"{cur}>{name} <small>{num}</small></a>')
    li = f'<a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>' if LINKEDIN else ''
    return f"""<header class="topbar">
  <button class="round-btn menu-btn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="menu" data-menu-open><span></span></button>
  <a class="wordmark" href="/" aria-label="Shivam Bhandary, home"><b>shivam</b><b>bhandary</b></a>
  <a class="talk-btn" href="mailto:{EMAIL}" aria-label="Let's talk: email Shivam"><span class="label">Let's talk</span>{ARROW}</a>
</header>

<div class="menu" id="menu" aria-hidden="true">
  <button class="round-btn menu-close" type="button" aria-label="Close menu" data-menu-close>&times;</button>
  <nav aria-label="Pages">
    {''.join(links)}
  </nav>
  <div class="menu-foot">
    <a href="mailto:{EMAIL}">{EMAIL}</a>
    {li}
    <a href="{GITHUB}" target="_blank" rel="noopener">GitHub</a>
    <span>Bengaluru, India</span>
  </div>
</div>
"""


def pill():
    return f"""<div class="pill" role="group" aria-label="Contact">
  <span class="avatar" aria-hidden="true">SB</span>
  <span class="pill-text">Hey! <span class="long">Let's talk about your next deal</span><span class="short">Let's talk</span></span>
  <span class="pill-actions">
    <a href="mailto:{EMAIL}" aria-label="Email {EMAIL}">{MAIL}</a>
    <button type="button" aria-label="Copy email address" data-copy-email>{COPY}</button>
  </span>
</div>
<div class="toast" role="status" aria-live="polite"></div>
<script src="/script.js"></script>
</body>
</html>
"""


def socials():
    items = [f'<li><a href="mailto:{EMAIL}" aria-label="Email">{MAIL}</a></li>']
    if LINKEDIN:
        items.append(f'<li><a href="{LINKEDIN}" target="_blank" rel="noopener" aria-label="LinkedIn">{LI}</a></li>')
    items.append(f'<li><a href="{GITHUB}" target="_blank" rel="noopener" aria-label="GitHub">{GH}</a></li>')
    return '<ul class="socials rise" style="--i:3" aria-label="Elsewhere">' + ''.join(items) + '</ul>'


# ---------------- Home ----------------

def home():
    cards = []
    for slug, name, num, color, motif in PAGES:
        cards.append(f"""<a class="card" href="/{slug}" style="--c: var(--{color})" draggable="false">
      <span class="card-head"><span class="card-title">{name}</span><span class="card-num">{num}</span></span>
      <span class="card-motif" data-motif="{motif}"></span>
      <span class="card-foot"><span>bhandary/{num}</span><span class="go">{ARROW}</span></span>
    </a>""")
    return head("Shivam Bhandary · Lead Solution Engineer",
                "Shivam Bhandary leads technical pre-sales for ITSM, CX and ESM platforms at Freshworks, working with enterprise accounts across India.",
                "") + f"""<body class="home">
{topbar()}
<main style="display:contents">
  <section class="hero">
    <h1 class="rise" style="--i:0">I turn enterprise complexity into closed deals.</h1>
    <p class="lede rise" style="--i:1">Lead Solution Engineer at Freshworks. I run the technical side of pre-sales for ITSM, CX and ESM platforms across India's largest enterprise accounts.</p>
    {socials()}
  </section>

  <section class="stage rise" style="--i:4" data-stage data-start="1" aria-label="Pages">
    <p class="stage-hint"><span class="keys">Drag, or use the arrow keys to browse.</span><span class="touch">Swipe to browse.</span></p>
    {''.join(cards)}
  </section>
</main>
{pill()}"""


# ---------------- Inner pages ----------------

def inner(idx, h1, lede, body, desc):
    slug, name, num, color, _ = PAGES[idx]
    nslug, nname, nnum, ncolor, _ = PAGES[(idx + 1) % len(PAGES)]
    return head(f"{name} · Shivam Bhandary", desc, slug) + f"""<body class="page" style="--c: var(--{color})">
{topbar(slug)}
<main>
  <section class="hero">
    <p class="tag rise" style="--i:0"><i></i>{num} · {name}</p>
    <h1 class="rise" style="--i:1">{h1}</h1>
    <p class="lede rise" style="--i:2">{lede}</p>
  </section>
  <div class="wrap">
    {body}
    <a class="next reveal" href="/{nslug}" style="--nc: var(--{ncolor})">
      <span><small>Next · {nnum}</small><strong>{nname}</strong></span>
      <span class="go">{ARROW}</span>
    </a>
  </div>
</main>
{pill()}"""


ROLES = [
    ("Jun 2025 to now", "Lead Solution Engineer", "Freshworks", [
        "Own the full technical pre-sales engagement for complex, multi-stakeholder enterprise opportunities across ITSM, CX and ESM.",
        "Lead technical discovery and turn pain points into solution designs spanning ITSM workflows, identity integrations (SSO/SAML, Azure AD, Okta), automation and cross-system orchestration.",
        "Technical lead for enterprise RFPs and security reviews: integration architecture, compliance controls, data flows and scalability.",
        "Built a solution design repository and standard demo talk tracks now used across the Commercial SE organisation.",
        "Lead pre-sales coverage for Freshservice ITAM and CMDB. Certified in Device42 (D42).",
    ]),
    ("Oct 2022 to May 2025", "Senior Solution Engineer", "Freshworks", [
        "Delivered Freshservice demonstrations mapped to each prospect's operating environment and business outcomes.",
        "Designed and ran POCs; wrote RFP and RFI responses covering integration, data migration and enterprise-scale deployment.",
        "Ran competitive technical analysis against ServiceNow, Zendesk and Jira Service Management to sharpen positioning.",
        "Two consecutive Freshworks CX Rockstar Awards (Q2 and Q3 2023) for the EU/UK enterprise segment.",
    ]),
    ("Jul 2021 to Sep 2022", "Assistant Manager", "Think and Learn (BYJU'S)", [
        "Led and mentored a team of 15 across customer experience and operations, driving 60% retention through empathy-led service design.",
        "Worked with Product and Sales to find upsell and cross-sell opportunities in customer journey data.",
    ]),
    ("Sep 2019 to Jun 2021", "Senior Product Specialist", "Think and Learn (BYJU'S)", [
        "Managed accounts and SLA compliance across Salesforce Service Cloud, Freshdesk, Zendesk and Leadsquared for high-MRR customers.",
        "Built customer personas and use cases to drive adoption and onboarding.",
    ]),
]


def career():
    strip = """<div class="strip reveal">
      <div><b>$1.5M+</b><span>ARR contributed across the commercial book</span></div>
      <div><b>6+</b><span>Years in ITSM and enterprise pre-sales</span></div>
      <div><b>2&times;</b><span>Freshworks CX Rockstar Award, 2023</span></div>
      <div><b>60%</b><span>Customer retention through service design</span></div>
    </div>"""
    roles = []
    for when, title, org, bullets in ROLES:
        lis = ''.join(f'<li>{html.escape(b)}</li>' for b in bullets)
        roles.append(f"""<li class="role reveal">
        <div class="role-meta"><p class="when">{when}</p><p class="org">{html.escape(org)}</p></div>
        <div><h3>{title}</h3><ul>{lis}</ul></div>
      </li>""")
    body = strip + '<ol class="roles">' + ''.join(roles) + '</ol>'
    return inner(0, "Six years inside enterprise service platforms.",
                 "I started on the support side at BYJU'S, running service desks on the same tools I now sell. Today I lead the technical side of complex enterprise deals at Freshworks.",
                 body, "Shivam Bhandary's career: from support operations at BYJU'S to Lead Solution Engineer at Freshworks.")


def approach():
    steps = [
        ("Technical discovery", "Deep discovery sessions with IT, Security and Operations stakeholders. I want the root pain point, not just the stated one."),
        ("Solution design and POC", "Pain points become solution designs spanning identity, automation and cross-system orchestration, proven in tailored demos and proofs of concept."),
        ("Close and enable", "I work with Sales to clear technical objections and keep the pipeline moving, then hand over talk tracks and playbooks the next team can reuse."),
    ]
    cards = ''.join(f"""<div class="step reveal"><span class="n">0{i+1}</span><h3>{t}</h3><p>{p}</p></div>""" for i, (t, p) in enumerate(steps))
    body = f'<div class="steps">{cards}</div>'
    return inner(1, "From first call to closed deal, in three moves.",
                 "Every enterprise engagement is different. The shape of the work is not.",
                 body, "How Shivam Bhandary runs an enterprise pre-sales engagement, from discovery to close.")


def skills():
    groups = [
        ("Pre-sales and solution engineering", ["Technical Discovery", "Value Selling", "Enterprise Deal Cycles", "POC Execution", "Solution Design", "RFP/RFI Management", "Competitive Positioning"], {"Technical Discovery", "Solution Design"}),
        ("Domain", ["ITSM", "IT Asset Management (ITAM)", "CMDB", "ESM", "CX Platforms", "Service Desk Transformation"], {"ITSM", "IT Asset Management (ITAM)"}),
        ("Technical", ["REST APIs", "JavaScript", "SSO / SAML", "Azure AD", "Okta", "Automation Rule Design", "Device42 (D42) Certified"], {"SSO / SAML", "Device42 (D42) Certified"}),
        ("Collaboration and enablement", ["Executive Stakeholder Management", "Workshop Facilitation", "Channel Partner Collaboration", "Team Mentoring", "Webinar Hosting"], {"Workshop Facilitation"}),
    ]
    out = []
    for title, tags, hl in groups:
        chips = ''.join(f'<span class="hl">{html.escape(t)}</span>' if t in hl else f'<span>{html.escape(t)}</span>' for t in tags)
        out.append(f'<div class="group reveal"><h3>{title}</h3><div class="chips">{chips}</div></div>')
    body = '<div class="groups">' + ''.join(out) + '</div>'
    return inner(2, "The toolkit behind every deal.",
                 "Pre-sales craft, service-platform depth, and enough engineering to design integrations that survive a security review.",
                 body, "Shivam Bhandary's skills across pre-sales, ITSM, ITAM, CMDB and enterprise integrations.")


def recognition():
    awards = [
        ("Q2 2023 · Freshworks", "CX Rockstar Award", "Top performing Solution Engineer, EU/UK enterprise segment.", True),
        ("Q3 2023 · Freshworks", "CX Rockstar Award", "Top performing Solution Engineer, EU/UK enterprise segment, for the second quarter running.", True),
        ("Certification", "Device42 (D42) Certified", "ITAM, CMDB and asset discovery platform certification.", False),
        ("Think and Learn (BYJU'S)", "Top Performer Award", "For customer resolution and team outcomes.", False),
    ]
    out = ''.join(f"""<div class="award reveal{' feature' if f else ''}"><p class="year">{html.escape(y)}</p><h3>{t}</h3><p>{d}</p></div>""" for y, t, d, f in awards)
    body = f'<div class="awards">{out}</div>'
    return inner(3, "Recognised for the work, quarter after quarter.",
                 "Awards and certifications from Freshworks and BYJU'S.",
                 body, "Awards and certifications held by Shivam Bhandary, including two Freshworks CX Rockstar Awards.")


FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="32" fill="#ff6a2b"/><text x="32" y="41" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-weight="700" font-size="26" letter-spacing="-1.5" fill="#111">SB</text></svg>
"""

NOT_FOUND = head("Not found · Shivam Bhandary", "This page does not exist.", "404") + f"""<body class="page" style="--c: var(--c2)">
{topbar('none')}
<main>
  <section class="hero">
    <p class="tag rise" style="--i:0"><i></i>404</p>
    <h1 class="rise" style="--i:1">This page took a different deal.</h1>
    <p class="lede rise" style="--i:2">It doesn't exist. <a href="/">Head back home</a>.</p>
  </section>
</main>
{pill()}"""

files = {
    "index.html": home(),
    "career.html": career(),
    "approach.html": approach(),
    "skills.html": skills(),
    "recognition.html": recognition(),
    "404.html": NOT_FOUND,
    "favicon.svg": FAVICON,
}
for name, content in files.items():
    (OUT / name).write_text(content, encoding="utf-8", newline="\n")
    print("wrote", name, len(content))
