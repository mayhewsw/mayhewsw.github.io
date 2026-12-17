#!/usr/bin/env python3
"""Main site: the classic split threshold. usage: home.py OUT_DIR ASSET_PREFIX MOTIF_SVG"""
import re, sys
from pathlib import Path

OUT, ASSETS, MOTIF = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]).read_text()
MOTIF = re.sub(r'style="[^"]*"', 'style="width:228px;height:auto;display:block"', MOTIF, count=1)

HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Stephen Mayhew</title>
<meta name="description" content="Stephen Mayhew: violinist, and computer scientist working on machine learning and language.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;1,300;1,400&amp;family=Tinos:wght@400;700&amp;family=Inter:wght@400;500&amp;display=swap">
<style>
*{{box-sizing:border-box}}
html,body{{margin:0;height:100%}}
body{{background:#0E0E0D;font-family:Inter,system-ui,sans-serif}}
a{{color:inherit;text-decoration:none}}
.door{{position:relative;display:flex;height:100vh;min-height:640px;overflow:hidden}}
.half{{position:relative;flex:1 1 0;display:block;overflow:hidden;transition:flex-grow .6s cubic-bezier(.2,.7,.2,1)}}
.door:has(.half:hover) .half:hover{{flex-grow:1.25}}
.half:focus-visible{{outline:2px solid #C9A46A;outline-offset:-6px}}
.violin{{background:#0E0E0D;color:#EDE8DF}}
.violin img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:40% 30%;filter:grayscale(1) contrast(1.15) brightness(.6);transition:transform 1.2s ease,filter .6s}}
.violin:hover img{{transform:scale(1.03);filter:grayscale(1) contrast(1.15) brightness(.7)}}
.violin .shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,14,13,.55) 0%,rgba(14,14,13,0) 35%,rgba(14,14,13,.88) 100%)}}
.cs{{background:#F3EFE7;color:#1B1A18}}
.copy{{position:absolute;left:72px;right:72px;bottom:88px;display:flex;flex-direction:column;gap:18px}}
.kicker{{font-size:12px;letter-spacing:.28em;text-transform:uppercase}}
.violin .kicker{{color:#C9A46A}} .cs .kicker{{color:#2C4A6B}}
.big{{font-family:"Cormorant Garamond",serif;font-weight:300;font-size:64px;line-height:1.02}}
.enter{{font-size:12px;letter-spacing:.26em;text-transform:uppercase;margin-top:14px;transition:letter-spacing .3s}}
.half:hover .enter{{letter-spacing:.34em}}
.hint{{font-size:13px;line-height:1.5;opacity:.72;max-width:360px}}
.motif{{opacity:.9}}
.motif svg,.motif svg *{{fill:#C9A46A;color:#C9A46A}}
.motif svg [stroke]{{stroke:#C9A46A}}
/* research half: a ghost of the paper's title block */
.ghost{{position:absolute;top:170px;left:72px;right:72px;font-family:Tinos,"Times New Roman",serif;color:#1B1A18;opacity:.5;transition:opacity .6s}}
.cs:hover .ghost{{opacity:.8}}
.ghost .t{{border-top:4px solid;border-bottom:1px solid;padding:16px 0 14px;text-align:center;font-weight:700;font-size:21px}}
.ghost .a{{text-align:center;margin-top:16px;font-size:14px;line-height:1.35}}
.ghost .ab{{text-align:center;font-weight:700;margin-top:22px;font-size:15px}}
.ghost .l{{height:7px;background:#1B1A18;opacity:.18;margin:9px 34px 0}}
.ghost .l.s{{margin-right:40%}}
.name{{position:absolute;top:56px;left:0;right:0;display:flex;justify-content:center;pointer-events:none}}
.name h1{{margin:0;font-family:"Cormorant Garamond",serif;font-weight:400;font-size:30px;letter-spacing:.42em;text-transform:uppercase;padding-left:.42em;color:#EDE8DF;mix-blend-mode:difference}}
.seam{{position:absolute;top:0;bottom:0;width:1px;background:#C9A46A;opacity:.5;pointer-events:none}}
.foot{{position:absolute;bottom:26px;left:0;right:0;text-align:center;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:#8a8478;pointer-events:none}}
@media (max-width:760px){{
 .door{{flex-direction:column;height:auto;min-height:100vh}}
 .half{{flex:none;height:50vh;min-height:360px}}
 .door:has(.half:hover) .half:hover{{flex-grow:0}}
 .copy{{left:28px;right:28px;bottom:36px;gap:10px}}
 .big{{font-size:40px}}
 .ghost{{top:40px;left:28px;right:28px}} .ghost .ab,.ghost .l{{display:none}}
 .name{{top:28px}} .name h1{{font-size:19px}}
 .seam,.foot,.hint{{display:none}}
}}
</style>
</head>
<body>
<main class="door">
 <a class="half violin" href="violin.html" aria-label="Violin: concerts, recordings and teaching">
  <img src="{ASSETS}/portrait.jpg" alt="">
  <div class="shade"></div>
  <div class="copy">
   <span class="kicker">Violin</span>
   <span class="big">Concerts, recordings<br>&amp; teaching</span>
   <span class="motif" aria-hidden="true">{MOTIF}</span>
   <span class="enter">Open the edition&#160;&#160;&#8594;</span>
  </div>
 </a>
 <a class="half cs" href="research.html" aria-label="Computer science: machine learning and language">
  <div class="ghost" aria-hidden="true">
   <div class="t">Stephen Mayhew: Computer Scientist</div>
   <div class="a"><b>Stephen Mayhew</b><br>Duolingo<br>Pittsburgh, PA</div>
   <div class="ab">Abstract</div>
   <div class="l"></div><div class="l"></div><div class="l"></div><div class="l s"></div>
  </div>
  <div class="copy">
   <span class="kicker">Computer science</span>
   <span class="big">Machine learning<br>&amp; language</span>
   <span class="hint">Named entity recognition for languages with little data. PhD, University of Pennsylvania; now at Duolingo.</span>
   <span class="enter">Read the paper&#160;&#160;&#8594;</span>
  </div>
 </a>
 <div class="name"><h1>Stephen Mayhew</h1></div>
</main>
</body>
</html>
"""
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "index.html").write_text(HTML)
print("wrote", OUT / "index.html")
