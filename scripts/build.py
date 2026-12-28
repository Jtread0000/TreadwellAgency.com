#!/usr/bin/env python3
"""
Treadwell Agency — static site generator.

Assembles shared chrome (header, footer, <head>) with each route's content
and writes plain static HTML to real routes:

    /                 index.html
    /services/        services/index.html
    /training/        training/index.html
    /ai-readiness/    ai-readiness/index.html
    /approach/        approach/index.html
    /about/           about/index.html

No runtime framework — output is pure HTML/CSS + one tiny nav.js.
Run:  python3 scripts/build.py
"""

import os
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ------------------------------------------------------------------ config
SITE_URL = "https://treadwellagency.com"
EMAIL = "hello@treadwellagency.com"


def mailto(subject):
    return "mailto:" + EMAIL + "?subject=" + quote(subject)


CTA_MAILTO = mailto("Consultation request — Treadwell Agency")

# ------------------------------------------------------------------ icons
ICONS = {
    "grad": '<path d="M22 10 12 5 2 10l10 5 10-5Z"/><path d="M6 12v5c0 1 2 3 6 3s6-2 6-3v-5"/>',
    "workflow": '<rect x="3" y="3" width="8" height="8" rx="1"/><rect x="13" y="13" width="8" height="8" rx="1"/><path d="M11 7h4a2 2 0 0 1 2 2v4"/>',
    "brain": '<rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 2v2M15 2v2M9 20v2M15 20v2M2 9h2M2 15h2M20 9h2M20 15h2"/>',
    "message": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
    "route": '<circle cx="6" cy="19" r="3"/><path d="M9 19h8.5a3.5 3.5 0 0 0 0-7h-11a3.5 3.5 0 0 1 0-7H15"/><circle cx="18" cy="5" r="3"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "building": '<path d="M6 22V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v18Z"/><path d="M6 12H4a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2h2"/><path d="M18 9h2a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-2"/><path d="M10 6h4M10 10h4M10 14h4"/>',
    "eye": '<path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/>',
    "wrench": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76Z"/>',
    "trending": '<polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10Z"/><path d="m9 12 2 2 4-4"/>',
    "sparkle": '<path d="M12 3l1.9 5.8a2 2 0 0 0 1.3 1.3L21 12l-5.8 1.9a2 2 0 0 0-1.3 1.3L12 21l-1.9-5.8a2 2 0 0 0-1.3-1.3L3 12l5.8-1.9a2 2 0 0 0 1.3-1.3z"/>',
    "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
    "zap": '<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>',
    "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    "download": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/>',
}


def svg(name, size=22, sw=2):
    return (
        '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" '
        'stroke-linejoin="round" aria-hidden="true">{p}</svg>'
    ).format(s=size, sw=sw, p=ICONS[name])


# ------------------------------------------------------------------ logo
def logo(tone="blue", size=30):
    tones = {
        "blue": ("var(--tw-blue)", "var(--tw-blue)", "#fff"),
        "white": ("#fff", "#fff", "var(--tw-blue)"),
    }
    ink, mark_bg, mark_fg = tones[tone]
    gap = round(size * 0.28, 2)
    wm_fs = round(size * 0.62, 2)
    mark = (
        '<svg width="{s}" height="{s}" viewBox="0 0 200 200" aria-hidden="true">'
        '<circle cx="100" cy="100" r="100" fill="{bg}"/>'
        '<g transform="translate(44 39)" fill="{fg}">'
        '<polygon points="0 0 0 20.18 103.77 0 0 0"/>'
        '<polygon points="0 23.72 0 34.38 35.77 34.38 35.77 121.55 76.41 121.55 '
        '76.41 34.38 112.18 34.38 112.18 1.91 0 23.72"/></g></svg>'
    ).format(s=size, bg=mark_bg, fg=mark_fg)
    wm = (
        '<span class="wm" style="font-size:{fs}px;color:{ink};">'
        '<span>Tread</span><span class="thin">well</span></span>'
    ).format(fs=wm_fs, ink=ink)
    return (
        '<span class="tw-logo" style="gap:{gap}px;">{mark}{wm}</span>'
    ).format(gap=gap, mark=mark, wm=wm)


# ------------------------------------------------------------------ nav
NAV = [
    ("Individuals", "/individuals/", "individuals"),
    ("Organizations", "/organizations/", "organizations"),
    ("Workshops", "/workshops/", "workshops"),
    ("AI Readiness", "/ai-readiness/", "readiness"),
    ("Approach", "/approach/", "approach"),
]
FOOT_EXTRA = [("Services", "/services/"), ("Training", "/training/"), ("About", "/about/"), ("Contact", "/contact/")]


def header(active):
    links = "".join(
        '<a class="nav-link{act}" href="{href}">{label}</a>'.format(
            act=" active" if key == active else "", href=href, label=label
        )
        for label, href, key in NAV
    )
    mlinks = "".join(
        '<a class="{act}" href="{href}">{label}</a>'.format(
            act="active" if key == active else "", href=href, label=label
        )
        for label, href, key in NAV
    )
    return """<header class="site-header">
  <div class="bar">
    <a href="/" aria-label="Treadwell Agency home" style="display:inline-flex;">{logo}</a>
    <nav class="nav-links" aria-label="Primary">
      {links}
      <span class="nav-cta"><a class="tw-btn tw-btn--accent tw-btn--sm" href="{cta}">Book a consultation</a></span>
    </nav>
    <button class="burger" id="burger" aria-label="Menu" aria-expanded="false" aria-controls="mobile-menu">
      <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 6h16M4 12h16M4 18h16"/></svg>
    </button>
  </div>
  <div class="mobile-menu" id="mobile-menu">
    {mlinks}
    <a class="tw-btn tw-btn--accent" style="margin-top:8px;" href="{cta}">Book a consultation</a>
  </div>
</header>""".format(logo=logo("blue", 30), links=links, mlinks=mlinks, cta=CTA_MAILTO)


def footer():
    links = "".join(
        '<a href="{href}">{label}</a>'.format(href=href, label=label)
        for label, href, key in NAV
    )
    return """<footer class="site-footer">
  <div class="cols">
    <div>
      {logo}
      <p class="tagline">Workforce &amp; organization transformation for the age of AI. We solve for the human factor.</p>
    </div>
    <div>
      <div class="foot-h">Explore</div>
      <div class="foot-links">{links}{extra}</div>
    </div>
    <div>
      <div class="foot-h">Get in touch</div>
      <a class="foot-email" href="{mail}">{email}</a>
      <div style="margin-top:16px;"><a class="tw-btn tw-btn--signal tw-btn--sm" href="{cta}">Book a consultation</a></div>
    </div>
  </div>
  <div class="foot-bottom">&copy; 2026 Treadwell Agency LLC &middot; Based in Prince George&rsquo;s County, Maryland &middot; We solve for the human factor</div>
</footer>""".format(
        logo=logo("white", 28),
        links=links,
        extra="".join('<a href="{h}">{l}</a>'.format(h=h, l=l) for l, h in FOOT_EXTRA),
        mail="mailto:" + EMAIL,
        email=EMAIL,
        cta=CTA_MAILTO,
    )


# ------------------------------------------------------------------ shell
def page(active, title, description, body, path_for_canonical):
    canonical = SITE_URL + path_for_canonical
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Treadwell Agency">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{site}/assets/canvas-preview.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#271DCC">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,300..1000;1,9..40,300..1000&family=JetBrains+Mono:wght@400;500;700&display=swap">
<link rel="stylesheet" href="/assets/css/site.css">
<!-- Meta Pixel -->
<script>
!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init','1179291494491279');fbq('track','PageView');
</script>
<noscript><img height="1" width="1" style="display:none" src="https://www.facebook.com/tr?id=1179291494491279&ev=PageView&noscript=1"/></noscript>
<!-- Cloudflare Web Analytics -->
<script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "efeebce004bd4d79b183689ac350cff0"}}'></script>
</head>
<body>
{header}
<main>
{body}
</main>
{footer}
<script src="/assets/js/nav.js"></script>
</body>
</html>
""".format(
        title=title,
        desc=description,
        canonical=canonical,
        site=SITE_URL,
        header=header(active),
        body=body,
        footer=footer(),
    )


# ================================================================== content
def eyebrow(text, color="var(--tw-blue)"):
    return '<span class="tw-eyebrow" style="color:{c};">{t}</span>'.format(c=color, t=text)


def belief_band():
    return """<section class="band" style="background:var(--tw-grad-charcoal);padding:92px 28px;overflow:hidden;">
  <img class="motif" src="/assets/elements/Yellow-Waves.png" alt="" aria-hidden="true" style="left:50%;top:50%;transform:translate(-50%,-50%);width:1200px;opacity:.14;">
  <div class="wrap" style="max-width:900px;text-align:center;">
    <p style="font-family:var(--font-display);font-weight:900;font-size:clamp(1.7rem,3.4vw,2.8rem);letter-spacing:-.02em;line-height:1.08;color:#fff;margin:0;">Technology keeps changing the work.<br><span style="color:var(--tw-yellow);">We build the adaptive skills that keep people ready and resilient.</span></p>
  </div>
</section>"""


def newsletter_band(source, audience, kicker, title, copy):
    chips = "" if audience else """<div role="radiogroup" aria-label="I am" style="display:flex;gap:8px;flex-wrap:wrap;">
        <label style="display:inline-flex;align-items:center;gap:8px;padding:10px 14px;border:2px solid #000;border-radius:999px;background:#fff;font-weight:700;cursor:pointer;"><input type="radio" name="audience" value="individual"> I am a person</label>
        <label style="display:inline-flex;align-items:center;gap:8px;padding:10px 14px;border:2px solid #000;border-radius:999px;background:#fff;font-weight:700;cursor:pointer;"><input type="radio" name="audience" value="organization"> I am with a company</label>
      </div>"""
    return """<section class="band" style="background:var(--tw-grad-yellow);padding:72px 28px;">
  <div class="wrap" style="max-width:1000px;display:grid;grid-template-columns:1.2fr 1fr;gap:36px;align-items:center;" data-nl-grid>
    <div>
      <div style="font-family:var(--font-mono);font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#000;">{kicker}</div>
      <h3 style="font-family:var(--font-display);font-weight:900;font-size:clamp(1.6rem,3vw,2.4rem);letter-spacing:-.02em;line-height:1.02;margin:12px 0 10px;color:#000;">{title}</h3>
      <p style="margin:0;color:#000;line-height:1.55;max-width:48ch;">{copy}</p>
    </div>
    <form class="nl-form" data-source="{src}" data-audience="{aud}" style="display:grid;gap:10px;" novalidate>
      {chips}
      <input name="firstName" placeholder="Full name" autocomplete="name" aria-label="Full name" style="padding:14px 16px;border:2px solid #000;border-radius:8px;font:inherit;font-size:16px;background:#fff;">
      <input name="email" type="email" placeholder="Email" autocomplete="email" aria-label="Email" required style="padding:14px 16px;border:2px solid #000;border-radius:8px;font:inherit;font-size:16px;background:#fff;">
      <input name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;">
      <button class="tw-btn tw-btn--primary" type="submit" style="justify-self:start;">Subscribe</button>
      <p class="nl-msg" role="status" style="margin:0;font-size:14px;color:#000;min-height:1.2em;"></p>
    </form>
  </div>
