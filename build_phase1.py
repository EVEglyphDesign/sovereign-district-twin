#!/usr/bin/env python3
"""EVEglyphDesign canon PDF builder — two-pass page-count stamp."""
import hashlib, pathlib, datetime, re, sys
from weasyprint import HTML, CSS, default_url_fetcher

BASE = pathlib.Path("/home/user/workspace")
OUT = BASE / "sdt"
CONTENT = (OUT / "content_phase1.html").read_text()
KEY_ID = "EgD-KEY-2026-07"
TS = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
SHA = hashlib.sha256(CONTENT.encode()).hexdigest()
DOC = "EgD-SDT-002 r1"

CSS_TEXT = """
@font-face { font-family: Fraunces; src: url('file:///home/user/workspace/fonts/Fraunces.ttf'); font-weight: 100 900; }
@font-face { font-family: InterV; src: url('file:///home/user/workspace/fonts/Inter.ttf'); font-weight: 100 900; }
@font-face { font-family: InterV; src: url('file:///home/user/workspace/fonts/Inter-Italic.ttf'); font-style: italic; font-weight: 100 900; }

@page {
  size: Letter; margin: 20mm 19mm 27mm 19mm; background: #fdfaf4;
  @bottom-right { content: "Page " counter(page) " of __PAGES__"; font-family: InterV; font-size: 6.7pt; color: #6b665c;
                  vertical-align: top; padding-top: 4.5mm; }
}
html { background: #fdfaf4; }
body { font-family: InterV; font-size: 9.6pt; line-height: 1.55; color: #1a1a1a; background: #fdfaf4; margin: 0; }
h1 { font-family: Fraunces; font-weight: 600; font-size: 30pt; line-height: 1.08; margin: 0 0 6mm 0; color: #1a1a1a; }
h2 { font-family: Fraunces; font-weight: 600; font-size: 16pt; margin: 0 0 3mm 0; color: #1a1a1a;
     border-bottom: 1.6pt solid #e87722; padding-bottom: 2mm; }
h3 { font-family: Fraunces; font-weight: 600; font-size: 11.4pt; margin: 6mm 0 2mm 0; color: #1a1a1a; }
p { margin: 0 0 3mm 0; }
strong { font-weight: 650; }
section { break-before: page; }
section.cover { break-before: auto; }
h3.pb { break-before: page; margin-top: 0; }

.cover { padding-top: 6mm; }
.eyebrow { font-family: InterV; font-size: 8pt; letter-spacing: 0.16em; text-transform: uppercase;
           color: #e87722; font-weight: 620; margin-bottom: 7mm; }
.subtitle { font-family: Fraunces; font-size: 13pt; font-weight: 400; color: #6b665c; margin-bottom: 9mm;
            line-height: 1.35; }
.cover-meta { border-top: 1pt solid #e7e1d3; border-bottom: 1pt solid #e7e1d3; padding: 4mm 0; margin-bottom: 8mm; }
.cover-meta div { font-size: 9pt; margin-bottom: 1.6mm; }
.cover-meta div:last-child { margin-bottom: 0; }
.cover-meta span { display: inline-block; width: 34mm; color: #6b665c; font-size: 7.6pt;
                   letter-spacing: 0.05em; text-transform: uppercase; font-weight: 600; }
.cover-lede { font-family: Fraunces; font-size: 12pt; line-height: 1.5; color: #1a1a1a;
              background: #f7f2e7; border-left: 2.6pt solid #e87722; padding: 6mm 7mm; margin-top: 2mm; }

table { width: 100%; border-collapse: collapse; margin: 3mm 0 4mm 0; font-size: 8.5pt; }
th { text-align: left; font-family: InterV; font-weight: 640; font-size: 7.4pt; letter-spacing: 0.06em;
     text-transform: uppercase; color: #6b665c; border-bottom: 1pt solid #e87722; padding: 2mm 2.4mm; }
td { padding: 2.3mm 2.4mm; border-bottom: 0.6pt solid #e7e1d3; vertical-align: top; }
tr { break-inside: avoid; }
.bom td:nth-child(2), .bom td:nth-child(3), .bom td:nth-child(4) { text-align: right; white-space: nowrap; }
.bom th:nth-child(2), .bom th:nth-child(3), .bom th:nth-child(4) { text-align: right; }
.bom tr.total td { font-weight: 680; background: #f7f2e7; border-bottom: 1.4pt solid #e87722; }
.envelope td:last-child { text-align: right; white-space: nowrap; }
.envelope td:first-child { width: 72%; }
.arch td:first-child, .zones td:first-child { width: 22%; }
.chg td { width: 50%; }
.ask td { width: 50%; }

.callout { background: #f7f2e7; border-left: 2.6pt solid #e87722; padding: 4.5mm 5.5mm; margin: 4mm 0;
           font-size: 9.2pt; break-inside: avoid; }
.callout.warn { border-left-color: #1a1a1a; }
ul { margin: 0 0 3mm 0; padding-left: 5.5mm; }
li { margin-bottom: 1.8mm; }
a { color: #e87722; text-decoration: none; font-weight: 550; }
ul.sources { font-size: 8.6pt; }
ul.sources li { margin-bottom: 2.4mm; }

.wm { position: fixed; bottom: 30mm; left: -13.5mm; transform: rotate(-90deg); transform-origin: left bottom;
      font-family: Fraunces; font-size: 8pt; letter-spacing: 0.3em; text-transform: uppercase;
      color: #e7e1d3; font-weight: 600; }
.ft { position: fixed; left: 0; width: 74%; font-family: InterV; font-size: 6.2pt;
      color: #6b665c; letter-spacing: 0.02em; line-height: 1.5; }
.ft1 { bottom: -10mm; border-top: 0.6pt solid #e7e1d3; padding-top: 2mm; }
.ft2 { bottom: -14mm; }
.mark { position: fixed; bottom: -19mm; left: 0; width: 74%; font-family: Fraunces; font-style: italic;
        font-size: 7.6pt; color: #e87722; }
"""

SHELL = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"></head><body>
<div class="wm">EVEglyphDesign</div>
<div class="ft ft1">EVEglyphDesign &middot; __DOC__ &middot; Key __KEY__ &middot; &copy; 2026 EVEglyphDesign. All rights reserved. Controlled copy.</div>
<div class="ft ft2">SHA-256 __SHA__ &middot; __TS__</div>
<div class="mark">Pour le bien-&ecirc;tre du peuple</div>
__CONTENT__
</body></html>"""


def render(pages):
    css = CSS_TEXT.replace("__PAGES__", str(pages)).replace("__DOC__", DOC).replace("__KEY__", KEY_ID)
    html = (SHELL.replace("__CONTENT__", CONTENT).replace("__SHA__", SHA)
            .replace("__TS__", TS).replace("__DOC__", DOC).replace("__KEY__", KEY_ID))
    doc = HTML(string=html, base_url=str(BASE)).render(stylesheets=[CSS(string=css)])
    return doc


d = render(0)
n = len(d.pages)
d2 = render(n)
if len(d2.pages) != n:
    n = len(d2.pages)
    d2 = render(n)
target = OUT / "EVEglyphDesign_Sovereign_District_Twin_Phase1.pdf"
d2.write_pdf(str(target))
print("pages:", len(d2.pages), "stamped:", n)
print("sha256(content):", SHA)
print("ts:", TS)
print("file:", target, target.stat().st_size, "bytes")
