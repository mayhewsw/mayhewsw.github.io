#!/usr/bin/env python3
"""Landing page for the blue/red pair: a purple field (between the violin blue and the research red)
with the S mark, the name, and a choice of music or computer science. Hovering a choice tints the
field toward that side's colour.

usage: gen-landing.py OUT.html ASSET_PREFIX VIOLIN_HREF RESEARCH_HREF [OPTIONS_HREF]
OPTIONS_HREF adds the design-preview badge (preview only).
"""
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from eq13 import EQ, EQ_CSS

OUT, ASSETS, VIOLIN, RESEARCH = Path(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
OPTIONS = sys.argv[5] if len(sys.argv) > 5 else None

BLUE, RED = "#5f7d90", "#8f3b37"
PURPLE = "#6c5170"   # between the two: the blue's weight, the red's warmth
CREAM = "#f3efe4"

bach = (here / "svg" / "bach" / "hero.svg").read_text()

css = f"""
*{{box-sizing:border-box}} html,body{{margin:0;height:100%}}
body{{background:{PURPLE};color:{CREAM};font-family:"EB Garamond",Garamond,"Times New Roman",serif;transition:background-color .5s ease}}
body:has(.mus:hover),body:has(.mus:focus-visible){{background:{BLUE}}}
body:has(.cs:hover),body:has(.cs:focus-visible){{background:{RED}}}
@media (prefers-reduced-motion:reduce){{body{{transition:none}}}}
a{{color:inherit;text-decoration:none}}
.mk{{position:absolute;top:16px;left:24px;line-height:0;z-index:5}} .mk img{{width:58px;height:auto}}
.wrap{{display:grid;grid-template-columns:minmax(0,1fr) 38%;min-height:100vh}}
main{{min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:90px 20px 70px}}
.photo{{margin:0;position:relative}} .photo img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:42% 35%;display:block}}
h1{{font-weight:500;font-size:30px;letter-spacing:.42em;padding-left:.42em;margin:0 0 70px;text-align:center}}
.pick{{display:grid;grid-template-columns:1fr 1px 1fr;align-items:stretch;width:min(860px,100%)}}
.rule{{background:{CREAM};opacity:.35}}
.pick a{{display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:26px;padding:10px 26px 6px;text-align:center}}
.glyph{{height:130px;display:flex;align-items:center;justify-content:center;width:100%}}
.mus svg{{width:100%!important;max-width:380px;height:auto!important}}
.mus svg,.mus svg *{{fill:{CREAM};stroke:{CREAM};color:{CREAM}}}
{EQ_CSS}
.cs .eq{{font-size:clamp(20px,1.95vw,28px);padding-bottom:0}}
.lab{{font-size:17px;letter-spacing:.3em;padding-left:.3em;text-transform:uppercase;white-space:nowrap}}
.pick a:hover .lab,.pick a:focus-visible .lab{{text-decoration:underline;text-underline-offset:6px;text-decoration-thickness:1px}}
.pick a:focus-visible{{outline:1px solid {CREAM};outline-offset:6px}}
.badge{{position:fixed;right:14px;bottom:14px;background:#c9a96e;color:#1a1a1a;font:13px/1 system-ui,sans-serif;letter-spacing:.04em;padding:9px 12px}}
@media(max-width:1100px) and (min-width:701px){{.pick{{grid-template-columns:1fr;row-gap:34px;width:min(420px,100%)}} .rule{{height:1px;width:60%;justify-self:center}} .glyph{{height:auto}} .pick a{{gap:16px}} h1{{margin-bottom:48px}} .cs .eq{{font-size:26px}}}}
@media(max-width:700px){{.wrap{{grid-template-columns:1fr;grid-template-rows:auto auto}} .photo{{order:-1;height:40vh}} main{{min-height:0;padding:36px 20px 70px}}
 h1{{font-size:22px;margin-bottom:44px}} .pick{{grid-template-columns:1fr;row-gap:40px}} .rule{{height:1px;width:60%;justify-self:center}}
 .glyph{{height:auto}} .pick a{{padding:0 6px;gap:18px}} .lab{{font-size:15px}}}}
"""

body = f"""<a class="mk" href="#" title="Stephen Mayhew"><img src="{ASSETS}/mark-cream.png" alt="Stephen Mayhew"></a>
<div class="wrap">
<main>
<h1>STEPHEN MAYHEW</h1>
<nav class="pick" aria-label="Choose a side">
 <a class="mus" href="{VIOLIN}"><span class="glyph" aria-hidden="true">{bach}</span><span class="lab">Musician</span></a>
 <span class="rule" aria-hidden="true"></span>
 <a class="cs" href="{RESEARCH}"><span class="glyph" aria-hidden="true">{EQ.replace('role="math"', 'role="presentation"')}</span><span class="lab">Computer scientist</span></a>
</nav>
</main>
<figure class="photo"><img src="{ASSETS}/portrait-purple.jpg" alt="Stephen Mayhew"></figure>
</div>
{f'<a class="badge" href="{OPTIONS}">PREVIEW &middot; design options</a>' if OPTIONS else ""}"""

OUT.write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Stephen Mayhew</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,700;1,400&amp;family=Libertinus+Math&amp;display=swap">
<style>{css}</style>
</head>
<body>
{body}
</body>
</html>
""")
print("ok")