</section>""".format(src=source, aud=audience, kicker=kicker, title=title, copy=copy, chips=chips)

def cta_strip(heading, body_html, btn_label, btn_href, btn_variant="accent"):
    body = (
        '<p style="color:var(--text-body);line-height:1.55;max-width:52ch;margin:0 auto 26px;">{b}</p>'.format(b=body_html)
        if body_html
        else ""
    )
    return """<section style="background:var(--tw-neutral-50);padding:88px 28px 96px;">
  <div class="wrap" style="max-width:1000px;text-align:center;">
    <h3 style="font-family:var(--font-display);font-weight:900;font-size:clamp(1.6rem,3vw,2.4rem);letter-spacing:-.02em;margin:0 0 18px;">{h}</h3>
    {body}
    <a class="tw-btn tw-btn--{v} tw-btn--lg" href="{href}">{label}</a>
  </div>
</section>""".format(h=heading, body=body, v=btn_variant, href=btn_href, label=btn_label)


def detail_card(icon, title, para, checks, outcome, tag_html=""):
    checks_html = "".join(
        '<span><span class="tick">✓</span>{c}</span>'.format(c=c) for c in checks
    )
    if tag_html:
        head = (
            '<div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:8px;">'
            '<h3 style="font-family:var(--font-display);font-weight:800;font-size:24px;margin:0;letter-spacing:-.01em;">{t}</h3>{tag}</div>'
        ).format(t=title, tag=tag_html)
    else:
        head = (
            '<h3 style="font-family:var(--font-display);font-weight:800;font-size:24px;margin:0 0 8px;letter-spacing:-.01em;">{t}</h3>'
        ).format(t=title)
    return """<article class="tw-card tw-card--plain">
  <div class="detail-grid">
    <span class="icon-chip-wash">{icon}</span>
    <div>
      {head}
      <p style="margin:0 0 16px;color:var(--text-body);line-height:1.55;max-width:62ch;">{para}</p>
      <div class="checklist">{checks}</div>
      <div class="outcome-line">Outcome &mdash; {outcome}</div>
    </div>
  </div>
</article>""".format(
        icon=svg(icon, 26), head=head, para=para, checks=checks_html, outcome=outcome
    )


# ---------------------------------------------------------------- HOME
def home_body():
    offerings = [
        ("grad", "Workforce Readiness", "Preparing employees and organizations for the future of work through practical AI capability development."),
        ("workflow", "Organizational Transformation", "Helping organizations move from AI experimentation to enterprise-wide adoption."),
        ("brain", "AI Strategy", "Helping leaders understand where AI creates value &mdash; and how to implement it responsibly."),
    ]
    cards = "".join(
        """<article class="tw-card tw-card--hard">
      <div style="display:flex;flex-direction:column;gap:14px;height:100%;">
        <span class="icon-chip-blue">{icon}</span>
        <h3 style="font-family:var(--font-display);font-weight:800;font-size:23px;margin:0;letter-spacing:-.01em;">{t}</h3>
        <p style="margin:0;color:var(--text-body);line-height:1.55;">{d}</p>
      </div>
    </article>""".format(icon=svg(ic, 24), t=t, d=d)
        for ic, t, d in offerings
    )

    topic = """<section style="background:var(--tw-neutral-50);padding:0 28px 96px;">
  <div class="wrap">
    <article class="tw-card tw-card--signal">
      <div class="topic-grid" style="display:grid;grid-template-columns:1.4fr 1fr;gap:36px;align-items:center;">
        <div>
          {eb}
          <h3 style="font-family:var(--font-display);font-weight:900;font-size:clamp(1.6rem,3vw,2.4rem);letter-spacing:-.02em;line-height:1.02;margin:14px 0 12px;">Prompt School</h3>
          <p style="margin:0 0 22px;color:rgba(10,10,10,.78);line-height:1.55;max-width:52ch;">A hands-on, three-hour workshop in two levels. 1.0 teaches your people to brief an AI so it does what they mean. 2.0 has them build a real workflow and leave with an agent they made. On site or online, for schools, small businesses, and teams. Next public session: Bowie State University, new date coming.</p>
          <a class="tw-btn tw-btn--primary" href="https://joinpromptschool.com">See Prompt School</a>
        </div>
        <div style="display:grid;gap:12px;">
          {facts}
        </div>
      </div>
    </article>
  </div>
</section>""".format(
        eb=eyebrow("AI Training", "var(--tw-black)"),
        cta=CTA_MAILTO,
        facts="".join(
            '<div style="background:rgba(10,10,10,.06);border-radius:10px;padding:16px 18px;">'
            '<div style="font-family:var(--font-mono);font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:rgba(10,10,10,.6);">{k}</div>'
            '<div style="font-weight:700;margin-top:4px;">{v}</div></div>'.format(k=k, v=v)
            for k, v in [("Format", "Three hours, on site or online"), ("For", "Schools, small businesses, teams"), ("Outcome", "A workflow you leave with")]
        ),
    )

    return """<div>
  <div class="band" style="overflow:hidden;background:var(--tw-grad-yellow);">
    <img class="motif" src="/assets/elements/White-Track.png" alt="" aria-hidden="true" style="right:-60px;top:-40px;width:904px;height:848px;opacity:.55;">
    <div class="wrap" style="padding:112px 28px 118px;">
      {eb}
      <h1 class="hero-h1" style="font-size:clamp(3rem,7vw,6rem);line-height:.92;color:var(--tw-black);max-width:15ch;">We solve for the <span style="color:var(--tw-red);">human</span> factor</h1>
      <p class="lead" style="color:rgba(10,10,10,.78);max-width:52ch;margin:26px 0 34px;font-weight:500;">Treadwell prepares leaders, employees, and businesses for the future of work in the age of AI &mdash; and beyond. We start with your business outcomes, not the tools.</p>
      <div class="doors" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;max-width:760px;">
        <a class="tw-card tw-card--interactive" href="/individuals/" style="display:flex;flex-direction:column;gap:10px;text-decoration:none;color:var(--tw-black);background:#fff;">
          <span style="font-family:var(--font-mono);font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--tw-blue);">I am a person</span>
          <span style="font-family:var(--font-display);font-weight:900;font-size:24px;letter-spacing:-.01em;line-height:1.05;">Evolve your career</span>
          <span style="color:var(--text-body);line-height:1.5;">Explore what you could become, build the capabilities to get there, and keep up as work changes.</span>
          <span style="font-weight:700;color:var(--tw-blue);margin-top:auto;">For individuals {arrow}</span>
        </a>
        <a class="tw-card tw-card--interactive" href="/organizations/" style="display:flex;flex-direction:column;gap:10px;text-decoration:none;color:#fff;background:var(--tw-black);">
          <span style="font-family:var(--font-mono);font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--tw-yellow);">I am a company</span>
          <span style="font-family:var(--font-display);font-weight:900;font-size:24px;letter-spacing:-.01em;line-height:1.05;">Ready your workforce</span>
          <span style="color:rgba(255,255,255,.82);line-height:1.5;">AI readiness, workforce transformation, and the training that makes the technology worth it.</span>
          <span style="font-weight:700;color:var(--tw-yellow);margin-top:auto;">For organizations {arrow}</span>
        </a>
      </div>
      <p style="margin:26px 0 0;color:rgba(10,10,10,.7);">Not sure which? <a href="{cta}" style="color:var(--tw-black);font-weight:700;">Book a consultation</a> and we will point you to the right door.</p>
    </div>
  </div>

  <section class="band" style="background:var(--tw-grad-blue);padding:88px 28px;overflow:hidden;">
    <img class="motif" src="/assets/elements/White-Donut.png" alt="" aria-hidden="true" style="right:-120px;top:50%;transform:translateY(-50%);width:520px;opacity:.5;">
    <div class="wrap" style="max-width:1000px;">
      {eb_phil}
      <h2 class="h2-display" style="font-size:clamp(2rem,4.4vw,3.4rem);line-height:1;color:#fff;margin:16px 0 22px;max-width:20ch;">Technology is changing faster than organizations can adapt.</h2>
      <p class="lead" style="color:rgba(255,255,255,.82);max-width:60ch;line-height:1.6;margin:0;">Our mission is to increase human capability faster than technology increases complexity. Rather than starting with AI tools, we begin with the outcomes your business is trying to reach.</p>
    </div>
  </section>

  <section style="background:var(--bg);padding:96px 28px;">
    <div class="wrap">
      {eb_do}
      <h2 class="h2-display" style="font-size:clamp(2rem,4vw,3.25rem);margin:14px 0 46px;max-width:22ch;">Three ways we build readiness</h2>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:22px;">
        {cards}
      </div>
    </div>
  </section>

  {topic}

  {newsletter}

  {belief}
