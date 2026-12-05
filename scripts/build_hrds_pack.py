#!/usr/bin/env python3
"""Build speaking/hrds/Treadwell_HRDS-2026_Resource-Pack.zip:
   the deck PDF (if exported) + a Report Pack PDF listing every source with its publisher link.
   Third-party PDFs are not re-hosted (rights)."""
import os, sys, subprocess, zipfile, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B

OUT_DIR = os.path.join(B.ROOT, "speaking", "hrds")
ZIP = os.path.join(OUT_DIR, "Treadwell_HRDS-2026_Resource-Pack.zip")
SLIDES = os.path.join(B.ROOT, B.HRDS_SLIDES_PDF.lstrip("/"))
BRIEF = os.path.join(B.ROOT, B.HRDS_BRIEF_PDF.lstrip("/"))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
TMP = os.environ.get("TMPDIR", "/tmp")

def rows(items, with_year):
    out = []
    for it in items:
        if with_year: pub, title, year, key, note = it
        else: pub, title, key, note = it; year = ""
        url = B.HRDS_LINKS[key]
        out.append('<li><div class="pub">%s%s</div><div class="t">%s</div><div class="n">%s</div><a href="%s">%s</a></li>' % (
            html.escape(pub), (" · " + year) if year else "", title, note, url, url))
    return "\n".join(out)

doc = """<!doctype html><html><head><meta charset="utf-8"><title>The Human Advantage in the AI Era: Report Pack</title>
<style>
@page{size:Letter;margin:.7in}
body{font-family:-apple-system,Helvetica,Arial,sans-serif;color:#0A0A0A;font-size:11.5px;line-height:1.45}
h1{font-size:26px;letter-spacing:-.02em;margin:0 0 4px;color:#271DCC;text-transform:uppercase}
.meta{font-weight:700;margin:0 0 6px}
p.intro{max-width:60ch;margin:0 0 18px}
h2{font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:#271DCC;border-top:3px solid #F4C500;padding-top:8px;margin:22px 0 8px}
ul{list-style:none;padding:0;margin:0}
li{padding:8px 0;border-bottom:1px solid #ddd;page-break-inside:avoid}
.pub{font-size:10px;letter-spacing:.08em;text-transform:uppercase;color:#271DCC;font-weight:700}
.t{font-weight:700;font-size:13px}
.n{color:#444}
a{color:#271DCC;word-break:break-all;font-size:10.5px}
.foot{margin-top:26px;color:#444;font-size:10px}
</style></head><body>
<h1>The Human Advantage in the AI Era</h1>
<p class="meta">Report Pack · 2026 BSU Human Resource Development Symposium · Saturday, December 5, 2026 · Jeremy Treadwell</p>
<p class="intro">Every report behind the talk, with a link to the publisher's own copy so you can check any claim and go deeper. The live version of this list, with the slides, is at treadwellagency.com/speaking/hrds.</p>
<h2>Reports cited in the talk</h2><ul>%s</ul>
<h2>Further reading</h2><ul>%s</ul>
<h2>Also used in preparation</h2><ul>%s</ul>
<p class="foot">Treadwell Agency · treadwellagency.com · hello@treadwellagency.com · We solve for the human factor.<br>Third-party reports stay with their publishers; this pack links to them rather than copying them.</p>
</body></html>""" % (rows(B.HRDS_CITED, True), rows(B.HRDS_FURTHER, False), rows(B.HRDS_PREP, False))

os.makedirs(OUT_DIR, exist_ok=True)
hp = os.path.join(TMP, "hrds-report-pack.html"); open(hp, "w").write(doc)
pdf = os.path.join(TMP, "Treadwell_HRDS-2026_Report-Pack.pdf")
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--print-to-pdf=" + pdf, "file://" + hp], check=True, capture_output=True)

readme = """The Human Advantage in the AI Era
2026 BSU Human Resource Development Symposium, December 5, 2026
Jeremy Treadwell, Treadwell Agency

Contents
- Treadwell_HRDS-2026_Report-Pack.pdf: every report cited, with publisher links
%s%s
Live page: https://treadwellagency.com/speaking/hrds
Newsletter (optional): same page, bottom of it.
""" % ("- " + os.path.basename(SLIDES) + ": the slides as presented\n" if os.path.exists(SLIDES) else "- Slides: posted on the live page after the session\n",
       "- " + os.path.basename(BRIEF) + ": The Modular Workforce, the four page HR brief\n" if os.path.exists(BRIEF) else "")

with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(pdf, "Treadwell_HRDS-2026_Report-Pack.pdf")
    z.writestr("README.txt", readme)
    if os.path.exists(SLIDES): z.write(SLIDES, os.path.basename(SLIDES))
    if os.path.exists(BRIEF): z.write(BRIEF, os.path.basename(BRIEF))
print("wrote", ZIP, os.path.getsize(ZIP), "bytes; slides:", os.path.exists(SLIDES), "brief:", os.path.exists(BRIEF))