</div>""".format(
        eb=eyebrow("Workforce &amp; Organization Transformation"),
        newsletter=newsletter_band("treadwellagency.com/home", "", "Newsletter", "Think alongside us.", "Workforce readiness, career evolution, and what AI is doing to work. Tell us which side you are on and we send the right letter. Occasional, never noisy."),
        cta=CTA_MAILTO,
        arrow=svg("arrow", 18, 2.5),
        eb_phil=eyebrow("Our philosophy", "var(--tw-yellow)"),
        eb_do=eyebrow("What we do"),
        cards=cards,
        topic=topic,
        belief=belief_band(),
    )


# ---------------------------------------------------------------- INDIVIDUALS (B2C)
def individuals_body():
    cards = "".join([
        detail_card("sparkle", "Prompt School",
            "A hands-on AI literacy workshop that teaches you to think with AI, not just type at it. Free public sessions, starting at Bowie State University, and a virtual course on the way.",
            ["Three hours, zero experience required", "Learn to prompt, then build an agent", "A certificate you can show", "Next Bowie State session: new date coming"],
            "You leave able to put AI to work for yourself.",
            '<span class="tw-tag tw-tag--yellow tw-tag--soft">Next date soon</span>'),
        detail_card("eye", "Career Curiosity",
            "Explore careers through exposure and evidence before you commit to a path. Many people rule out whole fields on a first impression; a conversation and a few structured looks change that.",
            ["A conversation about where you are and where you could go", "Industry exploration and professional exposure", "Career foresight: how your field is changing", "Honest about what you would need to learn"],
            "Career awareness, curiosity, and a decision you can defend.",
            '<span class="tw-tag tw-tag--blue tw-tag--soft">By conversation</span>'),
        detail_card("route", "CareerReady",
            "A structured path from where you are to where you want to be: readiness assessment, transferable and adjacent skills, professional identity, transition planning, and coaching through the move.",
            ["Readiness assessment and personal pathway", "Adjacent skills you already have", "AI and workforce literacy", "Mobility coaching, interview prep, placement support"],
            "The knowledge, confidence, and agency to pursue the next role.",
            '<span class="tw-tag tw-tag--yellow tw-tag--soft">Waitlist</span>'),
    ])
    waitlist = mailto("CareerReady waitlist") + quote("\n\nWhere I am today:\n\nWhere I think I could go:\n\nWhat I believe I am missing:\n").replace("%0A", "%0D%0A")
    return """<div>
  <div class="band" style="overflow:hidden;background:var(--tw-grad-yellow);">
    <img class="motif" src="/assets/elements/White-Track.png" alt="" aria-hidden="true" style="right:-60px;top:-40px;width:904px;height:848px;opacity:.55;">
    <div class="wrap" style="padding:104px 28px 96px;">
      {eb}
      <h1 class="hero-h1" style="font-size:clamp(2.6rem,6vw,5rem);line-height:.95;color:var(--tw-black);max-width:16ch;">Your career is evolving. <span style="color:var(--tw-red);">So can you.</span></h1>
      <p class="lead" style="color:rgba(10,10,10,.78);max-width:54ch;margin:26px 0 34px;font-weight:500;">Work is changing faster than any one job description. We help you discover what you could become, build the capabilities to get there, and keep moving as the ground shifts.</p>
      <div class="btn-row">
        <a class="tw-btn tw-btn--primary tw-btn--lg" href="https://joinpromptschool.com/workshops/fa26bsu">Join Prompt School {arrow}</a>
        <a class="tw-btn tw-btn--outline tw-btn--lg" href="{curious}">Start a conversation</a>
      </div>
    </div>
  </div>
  <section style="background:var(--bg);padding:88px 28px;">
    <div class="wrap" style="max-width:1100px;display:grid;gap:22px;">
      {eb_do}
      <h2 class="h2-display" style="font-size:clamp(2rem,4vw,3.25rem);margin:14px 0 16px;max-width:22ch;">Three ways to evolve</h2>
      {cards}
    </div>
  </section>
  <section style="background:var(--tw-neutral-50);padding:0 28px 96px;">
    <div class="wrap">
      <article class="tw-card tw-card--signal">
        <div class="topic-grid">
          <div>
            {eb_wl}
            <h3 style="font-family:var(--font-display);font-weight:900;font-size:clamp(1.6rem,3vw,2.4rem);letter-spacing:-.02em;line-height:1.02;margin:14px 0 12px;">Join the CareerReady waitlist</h3>
            <p style="margin:0 0 22px;color:rgba(10,10,10,.78);line-height:1.55;max-width:52ch;">Three questions. Where you are, where you think you could go, and what you believe you are missing. Your answers shape the program and you hear first when it opens.</p>
            <a class="tw-btn tw-btn--primary" href="{waitlist}">Join the waitlist</a>
          </div>
          <div style="display:grid;gap:12px;">
            {facts}
          </div>
        </div>
      </article>
    </div>
  </section>
  {newsletter}
  {belief}
</div>""".format(
        eb=eyebrow("For individuals"),
        newsletter=newsletter_band("treadwellagency.com/individuals", "individual", "The Career Evolution letter", "Keep evolving.", "For people navigating their own careers: where work is heading, which capabilities travel, and how to make the next move with evidence instead of guesswork. Occasional, never noisy."),
        arrow=svg("arrow", 18, 2.5),
        curious=mailto("Career curiosity conversation"),
        eb_do=eyebrow("What we offer"),
        cards=cards,
        eb_wl=eyebrow("Coming next", "var(--tw-black)"),
        waitlist=waitlist,
        facts="".join(
            '<div style="background:rgba(10,10,10,.06);border-radius:10px;padding:16px 18px;">'
            '<div style="font-family:var(--font-mono);font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:rgba(10,10,10,.6);">{k}</div>'
            '<div style="font-weight:700;margin-top:4px;">{v}</div></div>'.format(k=k, v=v)
            for k, v in [("Who", "Career changers, early career, anyone facing displacement"), ("Format", "Assessment, pathway, coaching"), ("Also coming", "Adoption Score: how ready you are to take on new work")]
        ),
        belief=belief_band(),
    )


# ---------------------------------------------------------------- ORGANIZATIONS (B2B)
def organizations_body():
    cards = "".join(
        """<a class="tw-card tw-card--interactive" href="{href}" style="display:flex;flex-direction:column;gap:12px;text-decoration:none;color:inherit;">
      <span class="icon-chip-blue">{icon}</span>
      <h3 style="font-family:var(--font-display);font-weight:800;font-size:22px;margin:0;letter-spacing:-.01em;">{t}</h3>
      <p style="margin:0;color:var(--text-body);line-height:1.55;">{d}</p>
      <span style="font-weight:700;color:var(--tw-blue);margin-top:auto;">{l} {arrow}</span>
    </a>""".format(icon=svg(ic, 24), t=t, d=d, href=h, l=l, arrow=svg("arrow", 16, 2.5))
        for ic, t, d, h, l in [
            ("brain", "AI Readiness", "From experimentation to operating model. Four pathways, from an on-demand advisor to a full engagement, built on the AI Readiness Canvas and See. Solve. Scale.", "/ai-readiness/", "See the pathways"),
            ("grad", "Workforce Readiness and Training", "Role-based courses, WIOA-funded programs, and annual cybersecurity training that build durable capability from frontline to executive.", "/training/", "See training"),
            ("workflow", "Organizational Transformation", "Governance, modernization, and human-centered change that moves AI into how the organization actually operates.", "/services/", "See services"),
            ("users", "Workshops", "Prompt School for schools, small businesses, and teams. AI for Business Growth for companies and associations. Live, on-site or virtual.", "/workshops/", "See workshops"),
        ]
    )
    return """<div>
  <div class="band" style="background:var(--tw-grad-blue);padding:104px 28px 92px;overflow:hidden;">
    <img class="motif" src="/assets/elements/White-Donut.png" alt="" aria-hidden="true" style="right:-80px;top:-40px;width:480px;opacity:.5;">
    <div class="wrap">
      {eb}
      <h1 class="hero-h1" style="font-size:clamp(2.6rem,6vw,5rem);line-height:.95;color:#fff;max-width:16ch;">Ready your workforce for what comes next</h1>
      <p class="lead" style="color:rgba(255,255,255,.82);max-width:56ch;margin-top:22px;">Workforce readiness and transformation for the age of AI. We start with the outcomes your business is trying to reach, then build the human capability that makes the technology worth what you paid for it.</p>
      <div class="btn-row" style="margin-top:30px;">
        <a class="tw-btn tw-btn--accent tw-btn--lg" href="{mail}">Book a consultation {arrow}</a>
        <a class="tw-btn tw-btn--inverse tw-btn--lg" href="/ai-readiness/">Start with AI Readiness</a>
      </div>
    </div>
  </div>
  <section style="background:var(--bg);padding:88px 28px;">
    <div class="wrap">
      {eb_do}
      <h2 class="h2-display" style="font-size:clamp(2rem,4vw,3.25rem);margin:14px 0 40px;max-width:22ch;">Four doors in</h2>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:22px;">
        {cards}
      </div>
    </div>
  </section>
  {cta}
  {newsletter}
  {belief}
</div>""".format(
        eb=eyebrow("For organizations", "var(--tw-yellow)"),
        newsletter=newsletter_band("treadwellagency.com/organizations", "organization", "The Workforce Readiness letter", "Ready your people.", "For leaders preparing a workforce for AI: readiness, role evolution, what is working in other organizations, and executive briefings as they publish. Occasional, never noisy."),
        arrow=svg("arrow", 18, 2.5),
        mail=CTA_MAILTO,
        cta=cta_strip("Tell us about the team and the problem", "A 30-minute fit call, honest about whether this is a workshop, a session, advisory, or not a fit. Then scope, dates, work.", "Book a consultation", CTA_MAILTO, "accent"),
        eb_do=eyebrow("Where to start"),
        cards=cards,
        belief=belief_band(),
    )


# ---------------------------------------------------------------- CONTACT
def contact_body():
    return """<div>
  <div class="band" style="background:var(--tw-grad-charcoal);padding:96px 28px 84px;overflow:hidden;">
    <img class="motif" src="/assets/elements/Yellow-Waves.png" alt="" aria-hidden="true" style="left:50%;top:50%;transform:translate(-50%,-50%);width:1200px;opacity:.14;">
    <div class="wrap">
      {eb}
      <h1 class="hero-h1" style="font-size:clamp(2.4rem,5.5vw,4.5rem);line-height:.95;color:#fff;max-width:16ch;">Tell us about the room</h1>
      <p class="lead" style="color:rgba(255,255,255,.82);max-width:54ch;margin-top:22px;">Keynotes, workshops, advisory, training, or a career question of your own. One address reaches a person, and we reply personally.</p>
      <div class="btn-row" style="margin-top:30px;">
        <a class="tw-btn tw-btn--accent tw-btn--lg" href="{cta}">Book a consultation {arrow}</a>
        <a href="mailto:{email}" style="color:#fff;font-weight:700;align-self:center;word-break:break-all;">{email}</a>
      </div>
    </div>
  </div>
  <section style="background:var(--bg);padding:72px 28px;">
    <div class="wrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:22px;">
      <a class="tw-card tw-card--interactive" href="/individuals/" style="text-decoration:none;color:inherit;display:flex;flex-direction:column;gap:8px;"><span class="icon-chip-blue">{i1}</span><h3 style="font-family:var(--font-display);font-weight:800;font-size:20px;margin:0;">For individuals</h3><p style="margin:0;color:var(--text-body);">Prompt School, career conversations, the CareerReady waitlist.</p></a>
      <a class="tw-card tw-card--interactive" href="/organizations/" style="text-decoration:none;color:inherit;display:flex;flex-direction:column;gap:8px;"><span class="icon-chip-blue">{i2}</span><h3 style="font-family:var(--font-display);font-weight:800;font-size:20px;margin:0;">For organizations</h3><p style="margin:0;color:var(--text-body);">AI readiness, training, transformation, workshops.</p></a>
      <a class="tw-card tw-card--interactive" href="https://simciasecurity.com" style="text-decoration:none;color:inherit;display:flex;flex-direction:column;gap:8px;"><span class="icon-chip-blue">{i3}</span><h3 style="font-family:var(--font-display);font-weight:800;font-size:20px;margin:0;">Cybersecurity</h3><p style="margin:0;color:var(--text-body);">Compliance and human-risk advisory run through Simcia Security.</p></a>
    </div>
  </section>
  {newsletter}
</div>""".format(
        eb=eyebrow("Contact", "var(--tw-yellow)"),
        cta=CTA_MAILTO, email=EMAIL, arrow=svg("arrow", 18, 2.5),
        i1=svg("users", 24), i2=svg("building", 24), i3=svg("shield", 24),
        newsletter=newsletter_band("treadwellagency.com/contact", "", "Newsletter", "Think alongside us.", "The general Treadwell letter: workforce readiness, career evolution, and what AI is doing to work. Occasional, never noisy."),
    )



# ---------------------------------------------------------------- SPEAKING: HRDS 2026
HRDS_SLIDES_PDF = "/speaking/hrds/Treadwell_HRD-Symposium-2026_The-Human-Advantage.pdf"
HRDS_PACK_ZIP = "/speaking/hrds/Treadwell_HRDS-2026_Resource-Pack.zip"
HRDS_BRIEF_PDF = "/speaking/hrds/Treadwell_The-Modular-Workforce.pdf"
HRDS_LINKS = {
    "coursera": "https://www.coursera.org/skills-reports/global",
    "pwc": "https://www.pwc.com/gx/en/services/ai/ai-jobs-barometer.html",
    "iftf2036": "https://www.iftf.org/ten-year-forecast-2036/#discernment",
    "iftf2011": "https://www.iftf.org/projects/future-work-skills-2020/",
    "dell2030": "https://www.iftf.org/projects/future-of-work-next-era-of-human-machine-partnerships/",
    "nasem": "https://www.nationalacademies.org/publications/27644",
    "emerald": "https://doi.org/10.1108/978-1-80262-325-320220001",
    "techcrunch": "https://techcrunch.com/2026/01/05/lego-smart-bricks-introduce-a-new-way-to-build-and-they-dont-require-screens/",
    "wef2025": "https://www3.weforum.org/docs/WEF_Future_of_Jobs_Report_2025.pdf",
    "wef2026": "https://www.weforum.org/publications/four-futures-for-jobs-in-the-new-economy-ai-and-talent-in-2030/",
    "deloitte": "https://www.deloitte.com/content/dam/insights/articles/2025/glob187692_global-human-capital-trends/DI_2025-Global-Human-Capital-Trends.pdf",
    "elon2035": "https://imaginingthedigitalfuture.org/wp-content/uploads/2025/03/Being-Human-in-2035-ITDF-report.pdf",
    "lee2025": "https://www.microsoft.com/en-us/research/publication/the-impact-of-generative-ai-on-critical-thinking-self-reported-reductions-in-cognitive-effort-and-confidence-effects-from-a-survey-of-knowledge-workers/",
    "oecd": "https://www.oecd.org/content/dam/oecd/en/about/projects/edu/education-2040/1-1-learning-compass/OECD_Learning_Compass_2030_Concept_Note_Series.pdf",
    "nesta": "https://media.nesta.org.uk/documents/the_future_of_skills_employment_in_2030_0.pdf",
    "pew": "https://www.pewresearch.org/wp-content/uploads/sites/9/2017/05/PI_2017.05.03_Future-of-Job-Skills_FINAL.pdf",
    "gdi": "https://gdi.ch/en/web/content/6889?unique=59dfbc29469a12bd12b8930bdf5ec34360aeaea3&download=true",
    "rashidi": "https://www.hks.harvard.edu/centers/mrcbg/publications/future-work-age-automation-augmentation-and-agentic-ai",
    "elon2026": "https://imaginingthedigitalfuture.org/reports-and-publications/human-resilience-in-the-age-of-ai/",
}

HRDS_CITED = [
    ("Coursera and Udemy", "Global Skills Report 2026", "2026", "coursera",
     "Source of the Dr. Josh Pasek quote and the enrollment figures."),
    ("PwC", "2026 Global AI Jobs Barometer", "2026", "pwc",
     "Wage and productivity premiums in AI-exposed roles."),
    ("Institute for the Future", "Ten-Year Forecast 2036: What We Choose Next", "2026", "iftf2036",
     "Discernment as the decade's most essential skill. Foresight, not findings: a plausible 2036, not a measured 2026."),
    ("Institute for the Future", "Future Work Skills 2020", "2011", "iftf2011",
     "The ten skills forecast fifteen years ago, and what held up."),
    ("Institute for the Future for Dell Technologies", "The Future of Work: The Next Era of Human-Machine Partnerships", "2019", "dell2030",
     "Human and machine partnerships in the next era of work."),
    ("National Academies of Sciences, Engineering, and Medicine", "Artificial Intelligence and the Future of Work", "2025", "nasem",
     "What the evidence does and does not yet say about AI and jobs."),
    ("Akkaya, B. and Ahmed, J.", "VUCA-RR Toward Industry 5.0, chapter 1 in Agile Management and VUCA-RR (Emerald)", "2022", "emerald",
     "The VUCA-RR frame: rapidity and radicality added to volatility, uncertainty, complexity and ambiguity."),
    ("TechCrunch", "Lego Smart Bricks introduce a new way to build, and they don&rsquo;t require screens", "Jan 5, 2026", "techcrunch",
     "The brick that knows where it is: the opening image of the talk."),
]

HRDS_FURTHER = [
    ("World Economic Forum", "The Future of Jobs Report 2025", "wef2025",
     "Analytical thinking, resilience, flexibility and leadership top the employer skill list."),
    ("World Economic Forum", "Four Futures for Jobs in the New Economy: AI and Talent in 2030", "wef2026",
     "Four scenarios for how AI and talent could combine by 2030."),
    ("Deloitte", "2025 Global Human Capital Trends", "deloitte",
     "HR research on building workers' capacity to think deeply as AI takes on more tasks."),
    ("Elon University, Imagining the Digital Future Center", "Being Human in 2035", "elon2035",
     "Experts on how AI may change the way people think, decide and act."),
    ("Lee et al., Carnegie Mellon and Microsoft Research", "The Impact of Generative AI on Critical Thinking (CHI 2025)", "lee2025",
     "Survey of knowledge workers: confidence in AI lowers critical-thinking effort."),
    ("OECD", "Learning Compass 2030 concept notes, including Transformative Competencies", "oecd",
     "Coping with uncertainty and acting meaningfully when goals shift, as a human competency."),
    ("Nesta and Pearson", "The Future of Skills: Employment in 2030", "nesta",
     "Judgment, decision making and systems thinking rising in importance."),
    ("Pew Research Center", "The Future of Jobs and Jobs Training", "pew",
     "Experts on the hard-to-teach skills that will be valued most."),
    ("Gottlieb Duttweiler Institute", "Future Skills: Four scenarios for the world of tomorrow", "gdi",
     "Four scenarios and the skills each one calls for."),
]

HRDS_PREP = [
    ("Rashidi, S., Harvard Kennedy School", "Future of Work in the Age of Automation, Augmentation, and Agentic AI (M-RCBG Associate Working Paper 276, 2026)", "rashidi",
     "Why some entry-level tasks should stay human: they build the judgment senior roles need later."),
    ("Anderson, J. and Rainie, L., Elon University", "Building a Human Resilience Infrastructure for the Age of AI (2026)", "elon2026",
     "Expert canvass on metacognition, discernment and epistemic vigilance."),
]


def hrds_source_row(pub, title, year, key, note):
    yr = ' <span style="color:var(--text-body);font-weight:400;">({y})</span>'.format(y=year) if year else ""
    return """<li style="padding:18px 0;border-top:1px solid rgba(10,10,10,.12);display:grid;grid-template-columns:minmax(0,1fr) auto;gap:10px 18px;align-items:start;" data-src-row>
  <div style="min-width:0;">
    <div style="font-family:var(--font-mono);font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--tw-blue);font-weight:700;">{pub}</div>
    <div style="font-weight:800;font-size:18px;line-height:1.3;margin:4px 0 6px;">{title}{yr}</div>
    <p style="margin:0;color:var(--text-body);line-height:1.5;max-width:62ch;">{note}</p>
  </div>
  <a class="tw-btn tw-btn--outline tw-btn--sm" href="{href}" target="_blank" rel="noopener" style="white-space:nowrap;">Open {arrow}</a>
</li>""".format(pub=pub, title=title, yr=yr, note=note, href=HRDS_LINKS[key], arrow=svg("arrow", 16, 2.5))


def speaking_hrds_body():
    slides_exists = os.path.exists(os.path.join(ROOT, HRDS_SLIDES_PDF.lstrip("/")))
    if slides_exists:
        slides_btn = '<a class="tw-btn tw-btn--accent tw-btn--lg" href="{h}" download>Slides (PDF) {d}</a> <a class="tw-btn tw-btn--inverse tw-btn--lg" href="{b}" download>The Modular Workforce (PDF) {d}</a>'.format(h=HRDS_SLIDES_PDF, b=HRDS_BRIEF_PDF, d=svg("download", 18, 2.5))
        slides_card = """<article class="tw-card tw-card--hard" data-slides-card style="background:var(--tw-yellow);display:grid;grid-template-columns:auto minmax(0,1fr);gap:18px;align-items:center;">
        <span class="icon-chip-blue">{ic}</span>
        <div>
          <h3 style="font-family:var(--font-display);font-weight:800;font-size:22px;margin:0 0 4px;letter-spacing:-.01em;">Today&rsquo;s slides</h3>
          <p style="margin:0 0 14px;color:#000;line-height:1.5;">The deck as presented, to revisit and share with your team. PDF.</p>
          <div class="btn-row" style="gap:10px;"><a class="tw-btn tw-btn--primary" href="{h}" download>Download the slides {d}</a><a class="tw-btn tw-btn--outline" href="{z}" download>Full pack (ZIP)</a></div>
        </div>
      </article>
      <article class="tw-card tw-card--hard" data-slides-card style="background:var(--tw-blue);color:#fff;display:grid;grid-template-columns:auto minmax(0,1fr);gap:18px;align-items:center;">
        <span class="icon-chip-wash" style="background:rgba(255,255,255,.14);color:#fff;">{ib}</span>
        <div>
          <h3 style="font-family:var(--font-display);font-weight:800;font-size:22px;margin:0 0 4px;letter-spacing:-.01em;color:#fff;">The Modular Workforce</h3>
          <p style="margin:0 0 14px;color:rgba(255,255,255,.88);line-height:1.5;">Redefining skills evolution in the age of AI. A four page brief that distills the talk: the four human capacities, the evidence, and a hire, develop and measure plan. PDF.</p>
          <a class="tw-btn tw-btn--accent" href="{b}" download>Download the brief {d}</a>
        </div>
      </article>""".format(ic=svg("download", 24), ib=svg("eye", 24), h=HRDS_SLIDES_PDF, z=HRDS_PACK_ZIP, b=HRDS_BRIEF_PDF, d=svg("download", 16, 2.5))
    else:
        slides_btn = '<a class="tw-btn tw-btn--accent tw-btn--lg" href="{h}" download>Download the pack (ZIP) {d}</a>'.format(h=HRDS_PACK_ZIP, d=svg("download", 18, 2.5))
        slides_card = """<article class="tw-card tw-card--hard" data-slides-card style="background:var(--tw-yellow);display:grid;grid-template-columns:auto minmax(0,1fr);gap:18px;align-items:center;">
        <span class="icon-chip-blue">{ic}</span>
        <div>
          <h3 style="font-family:var(--font-display);font-weight:800;font-size:22px;margin:0 0 4px;letter-spacing:-.01em;">Today&rsquo;s slides</h3>
          <p style="margin:0 0 14px;color:#000;line-height:1.5;">The report pack is ready now as a ZIP: every source with its publisher link. The deck PDF joins it right after the session.</p>
          <a class="tw-btn tw-btn--primary" href="{z}" download>Download the pack (ZIP) {d}</a>
        </div>
      </article>""".format(ic=svg("download", 24), z=HRDS_PACK_ZIP, d=svg("download", 16, 2.5))

    cited = "".join(hrds_source_row(*r) for r in HRDS_CITED)
    further = "".join(hrds_source_row(p, t, "", k, n) for p, t, k, n in HRDS_FURTHER)
    prep = "".join(hrds_source_row(p, t, "", k, n) for p, t, k, n in HRDS_PREP)
    speak_mailto = mailto("Speaking inquiry: The Human Advantage in the AI Era")

    return """<div>
  <div class="band" style="background:var(--tw-grad-blue);padding:96px 28px 84px;overflow:hidden;">
    <img class="motif" src="/assets/elements/White-Donut.png" alt="" aria-hidden="true" style="right:-90px;top:-60px;width:520px;opacity:.18;">
    <div class="wrap">
      {eb}
      <h1 class="hero-h1" style="font-size:clamp(2.4rem,5.5vw,4.5rem);line-height:.95;color:#fff;max-width:14ch;">The <span style="color:var(--tw-yellow);">Human</span> Advantage in the AI&nbsp;Era</h1>
      <p style="margin:22px 0 0;color:rgba(255,255,255,.9);font-weight:700;font-size:1.05rem;line-height:1.5;max-width:60ch;">2026 Human Resource Development Symposium &middot; Bowie State University<br>Saturday, December 5, 2026 &middot; 10:30 to 11:00 AM &middot; Beacon Room<br>Speaker: Jeremy Treadwell</p>
      <p class="lead" style="color:rgba(255,255,255,.82);max-width:56ch;margin-top:18px;">Thanks for being in the room. This page holds the slides and every report behind the talk, so you can check any claim and go deeper. Report links open the publisher&rsquo;s own copy.</p>
      <div class="btn-row" style="margin-top:30px;">
        {slides_btn}
        <a class="tw-btn tw-btn--ghost tw-btn--lg" href="{z}" download style="color:#fff;border-color:rgba(255,255,255,.5);">Everything (ZIP)</a>
      </div>
    </div>
  </div>

  <section style="background:var(--bg);padding:72px 28px 24px;">
    <div class="wrap" style="max-width:1100px;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:28px;align-items:start;" data-hrds-grid>
      <div>
        {eb2}
        <h2 class="h2-display" style="margin:10px 0 14px;">What you leave with</h2>
        <ol style="margin:0;padding-left:22px;display:grid;gap:12px;color:var(--text-body);line-height:1.55;font-size:1.02rem;">
          <li><strong style="color:#000;">A working definition of discernment</strong> and four durable human capacities: judgment, foresight, ethics and adaptability.</li>
          <li><strong style="color:#000;">Why experts offload and new hires outsource,</strong> and which entry-level work to protect because it builds judgment.</li>
          <li><strong style="color:#000;">A simple hire, develop and measure plan</strong> for human capacity.</li>
        </ol>
      </div>
      <div style="display:grid;gap:18px;">{slides_card}</div>
    </div>
  </section>

  <section id="reports" style="background:var(--bg);padding:48px 28px 24px;scroll-margin-top:90px;">
    <div class="wrap" style="max-width:1100px;">
      {eb3}
      <h2 class="h2-display" style="margin:10px 0 6px;">Reports cited in the talk</h2>
      <p style="margin:0 0 10px;color:var(--text-body);max-width:62ch;line-height:1.55;">In the order they appear. Each link goes to the publisher.</p>
      <ul style="list-style:none;margin:0;padding:0;border-bottom:1px solid rgba(10,10,10,.12);">{cited}</ul>
    </div>
  </section>

  <section style="background:var(--bg);padding:48px 28px 24px;">
    <div class="wrap" style="max-width:1100px;">
      {eb4}
      <h2 class="h2-display" style="margin:10px 0 6px;">Further reading</h2>
      <p style="margin:0 0 10px;color:var(--text-body);max-width:62ch;line-height:1.55;">The wider research the talk draws on. Free from each publisher.</p>
      <ul style="list-style:none;margin:0;padding:0;border-bottom:1px solid rgba(10,10,10,.12);">{further}</ul>
      <h3 style="font-family:var(--font-display);font-weight:800;font-size:20px;margin:36px 0 6px;letter-spacing:-.01em;">Also used in preparation</h3>
      <ul style="list-style:none;margin:0;padding:0;border-bottom:1px solid rgba(10,10,10,.12);">{prep}</ul>
    </div>
  </section>

  <section id="speaker" style="background:var(--bg);padding:48px 28px 80px;scroll-margin-top:90px;">
    <div class="wrap" style="max-width:1100px;display:grid;grid-template-columns:auto minmax(0,1fr);gap:28px;align-items:center;" data-hrds-bio>
      <img src="/speaking/hrds/jeremy-treadwell.jpg" alt="Jeremy Treadwell" width="180" height="180" style="width:180px;height:180px;border-radius:50%;object-fit:cover;object-position:50% 20%;border:4px solid var(--tw-yellow);">
      <div>
        {eb5}
        <h2 class="h2-display" style="margin:10px 0 12px;">Jeremy Treadwell</h2>
        <p style="margin:0 0 12px;color:var(--text-body);line-height:1.6;max-width:68ch;">Jeremy works at the intersection of the future of work and human capacity. He is the founder of Treadwell Agency, a workforce preparedness and transformation firm focused on human capacity for 2040 and beyond, a Lecturer of Management in Bowie State University&rsquo;s College of Business, where he built and teaches a graduate course in enterprise AI strategy, and Co-Founder and COO of Simcia Security.</p>
        <p style="margin:0 0 18px;color:var(--text-body);line-height:1.6;max-width:68ch;">As an Executive PhD student at Virginia Tech&rsquo;s Pamplin College of Business, he researches how leaders know, decide and act when AI answers everything. He is a certified foresight practitioner through the Institute for the Future, an ISACA Journal author, and has keynoted for SANS, ISACA and the Cybersecurity Summit of Minnesota.</p>
        <div class="btn-row">
          <a class="tw-btn tw-btn--primary" href="{speak}">Book Jeremy to speak {a}</a>
          <a class="tw-btn tw-btn--outline" href="https://www.linkedin.com/in/jeremytreadwell" target="_blank" rel="noopener">Connect on LinkedIn</a>
        </div>
      </div>
    </div>
  </section>

  <section style="background:var(--tw-neutral-50);padding:72px 28px 80px;">
    <div class="wrap" style="max-width:1100px;">
      {eb6}
      <h2 class="h2-display" style="margin:10px 0 12px;">How Treadwell helps</h2>
      <p style="margin:0 0 26px;color:var(--text-body);max-width:66ch;line-height:1.6;">Treadwell Agency is a human capability and workforce transformation firm. We solve for the human factor: we start from your outcomes, not the tools, and build the capacity of your people faster than technology adds complexity. That includes HR leadership discussions around job design for the hybrid workforce: which work stays human, which moves to machines, and how judgment keeps getting built.</p>
      <p style="font-family:var(--font-display);font-weight:900;letter-spacing:-.02em;line-height:1.05;font-size:clamp(1.3rem,2.6vw,2rem);margin:0 0 30px;max-width:22ch;">Rungs are fixed. Rails are laid. <span style="color:var(--tw-blue);">The workforce that wins is ready, resilient and reconfigurable.</span></p>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:22px;">
        <a class="tw-card tw-card--interactive" href="/ai-readiness/" style="text-decoration:none;color:inherit;display:flex;flex-direction:column;gap:8px;"><span class="icon-chip-blue">{h1}</span><h3 style="font-family:var(--font-display);font-weight:800;font-size:20px;margin:0;">AI Readiness</h3><p style="margin:0;color:var(--text-body);">From experimentation to operating model. The AI Readiness Canvas and See. Solve. Scale., as an advisory relationship, a focused engagement or an enterprise program.</p></a>
        <a class="tw-card tw-card--interactive" href="/workshops/" style="text-decoration:none;color:inherit;display:flex;flex-direction:column;gap:8px;"><span class="icon-chip-blue">{h2}</span><h3 style="font-family:var(--font-display);font-weight:800;font-size:20px;margin:0;">Workshops and training</h3><p style="margin:0;color:var(--text-body);">Live, human-first sessions for leadership teams and whole workforces: AI for Business Growth, Prompt School, and discernment-based hiring and review practice built from The Modular Workforce.</p></a>
        <a class="tw-card tw-card--interactive" href="{speak}" style="text-decoration:none;color:inherit;display:flex;flex-direction:column;gap:8px;"><span class="icon-chip-blue">{h3}</span><h3 style="font-family:var(--font-display);font-weight:800;font-size:20px;margin:0;">Job design for the hybrid workforce</h3><p style="margin:0;color:var(--text-body);">Facilitated HR leadership sessions and readiness briefings on which roles change, which entry-level work to protect, and how to measure decision quality. Start the conversation.</p></a>
      </div>
    </div>
  </section>
  {newsletter}
  <style>
    @media (max-width: 820px) {{
      [data-hrds-grid], [data-hrds-bio] {{ grid-template-columns: 1fr !important; }}
      [data-hrds-bio] img {{ width:140px !important; height:140px !important; }}
    }}
    @media (max-width: 560px) {{
      [data-slides-card] {{ grid-template-columns: 1fr !important; }}
      [data-slides-card] .tw-btn {{ white-space: normal; }}
      .band .btn-row .tw-btn {{ white-space: normal; }}
      [data-src-row] {{ grid-template-columns: 1fr !important; }}
      [data-src-row] .tw-btn {{ justify-self:start; }}
    }}
  </style>
</div>""".format(
        eb=eyebrow("Featured session &middot; Resource pack", "var(--tw-yellow)"),
        eb2=eyebrow("Takeaways"), eb3=eyebrow("Sources"), eb4=eyebrow("Go deeper"), eb5=eyebrow("About the speaker"), eb6=eyebrow("Next step"),
        h1=svg("target", 24), h2=svg("grad", 24), h3=svg("users", 24),
        slides_btn=slides_btn, slides_card=slides_card, z=HRDS_PACK_ZIP,
        cited=cited, further=further, prep=prep, speak=speak_mailto, a=svg("arrow", 16, 2.5),
        newsletter=newsletter_band("treadwellagency.com/speaking/hrds", "organization", "Take it with you",
            "Think alongside us.",
            "Optional. The Workforce Readiness letter: what AI is doing to work, and how to build the human capacity your organization will need. Occasional, never noisy. The pack above is yours either way."),
    )


# ---------------------------------------------------------------- SERVICES
def services_body():
    cards = "".join([
        detail_card("grad", "Workforce Readiness",
            "Preparing employees and organizations for the future of work through practical AI capability development &mdash; hands-on, role-relevant, and measurable.",
            ["Practical, hands-on workshops", "Executive &amp; leadership readiness", "Role-based capability paths", "Behavior-based culture change"],
            "A workforce that can put AI to work responsibly."),
        detail_card("workflow", "Organizational Transformation",
            "Helping organizations move from AI experimentation to enterprise-wide adoption &mdash; with governance, modernization, and human-centered change that actually sticks.",
            ["AI governance &amp; risk implementation", "Process &amp; technology modernization", "Human-centered change adoption", "Digital-maturity roadmapping"],
            "AI becomes part of how the organization operates."),
        detail_card("brain", "AI Strategy",
            "Helping leaders understand where AI creates value &mdash; and how to implement it responsibly. We prioritize the smallest meaningful wins before the big bets.",
            ["Value mapping &amp; use-case triage", "AI Readiness Canvas facilitation", "Responsible-AI guardrails", "Prioritized, phased roadmap"],
            "A clear, responsible path from pilot to value."),
    ])
    return """<div>
  <div class="band" style="background:var(--tw-grad-blue);padding:96px 28px 84px;overflow:hidden;">
    <img class="motif" src="/assets/elements/White-Donut.png" alt="" aria-hidden="true" style="right:-80px;top:-40px;width:480px;opacity:.5;">
    <div class="wrap">
      {eb}
      <h1 class="hero-h1" style="font-size:clamp(2.4rem,5.5vw,4.5rem);line-height:.95;color:#fff;max-width:16ch;">Outcomes first, tools second</h1>
      <p class="lead" style="color:rgba(255,255,255,.82);max-width:54ch;margin-top:22px;">Three practices, one throughline: closing the gap between how fast AI is changing work and how fast your people can adapt.</p>
    </div>
  </div>
  <section style="background:var(--bg);padding:88px 28px;">
    <div class="wrap" style="max-width:1100px;display:grid;gap:22px;">
      {cards}
    </div>
  </section>
  {cta}
</div>""".format(
        eb=eyebrow("What we deliver", "var(--tw-yellow)"),
        cards=cards,
        cta=cta_strip("See where AI creates value for you", "", "Explore AI Readiness", "/ai-readiness/", "accent"),
    )


# ---------------------------------------------------------------- TRAINING
def training_body():
    wioa_tag = '<span class="tw-tag tw-tag--blue tw-tag--soft">WIOA</span>'
    cards = "".join([
        detail_card("grad", "Corporate Courses &amp; Workforce Development",
            "Practical, role-based courses that build durable capability across your organization &mdash; from frontline teams to executive leadership. Instructor-led or self-paced.",
            ["AI &amp; digital-fluency curriculum", "Role-based learning paths", "Instructor-led &amp; self-paced formats", "Measurable skill growth"],
            "A future-proof workforce."),
        detail_card("users", "State Workforce Training Program",
            "Delivered under the Workforce Innovation &amp; Opportunity Act (WIOA), we help employers build talent pipelines through funded, credential-aligned training &mdash; connecting your open roles to job-ready talent.",
            ["WIOA-aligned, fundable programs", "Credential &amp; certification pathways", "Employer&ndash;talent pipeline partnerships", "Onboarding &amp; upskilling at scale"],
            "New talent, trained and job-ready.", tag_html=wioa_tag),
        detail_card("shield", "Annual Cybersecurity Training",
            "Behavior-based security awareness and compliance training that keeps your entire organization current &mdash; every year &mdash; and your records audit-ready.",
            ["Annual awareness &amp; compliance curriculum", "Phishing &amp; social-engineering readiness", "Role-specific security modules", "Completion tracking &amp; reporting"],
            "A security-aware culture, audit-ready."),
    ])
    return """<div>
  <div class="band" style="background:var(--tw-grad-charcoal);padding:96px 28px 84px;overflow:hidden;">
    <img class="motif" src="/assets/elements/Yellow-Circle.png" alt="" aria-hidden="true" style="right:-70px;bottom:-70px;width:540px;opacity:.5;">
    <div class="wrap">
      {eb}
      <h1 class="hero-h1" style="font-size:clamp(2.4rem,5.5vw,4.5rem);line-height:.95;color:#fff;max-width:17ch;">Training that keeps your workforce ready</h1>
      <p class="lead" style="color:rgba(255,255,255,.82);max-width:56ch;margin-top:22px;">Practical, credential-aligned programs for corporations &mdash; building the skills your teams need for the future of work, from AI fluency to security.</p>
      <div class="tag-row" style="margin-top:30px;">
        <span class="tw-tag tw-tag--yellow tw-tag--solid">Corporate Courses</span>
        <span class="tw-tag tw-tag--blue tw-tag--solid">WIOA Workforce Program</span>
        <span class="tw-tag tw-tag--red tw-tag--solid">Cybersecurity Training</span>
      </div>
    </div>
  </div>
  <section style="background:var(--bg);padding:88px 28px;">
    <div class="wrap" style="max-width:1100px;display:grid;gap:22px;">
      {cards}
    </div>
  </section>
  {cta}
</div>""".format(
        eb=eyebrow("Courses &amp; Training", "var(--tw-yellow)"),
        cards=cards,
        cta=cta_strip(
            "Build a training plan for your team",
            "Programs are tailored to your organization's size, roles, and objectives &mdash; including WIOA funding eligibility. Let's scope it together.",
            "Book a consultation", CTA_MAILTO, "accent"),
    )


# ---------------------------------------------------------------- WORKSHOPS
def workshops_body():
    edu_tag = '<span class="tw-tag tw-tag--yellow tw-tag--soft">Education</span>'
    biz_tag = '<span class="tw-tag tw-tag--blue tw-tag--soft">Business</span>'
    cards = "".join([
        detail_card("grad", "Prompt School",
            "A hands-on workshop that teaches people to think <em>with</em> AI, not just type at it &mdash; practical, responsible prompting for classrooms, small businesses, and teams. Two workshops: <strong>Prompt School 1.0, Learn to prompt</strong> and <strong>Prompt School 2.0, Build an agent</strong>. <a href='https://joinpromptschool.com' style='color:var(--tw-blue);font-weight:700;'>joinpromptschool.com &rarr;</a>",
            ["For schools, small businesses &amp; teams", "1.0 Learn to prompt &middot; 2.0 Build an agent", "Three hours, on site or online", "Hands-on, leave with a working agent"],
            "Learners who think clearly with AI.", tag_html=edu_tag),
        detail_card("route", "AI for Business Growth",
            "A working session that turns AI from hype into measurable growth &mdash; helping teams find where AI actually moves the business and put it to work. Tailored for organizations and the groups that convene them.",
            ["For companies, industry groups &amp; associations", "AI applied to real business outcomes", "Leadership &amp; team workshops", "From experimentation to results"],
            "A team that grows the business with AI.", tag_html=biz_tag),
    ])
    return """<div>
  <div class="band" style="background:var(--tw-grad-charcoal);padding:96px 28px 84px;overflow:hidden;">
    <img class="motif" src="/assets/elements/White-Donut.png" alt="" aria-hidden="true" style="right:-70px;bottom:-70px;width:540px;opacity:.45;">
    <div class="wrap">
      {eb}
      <h1 class="hero-h1" style="font-size:clamp(2.4rem,5.5vw,4.5rem);line-height:.95;color:#fff;max-width:18ch;">Workshops that turn AI curiosity into capability</h1>
      <p class="lead" style="color:rgba(255,255,255,.82);max-width:56ch;margin-top:22px;">Live, human-first workshops that meet people where they are &mdash; from classrooms to boardrooms &mdash; and leave them able to use AI with confidence and judgment.</p>
      <div class="tag-row" style="margin-top:30px;">
      </div>
    </div>
  </div>
  <section style="background:var(--bg);padding:88px 28px;">
    <div class="wrap" style="max-width:1100px;display:grid;gap:22px;">
      {cards}
    </div>
  </section>
  {cta}
</div>""".format(
        eb=eyebrow("Live Workshops", "var(--tw-yellow)"),
        cards=cards,
        cta=cta_strip(
            "Bring a workshop to your people",
            "Every workshop is shaped to your audience, size, and goals &mdash; on-site or virtual. Tell us who's in the room and we'll tailor it.",
            "Book a consultation", CTA_MAILTO, "accent"),
    )


# ---------------------------------------------------------------- AI READINESS
def readiness_body():
    method = [
        ("eye", "STEP 1", "See", "Start with the business outcome. Name the bottleneck clearly and measure the drag."),
        ("wrench", "STEP 2", "Solve", "Match the pain point with the right capability. Choose the smallest meaningful win."),
        ("trending", "STEP 3", "Scale", "Turn the solution into a repeatable system. Build it once, reuse it everywhere."),
    ]
    method_cards = "".join(
        """<div style="background:rgba(255,255,255,.06);border:1.5px solid rgba(255,255,255,.16);border-radius:14px;padding:28px;">
        <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:14px;">
          <span style="color:var(--tw-yellow);">{icon}</span>
          <span style="font-family:var(--font-mono);font-weight:700;color:rgba(255,255,255,.5);font-size:13px;letter-spacing:.14em;">{step}</span>
        </div>
        <div style="font-family:var(--font-display);font-weight:900;font-size:32px;color:#fff;margin:0 0 12px;">{n}<span style="color:var(--tw-yellow);">.</span></div>
        <p style="color:rgba(255,255,255,.82);margin:0;line-height:1.55;">{d}</p>
      </div>""".format(icon=svg(ic, 22), step=step, n=n, d=d)
        for ic, step, n, d in method
    )

    modalities = [
        ("message", "Light touch", "AI Advisor", "Expert guidance, on demand &mdash; for organizations that need a trusted sounding board from time to time.", "Fast decisions without long-term commitments."),
        ("route", "Focused", "AI Consultant", "A personalized engagement where a senior Treadwell advisor works directly with your leaders to develop an AI strategy using the AI Readiness Canvas.", "A prioritized roadmap tailored to your organization."),
        ("users", "Team", "AI Readiness Workshop", "A facilitated leadership workshop where your team completes the AI Readiness Canvas together.", "Leadership alignment and an actionable organizational AI roadmap."),
        ("building", "Enterprise", "AI Readiness Engagement", "A comprehensive transformation engagement where Treadwell embeds alongside leadership to operationalize AI across teams.", "AI readiness becomes part of your operating model."),
    ]
    modality_cards = "".join(
        """<article class="tw-card tw-card--plain">
      <div style="display:flex;flex-direction:column;gap:14px;height:100%;">
        <div style="display:flex;align-items:center;justify-content:space-between;">
          <span class="icon-chip-wash-sm">{icon}</span>
          <span class="tw-tag tw-tag--neutral tw-tag--soft">{tag}</span>
        </div>
        <h3 style="font-family:var(--font-display);font-weight:800;font-size:21px;margin:2px 0 0;letter-spacing:-.01em;">{t}</h3>
        <p style="margin:0;color:var(--text-body);line-height:1.55;font-size:15px;flex:1;">{d}</p>
        <div style="border-top:1.5px solid var(--border);padding-top:12px;margin-top:2px;">
          <div style="font-family:var(--font-mono);font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--text-muted);margin-bottom:5px;">Outcome</div>
          <div style="font-weight:600;font-size:14px;line-height:1.45;color:var(--text-strong);">{outcome}</div>
        </div>
        <a class="tw-btn tw-btn--primary tw-btn--sm tw-btn--block" href="{mail}">Email us to start</a>
      </div>
    </article>""".format(
            icon=svg(ic, 22), tag=tag, t=t, d=d, outcome=outcome,
            mail=mailto(t + " — Treadwell Agency"))
        for ic, tag, t, outcome, d in [
            (m[0], m[1], m[2], m[4], m[3]) for m in modalities
        ]
    )

    return """<div>
  <div class="band" style="overflow:hidden;background:var(--tw-grad-yellow);">
    <img class="motif" src="/assets/elements/White-Circle.png" alt="" aria-hidden="true" style="right:-60px;top:-40px;width:560px;opacity:.6;">
    <div class="wrap" style="padding:96px 28px 84px;">
      {eb}
      <h1 class="hero-h1" style="font-size:clamp(2.4rem,5.5vw,4.5rem);line-height:.95;color:var(--tw-black);max-width:16ch;">From experimentation to operating model</h1>
      <p class="lead" style="color:rgba(10,10,10,.78);max-width:56ch;margin-top:22px;font-weight:500;">Four ways to engage &mdash; from a light-touch advisor to full organizational transformation. Every path centers on the AI Readiness Canvas.</p>
    </div>
  </div>

  <section class="band" style="background:var(--tw-grad-blue);padding:92px 28px;overflow:hidden;">
    <img class="motif" src="/assets/elements/White-Track.png" alt="" aria-hidden="true" style="right:-140px;top:-80px;width:620px;opacity:.5;">
    <div class="wrap">
      {eb_method}
      <h2 class="h2-display" style="font-size:clamp(2.2rem,5vw,4rem);margin:14px 0 12px;color:#fff;">See<span style="color:var(--tw-yellow);">.</span> Solve<span style="color:var(--tw-yellow);">.</span> Scale<span style="color:var(--tw-yellow);">.</span><sup style="font-size:.4em;vertical-align:super;">&trade;</sup></h2>
      <p class="lead" style="color:rgba(255,255,255,.82);max-width:52ch;margin:0 0 46px;">Impact begins with the next step, not the entire roadmap. A repeatable loop for putting AI to work.</p>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px;">
        {method_cards}
      </div>
    </div>
  </section>

  <section class="band" style="background:var(--tw-grad-charcoal);padding:92px 28px;overflow:hidden;">
    <img class="motif" src="/assets/elements/Yellow-Waves.png" alt="" aria-hidden="true" style="left:-160px;bottom:-120px;width:640px;opacity:.14;">
    <div class="wrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:56px;align-items:center;">
      <div>
        {eb_dir}
        <h2 class="h2-display" style="font-size:clamp(2rem,4.4vw,3.4rem);line-height:1;color:#fff;margin:14px 0 16px;">Where does impact live?</h2>
        <p class="lead" style="color:rgba(255,255,255,.82);line-height:1.6;margin:0 0 30px;max-width:46ch;">The AI Readiness Canvas<sup style="font-size:.5em;vertical-align:super;">&trade;</sup> maps your organization onto a single page &mdash; from preferred future to first move &mdash; so you can see exactly where AI creates leverage next.</p>
        <div class="btn-row">
          <a class="tw-btn tw-btn--signal tw-btn--lg" href="/assets/canvas/AI-Readiness-Canvas.pdf" download>Download the canvas {dl}</a>
          <a class="tw-btn tw-btn--inverse tw-btn--lg" href="{cta}">Or, we'll walk you through it</a>
        </div>
        <p style="font-family:var(--font-mono);font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:rgba(255,255,255,.5);margin:20px 0 0;">Free &middot; One page &middot; No email required</p>
      </div>
      <a href="/assets/canvas/AI-Readiness-Canvas.pdf" download style="display:block;border-radius:8px;overflow:hidden;box-shadow:12px 12px 0 var(--tw-blue);border:1px solid rgba(255,255,255,.14);">
        <img src="/assets/canvas-preview.png" alt="AI Readiness Canvas &mdash; a one-page AI strategy framework" style="display:block;width:100%;height:auto;">
      </a>
    </div>
  </section>

  <section style="background:var(--bg);padding:92px 28px;">
    <div class="wrap">
      {eb_ways}
      <h2 class="h2-display" style="font-size:clamp(2rem,4vw,3.25rem);margin:14px 0 12px;max-width:20ch;">Four ways to work with us</h2>
      <p class="lead" style="color:var(--text-body);line-height:1.55;max-width:52ch;margin:0 0 46px;">From a light-touch advisor to full organizational transformation. Recommendations are customized to your size, objectives, and outcomes.</p>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:22px;">
        {modality_cards}
      </div>
    </div>
  </section>
</div>""".format(
        eb=eyebrow("AI Readiness"),
        eb_method=eyebrow("Our methodology", "var(--tw-yellow)"),
        eb_dir=eyebrow("The direction", "var(--tw-yellow)"),
        eb_ways=eyebrow("Ways to engage"),
        method_cards=method_cards,
        modality_cards=modality_cards,
        dl=svg("download", 18, 2.5),
        cta=CTA_MAILTO,
    )


# ---------------------------------------------------------------- APPROACH
def approach_body():
    principles = [
        ("users", "People before tools", "The question isn't “what can AI do?” &mdash; it's “what do your people need to do better?” We start there."),
        ("sparkle", "Augment, don't replace", "AI should take the drag off your team and hand back time for judgment, relationships, and creativity."),
        ("target", "Outcomes before AI", "We anchor every engagement to a business result &mdash; not a tool rollout. The tech serves the outcome."),
        ("zap", "The smallest meaningful win", "Momentum beats master plans. We find a fast, real win, prove it, then scale what works."),
    ]
    principle_cards = "".join(
        """<div style="border:1.5px solid var(--border);border-radius:14px;padding:28px;display:flex;flex-direction:column;gap:12px;">
        <span class="icon-chip-wash-sm">{icon}</span>
        <h3 style="font-family:var(--font-display);font-weight:800;font-size:19px;margin:0;letter-spacing:-.01em;">{t}</h3>
        <p style="margin:0;color:var(--text-body);line-height:1.55;font-size:15px;">{d}</p>
      </div>""".format(icon=svg(ic, 24), t=t, d=d)
        for ic, t, d in principles
    )

    pov = [
        ("Decide what stays human", "Draw the line between what AI assists and what people own."),
        ("Lead through change", "Build the trust and clarity teams need to adopt, not resist."),
        ("Grow judgment, not just skills", "Capability is knowing when &mdash; and when not &mdash; to use the tool."),
    ]
    pov_cols = "".join(
        """<div style="border-top:2px solid var(--tw-yellow);padding-top:16px;">
        <div style="font-family:var(--font-display);font-weight:800;font-size:18px;color:#fff;letter-spacing:-.01em;margin-bottom:6px;">{t}</div>
        <p style="margin:0;color:rgba(255,255,255,.72);font-size:14px;line-height:1.55;">{d}</p>
      </div>""".format(t=t, d=d)
        for t, d in pov
    )

    ladder = [
        ("01", "Data", "Own your raw signal &mdash; the facts your organization already generates."),
        ("02", "Information", "Organize data into context you can read at a glance."),
        ("03", "Knowledge", "Connect information into patterns your teams can act on."),
        ("04", "Wisdom", "Act on intelligence &mdash; decisions that compound over time."),
    ]
    ladder_cards = "".join(
        """<div style="border:1.5px solid var(--border);border-radius:12px;padding:24px;">
        <div style="font-family:var(--font-mono);font-weight:700;font-size:13px;color:var(--tw-red);letter-spacing:.1em;">{n}</div>
        <div style="font-family:var(--font-display);font-weight:800;font-size:22px;margin:8px 0 6px;letter-spacing:-.01em;">{t}</div>
        <p style="margin:0;color:var(--text-body);font-size:14px;line-height:1.5;">{d}</p>
      </div>""".format(n=n, t=t, d=d)
        for n, t, d in ladder
    )

    return """<div>
  <div class="band" style="overflow:hidden;background:var(--tw-grad-yellow);">
    <img class="motif" src="/assets/elements/White-Donut.png" alt="" aria-hidden="true" style="right:-60px;top:-40px;width:600px;opacity:.55;">
    <div class="wrap" style="padding:106px 28px 104px;">
      {eb}
      <h1 class="hero-h1" style="font-size:clamp(2.6rem,6vw,5.2rem);line-height:.92;margin:20px 0 0;color:var(--tw-black);max-width:16ch;">Human-first <span style="color:var(--tw-red);">digital</span> transformation</h1>
      <p class="lead" style="color:rgba(10,10,10,.78);max-width:52ch;margin:26px 0 0;font-weight:500;">We don't drop new tools on your teams and hope. We build human capacity first &mdash; so technology amplifies your people instead of leaving them behind.</p>
    </div>
  </div>

  <section class="band" style="background:var(--tw-grad-charcoal);padding:96px 28px;overflow:hidden;">
    <img class="motif" src="/assets/elements/Red-Fractal.png" alt="" aria-hidden="true" style="right:-120px;top:-60px;width:680px;opacity:.5;">
    <div class="wrap" style="max-width:1100px;">
      {eb_gap}
      <h2 class="h2-display" style="font-size:clamp(1.9rem,4vw,3.1rem);line-height:1.02;color:#fff;margin:14px 0 44px;max-width:24ch;">Increase human capability <span style="color:var(--tw-yellow);">faster</span> than technology increases complexity.</h2>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px;align-items:stretch;">
        <div style="background:rgba(255,255,255,.05);border:1.5px solid rgba(255,44,12,.4);border-radius:14px;padding:30px;">
          <div style="font-family:var(--font-mono);font-weight:700;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--tw-red);margin-bottom:14px;">The pressure</div>
          <div style="font-family:var(--font-display);font-weight:800;font-size:26px;letter-spacing:-.01em;color:#fff;margin-bottom:12px;">Complexity keeps rising</div>
          <p style="margin:0;color:rgba(255,255,255,.72);line-height:1.6;">New tools, new risks, new expectations &mdash; technology adds complexity faster than most organizations can absorb it.</p>
        </div>
        <div style="background:var(--tw-yellow);border-radius:14px;padding:30px;box-shadow:8px 8px 0 var(--tw-blue);">
          <div style="font-family:var(--font-mono);font-weight:700;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:rgba(10,10,10,.6);margin-bottom:14px;">Our answer</div>
          <div style="font-family:var(--font-display);font-weight:900;font-size:26px;letter-spacing:-.01em;color:var(--tw-black);margin-bottom:12px;">Capability rises faster</div>
          <p style="margin:0;color:rgba(10,10,10,.8);line-height:1.6;font-weight:500;">We grow the human capacity to meet it &mdash; skills, judgment, and confidence &mdash; so your people stay ahead of the curve, not behind it.</p>
        </div>
      </div>
    </div>
  </section>

  <section style="background:var(--bg);padding:96px 28px;">
    <div class="wrap">
      {eb_work}
      <h2 class="h2-display" style="font-size:clamp(2rem,4vw,3.25rem);margin:14px 0 46px;max-width:20ch;">Human-first, at every step</h2>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:20px;">
        {principle_cards}
      </div>
    </div>
  </section>

  <section class="band" style="background:var(--tw-grad-blue);padding:96px 28px;overflow:hidden;">
    <img class="motif" src="/assets/elements/White-Circle.png" alt="" aria-hidden="true" style="right:-90px;bottom:-70px;width:460px;opacity:.5;">
    <div class="wrap" style="max-width:1000px;">
      {eb_pov}
      <h2 class="h2-display" style="font-size:clamp(2rem,4.4vw,3.4rem);line-height:1;color:#fff;margin:14px 0 20px;max-width:18ch;">Management in the age of AI</h2>
      <p class="lead" style="color:rgba(255,255,255,.85);line-height:1.65;margin:0 0 34px;max-width:62ch;">AI doesn't manage people &mdash; leaders do. Management in the age of AI is less about the tools and more about the questions: which decisions stay human, where judgment matters most, and how teams build trust while everything around them changes. That's the work we help leaders do.</p>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px;">
        {pov_cols}
      </div>
    </div>
  </section>

  <section style="background:var(--bg);padding:96px 28px;">
    <div class="wrap" style="max-width:1100px;">
      {eb_ladder}
      <h2 class="h2-display" style="font-size:clamp(1.8rem,3.6vw,2.75rem);margin:14px 0 40px;max-width:22ch;">Own data. Organize insight. Act on intelligence.</h2>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px;">
        {ladder_cards}
      </div>
    </div>
  </section>

  {belief}
</div>""".format(
        eb=eyebrow("Our approach"),
        eb_gap=eyebrow("The gap we close", "var(--tw-yellow)"),
        eb_work=eyebrow("How we work"),
        eb_pov=eyebrow("Point of view", "var(--tw-yellow)"),
        eb_ladder=eyebrow("How capability compounds"),
        principle_cards=principle_cards,
        pov_cols=pov_cols,
        ladder_cards=ladder_cards,
        belief=belief_band(),
    )


# ---------------------------------------------------------------- ABOUT
def about_body():
    est_list = "".join(
        '<div style="display:flex;gap:10px;align-items:flex-start;font-weight:600;"><span style="color:var(--tw-red);">&#9656;</span>{t}</div>'.format(t=t)
        for t in ["Strategy &amp; digital maturity", "Technology transformation", "Security awareness", "Workforce development", "Based in Prince George&rsquo;s County, Maryland"]
    )
    return """<div>
  <div class="band" style="background:var(--tw-grad-blue);padding:96px 28px 84px;overflow:hidden;">
    <img class="motif" src="/assets/elements/White-Donut.png" alt="" aria-hidden="true" style="right:-60px;bottom:-60px;width:500px;opacity:.5;">
    <div class="wrap" style="max-width:1100px;">
      {eb}
      <h1 class="hero-h1" style="font-size:clamp(2.4rem,5.5vw,4.5rem);line-height:.95;color:#fff;max-width:18ch;">A human capability company</h1>
      <p class="lead" style="color:rgba(255,255,255,.82);max-width:58ch;margin-top:22px;line-height:1.6;">Treadwell exists to increase human capability faster than technology increases complexity &mdash; turning research into practical intelligence and measurable action.</p>
    </div>
  </div>

  <section style="background:var(--bg);padding:88px 28px;">
    <div class="wrap" style="max-width:1100px;display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:48px;align-items:start;">
      <div>
        {eb_story}
        <h2 class="h2-display" style="font-size:clamp(1.8rem,3.6vw,2.75rem);line-height:1.02;margin:14px 0 22px;max-width:20ch;">Fifteen years of turning change into capability</h2>
        <p class="lead" style="margin:0 0 18px;color:var(--text-body);line-height:1.65;">Founded in 2011, Treadwell Agency has been a focused leader in strategy, technology transformation, and security awareness &mdash; helping organizations meet each wave of change with confidence rather than fear.</p>
        <p style="margin:0;color:var(--text-body);line-height:1.65;">What began as a strategy and security practice has grown into a human-first transformation agency for the age of AI. Through every shift, one thing has stayed constant: technology moves fast, and the people who thrive are the ones with adaptive skills, ready and resilient for whatever comes next. Today we partner with corporations, institutions, and public agencies to prepare leaders, employees, and businesses for the future of work.</p>
      </div>
      <article class="tw-card tw-card--hard">
        <div style="font-family:var(--font-mono);font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--tw-blue);">Established</div>
        <div style="font-family:var(--font-display);font-weight:900;font-size:clamp(3.5rem,7vw,5rem);line-height:.9;letter-spacing:-.02em;margin:6px 0 20px;">2011</div>
        <div style="display:grid;gap:12px;">{est}</div>
      </article>
    </div>
  </section>

  {cta}
</div>""".format(
        eb=eyebrow("Who we are", "var(--tw-yellow)"),
        eb_story=eyebrow("Our story"),
        est=est_list,
        cta=cta_strip("Let's build your readiness", "", "Book a consultation", CTA_MAILTO, "accent"),
    )


# ---------------------------------------------------------------- 404
def not_found_body():
    return """<div>
  <div class="band" style="overflow:hidden;background:var(--tw-grad-yellow);">
    <div class="wrap" style="padding:120px 28px 128px;text-align:center;">
      <span class="tw-eyebrow" style="color:var(--tw-blue);justify-content:center;">Error 404</span>
      <h1 class="hero-h1" style="font-size:clamp(2.6rem,6vw,5rem);line-height:.95;color:var(--tw-black);margin:18px auto 0;max-width:16ch;">This page took a <span style="color:var(--tw-red);">detour</span></h1>
      <p class="lead" style="color:rgba(10,10,10,.78);max-width:48ch;margin:24px auto 34px;font-weight:500;">The page you're looking for isn't here &mdash; but your readiness journey can still start from the beginning.</p>
      <div class="btn-row" style="justify-content:center;">
        <a class="tw-btn tw-btn--primary tw-btn--lg" href="/">Back to home</a>
        <a class="tw-btn tw-btn--outline tw-btn--lg" href="/ai-readiness/">Explore AI Readiness</a>
      </div>
    </div>
  </div>
</div>"""


# ================================================================== build
PAGES = [
    ("index.html", "", "home",
     "Treadwell Agency — We solve for the human factor",
     "Workforce & organization transformation for the age of AI. Treadwell prepares leaders, employees, and businesses for the future of work — starting with your outcomes, not the tools.",
     home_body),
    ("individuals/index.html", "/individuals/", "individuals",
     "For individuals — Treadwell Agency",
     "Your career is evolving. So can you. Prompt School, Career Curiosity conversations, and the CareerReady waitlist: discover what you could become and build the capabilities to get there.",
     individuals_body),
    ("organizations/index.html", "/organizations/", "organizations",
     "For organizations — Treadwell Agency",
     "Ready your workforce for what comes next. AI readiness, workforce training, organizational transformation, and live workshops, starting from your business outcomes.",
     organizations_body),
    ("services/index.html", "/services/", "services",
     "Services — Treadwell Agency",
     "Outcomes first, tools second. Workforce readiness, organizational transformation, and AI strategy — closing the gap between how fast AI changes work and how fast your people adapt.",
     services_body),
    ("training/index.html", "/training/", "training",
     "Training — Treadwell Agency",
     "Practical, credential-aligned training for corporations: AI & digital-fluency courses, WIOA-funded workforce programs, and annual cybersecurity awareness training.",
     training_body),
    ("workshops/index.html", "/workshops/", "workshops",
     "Workshops — Treadwell Agency",
     "Live, human-first AI workshops: Prompt School for schools, universities & public institutions, and AI for Business Growth for companies, industry groups & associations.",
     workshops_body),
    ("ai-readiness/index.html", "/ai-readiness/", "readiness",
     "AI Readiness — Treadwell Agency",
     "From experimentation to operating model. The See. Solve. Scale. methodology and the free AI Readiness Canvas — four ways to work with us, from advisor to enterprise engagement.",
     readiness_body),
    ("approach/index.html", "/approach/", "approach",
     "Approach — Treadwell Agency",
     "Human-first digital transformation. We grow human capability faster than technology increases complexity — people before tools, augment don't replace, outcomes before AI.",
     approach_body),
    ("contact/index.html", "/contact/", "contact",
     "Contact — Treadwell Agency",
     "Tell us about the room. Keynotes, workshops, advisory, training, or a career question of your own. One address reaches a person.",
     contact_body),
    ("about/index.html", "/about/", "about",
     "About — Treadwell Agency",
     "A human capability company. Founded in 2011, Treadwell Agency is a human-first transformation agency for the age of AI, partnering with corporations, institutions, and public agencies.",
     about_body),
    ("speaking/hrds/index.html", "/speaking/hrds/", "",
     "The Human Advantage in the AI Era: slides and report pack — Treadwell Agency",
     "Slides, reports and sources from Jeremy Treadwell's featured session at the 2026 BSU Human Resource Development Symposium: discernment, durable human capacities, and a hire, develop and measure plan.",
     speaking_hrds_body),
    ("404.html", "/404.html", "",
     "Page not found — Treadwell Agency",
     "The page you're looking for could not be found.",
     not_found_body),
]


def main():
    for rel, canon, active, title, desc, body_fn in PAGES:
        out = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(out) or ROOT, exist_ok=True)
        html = page(active, title, desc, body_fn(), canon)
        with open(out, "w", encoding="utf-8") as f:
            f.write(html)
        print("wrote", rel)


if __name__ == "__main__":
    main()
