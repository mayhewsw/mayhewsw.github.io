#!/usr/bin/env python3
"""Ten Urtext-edition options for the violin side. usage: gen4.py OUT_DIR ASSET_PREFIX RESEARCH_HREF"""
import re, sys
from pathlib import Path

HERE = Path(__file__).parent
OUT, ASSETS, RESEARCH = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
HOME = sys.argv[4] if len(sys.argv) > 4 else None   # optional link to the main site
ONLY = sys.argv[5] if len(sys.argv) > 5 else None   # write just this option as OUT/violin.html
PHOTO = f"{ASSETS}/portrait.jpg"

def svg(name, h, extra=""):
    s = (HERE / "svg" / f"{name}.svg").read_text()
    s = re.sub(r"calc\(\d+px \*", f"calc({h}px *", s, count=1)
    if extra:
        s = s.replace('style="', f'style="{extra};', 1)
    return s

BLUE = "#5f7d90"      # homage blue-grey (not a copy of any publisher's cover)
INK = "#16181a"
PAPER = "#fbf8f1"
FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500'
         '&amp;family=Noto+Music&amp;display=swap">')

BASE = f"""
*{{box-sizing:border-box}} html,body{{margin:0}}
body{{font-family:"EB Garamond",Garamond,"Times New Roman",serif;color:{INK};font-size:19px;line-height:1.45;font-variant-numeric:oldstyle-nums proportional-nums}}
a{{color:inherit}}
.sw{{position:fixed;top:18px;right:26px;z-index:20;font-size:16px;letter-spacing:.04em;display:flex;gap:2px;align-items:center}}
.sw a,.sw b{{padding:6px 9px;text-decoration:none}} .sw b{{font-weight:600}} .sw a{{opacity:.75}} .sw a:hover{{opacity:1}}
.sc{{font-variant:small-caps;letter-spacing:.06em}}
.ed{{white-space:nowrap}}
.sym{{font-family:"Noto Music",serif;font-variant:normal}}
.lining{{font-variant-numeric:lining-nums tabular-nums}}
"""

def switch(dark=False):
    c = "#f4f1ea" if dark else INK
    home = f'<a href="{HOME}" title="Home">&larr; home</a><span aria-hidden="true" style="margin-right:10px"></span>' if HOME else ""
    return f'<nav class="sw" aria-label="Side" style="color:{c}">{home}<b aria-current="page">violin</b><span aria-hidden="true">|</span><a href="{RESEARCH}">research</a></nav>'

def page(title, css, body):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
{FONTS}
<style>{BASE}{css}</style>
</head>
<body>
{body}
</body>
</html>
"""

# ------------------------------------------------------------------ shared content
CONCERTS = [("[DD Mon]", "[City], [Venue]", "[Composer: Work]") for _ in range(3)]
RECORDINGS = [("[Work title]", "[Composer], [year]", "[mm:ss]") for _ in range(3)]
BIO_EN = ("Stephen Mayhew is a violinist in Pittsburgh. From 2005 to 2012 he played with the Terre Haute Symphony Orchestra, "
          "and in 2012 he graduated from Rose-Hulman Institute of Technology with a B.S. in computer science and a minor in music. "
          "By day he is a machine learning engineer at Duolingo.")
BIO_DE = ("Stephen Mayhew ist Geiger und lebt in Pittsburgh. Von 2005 bis 2012 spielte er im Terre Haute Symphony Orchestra; "
          "2012 schloss er am Rose-Hulman Institute of Technology einen B.S. in Informatik mit Musik im Nebenfach ab. "
          "Tagsüber arbeitet er als Ingenieur für maschinelles Lernen bei Duolingo.")
BIO_FR = ("Stephen Mayhew est violoniste et vit à Pittsburgh. De 2005 à 2012, il a joué au sein du Terre Haute Symphony Orchestra ; "
          "en 2012, il est diplômé du Rose-Hulman Institute of Technology (B.S. en informatique, mineure en musique). "
          "Le jour, il est ingénieur en apprentissage automatique chez Duolingo.")
VOICE = "[One sentence in your own voice: what you play, who you play with, and what draws you to it.]"
TEACH = "[Who you teach, where, and how to enquire about lessons or engagements.]"
EMAIL = "[email address]"
CIPHER_NOTE = ("M-A-Y-H-E-W in the French system (as in Ravel&rsquo;s <i>Menuet sur le nom d&rsquo;Haydn</i>): "
               "letters H&ndash;N, O&ndash;U and V&ndash;Z wrap onto A&ndash;G, so M&nbsp;A&nbsp;Y&nbsp;H&nbsp;E&nbsp;W gives F&nbsp;A&nbsp;D&nbsp;A&nbsp;E&nbsp;B.")
COPY = "&copy; 2026 Stephen Mayhew"

def photo_slot(w, h, label="[performance photo]", style=""):
    return (f'<div style="width:{w};height:{h};border:1px solid currentColor;display:flex;align-items:center;justify-content:center;'
            f'font-style:italic;opacity:.75;{style}">{label}</div>')

# ================================================================== 01 the cover
def opt01():
    css = f"""
body{{background:{BLUE}}}
.cover{{height:100vh;min-height:860px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#0e1418;position:relative}}
.label{{background:#f3efe4;width:560px;padding:58px 56px 46px;text-align:center;box-shadow:0 1px 0 rgba(0,0,0,.15)}}
.label .ur{{font-size:15px;letter-spacing:.42em;padding-left:.42em;border-top:1px solid;border-bottom:1px solid;display:inline-block;padding:6px 0 5px .42em}}
.label h1{{font-weight:500;font-size:58px;letter-spacing:.16em;line-height:1.05;margin:36px 0 6px;padding-left:.16em}}
.label .fn{{font-size:19px;letter-spacing:.3em;padding-left:.3em}}
.label .work{{font-size:30px;margin:34px 0 4px;font-style:italic}}
.label .inst{{font-size:16px;letter-spacing:.12em}}
.label .credits{{font-size:15px;line-height:1.5;margin-top:34px}}
.cover .foot{{position:absolute;bottom:34px;left:0;right:0;display:flex;justify-content:space-between;padding:0 56px;font-size:15px;letter-spacing:.14em;color:#0e1418}}
.open{{position:absolute;bottom:30px;left:50%;transform:translateX(-50%);font-size:16px;letter-spacing:.1em;text-decoration:none;color:#0e1418;border-bottom:1px solid;padding:4px 0}}
.sheet{{width:980px;margin:0 auto 40px;background:{PAPER};padding:84px 110px 70px;position:relative}}
.sheet h2{{font-weight:500;text-align:center;font-size:28px;margin:0 0 4px}}
.sheet .tri{{text-align:center;font-size:15px;letter-spacing:.08em;margin-bottom:38px}}
.folio{{position:absolute;top:36px;font-size:17px}} .folio.r{{right:48px}} .folio.l{{left:48px}}
.row{{display:grid;grid-template-columns:110px 1fr 1fr 110px;gap:18px;padding:11px 0;border-top:1px solid #d8d2c4}}
.row:last-child{{border-bottom:1px solid #d8d2c4}}
.copy{{font-size:13px;text-align:center;margin-top:46px;letter-spacing:.04em}}
"""
    rows = "".join(f'<div class="row"><span>{d}</span><span>{v}</span><i>{w}</i><a href="#">details</a></div>' for d, v, w in CONCERTS)
    recs = "".join(f'<div class="row"><span>{t}</span><i>{c}</i><span></span><span>{m}</span></div>' for t, c, m in RECORDINGS)
    body = f"""{switch(dark=True)}
<header class="cover">
 <div class="label">
  <span class="ur">URTEXT</span>
  <h1>MAYHEW</h1>
  <div class="fn">STEPHEN</div>
  <div class="work">Konzerte &middot; Kammermusik &middot; Unterricht</div>
  <div class="inst">CONCERTS &middot; CHAMBER MUSIC &middot; TEACHING</div>
  <div style="margin:26px auto 0;color:#0e1418">{svg("name", 22)}</div>
  <div class="credits">Violine / Violin<br>Fingersatz und Strichbezeichnung / Fingering and bowing<br><span class="sc">Stephen Mayhew</span></div>
 </div>
 <div class="foot"><span>EDITION MAYHEW</span><span>SM 1</span></div>
 <a class="open" href="#p1">Aufschlagen &middot; Open</a>
</header>
<main>
 <section class="sheet" id="p1"><span class="folio l">II</span>
  <h2>Vorwort &middot; Preface</h2><div class="tri">VORWORT &nbsp;&middot;&nbsp; PREFACE &nbsp;&middot;&nbsp; PRÉFACE</div>
  <div style="display:grid;grid-template-columns:300px 1fr;gap:44px;align-items:start">
   <img src="{PHOTO}" alt="Portrait of Stephen Mayhew" style="width:300px;filter:grayscale(1) contrast(1.05)">
   <div><p style="margin-top:0">{BIO_EN}</p><p>{VOICE}</p><p style="font-size:16px">{photo_slot("100%","150px")}</p></div>
  </div>
 </section>
 <section class="sheet" id="p2"><span class="folio r">1</span>
  <h2>Konzerte &middot; Concerts</h2><div class="tri">DEMNÄCHST &nbsp;&middot;&nbsp; UPCOMING &nbsp;&middot;&nbsp; PROCHAINEMENT</div>
  {rows}
  <h2 style="margin-top:60px">Aufnahmen &middot; Recordings</h2><div class="tri">HÖREN &nbsp;&middot;&nbsp; LISTEN &nbsp;&middot;&nbsp; ÉCOUTER</div>
  {recs}
  <h2 style="margin-top:60px">Unterricht &middot; Contact</h2><div class="tri">KONTAKT &nbsp;&middot;&nbsp; CONTACT &nbsp;&middot;&nbsp; CONTACT</div>
  <p style="text-align:center">{TEACH}<br>{EMAIL}</p>
  <p class="copy">{COPY} &middot; Edition Mayhew SM 1 &middot; Alle Rechte vorbehalten / All rights reserved</p>
 </section>
</main>"""
    return page("Mayhew: Violin (Urtext) · 01 Cover", css, body)

# ================================================================== 02 first page of music
def opt02():
    css = f"""
body{{background:#e9e5dc}}
.pg{{width:1180px;margin:0 auto;background:{PAPER};min-height:100vh;padding:58px 92px 64px;position:relative}}
.pg+.pg{{margin-top:28px}}
.nav{{display:flex;gap:28px;font-size:16px;margin-bottom:44px}}
.nav a{{text-decoration:none}} .nav a sup{{font-size:12px;margin-right:4px;font-style:italic}}
h1{{text-align:center;font-weight:500;font-size:46px;letter-spacing:.02em;margin:0}}
.sub{{text-align:center;font-size:20px;margin-top:2px}}
.head{{display:flex;justify-content:space-between;align-items:flex-end;margin:30px 0 10px;font-size:17px}}
.head .ded{{font-style:italic}} .head .comp{{text-align:right;line-height:1.3}}
.sys{{margin:4px 0 6px -10px}}
.foot{{position:absolute;left:92px;right:92px;bottom:30px;font-size:14px}}
.foot .fn{{border-top:1px solid;width:220px;padding-top:6px;margin-bottom:18px}}
.foot .bot{{display:flex;justify-content:space-between;align-items:baseline}}
.vs{{font-size:22px;font-weight:600;text-decoration:none;letter-spacing:.02em}}
.cols{{display:grid;grid-template-columns:1fr 1fr;gap:60px;margin-top:16px}}
h2{{font-weight:500;font-size:24px;margin:0 0 12px}} h2 .bar{{font-style:italic;font-size:15px;margin-right:12px}}
.lst div{{display:grid;grid-template-columns:96px 1fr;gap:8px;padding:6px 0;border-bottom:1px solid #ddd6c7}}
"""
    body = f"""{switch()}
<div class="pg" id="top">
 <nav class="nav" aria-label="Sections"><a href="#p2"><sup>1</sup>Upcoming</a><a href="#p2"><sup>5</sup>Biography</a><a href="#p2"><sup>9</sup>Listen</a><a href="#p2"><sup>13</sup>Contact</a></nav>
 <h1>Stephen Mayhew</h1>
 <div class="sub">für Violine &middot; for Violin</div>
 <div class="head"><span class="ded">[Dedication: to my teachers]</span><span class="comp">Violinist<br><span class="lining">Pittsburgh, PA</span></span></div>
 <div class="sys">{svg("theme", 46)}</div>
 <div class="sys" style="margin-top:22px">{svg("system3", 34)}</div>
 <div style="display:grid;grid-template-columns:360px 1fr;gap:56px;margin-top:40px;align-items:start">
  <img src="{PHOTO}" alt="Portrait of Stephen Mayhew" style="width:360px;filter:grayscale(1)">
  <div style="font-size:20px"><p style="margin-top:0">{BIO_EN}</p><p>{VOICE}</p></div>
 </div>
 <div style="height:150px"></div>
 <div class="foot">
  <div class="fn"></div>
  <p style="margin:0 0 16px">1) {CIPHER_NOTE}</p>
  <div class="bot"><span>{COPY} &middot; Edition Mayhew SM 2</span><a class="vs" href="#p2">V.S.</a></div>
 </div>
</div>
<div class="pg" id="p2">
 <div style="display:flex;justify-content:space-between;font-size:17px"><span>2</span><span class="sc">Stephen Mayhew</span><span></span></div>
 <div class="cols" style="margin-top:40px">
  <section><h2><span class="bar">1</span>Upcoming</h2><div class="lst">{"".join(f"<div><span>{d}</span><span>{v}<br><i>{w}</i></span></div>" for d,v,w in CONCERTS)}</div></section>
  <section><h2><span class="bar">9</span>Listen</h2><div class="lst">{"".join(f"<div><span>{m}</span><span>{t}<br><i>{c}</i></span></div>" for t,c,m in RECORDINGS)}</div></section>
 </div>
 <section style="margin-top:56px"><h2><span class="bar">13</span>Contact</h2><p>{TEACH}<br>{EMAIL}</p></section>
 {photo_slot("100%","260px",style="margin-top:40px")}
 <p style="text-align:right;font-size:22px;font-style:italic;margin-top:40px"><a href="#top" style="text-decoration:none">D.C. al Fine</a></p>
</div>"""
    return page("Mayhew: Violin (Urtext) · 02 First page", css, body)

# ================================================================== 03 the violin part
def opt03():
    css = f"""
body{{background:#2b2723;background-image:radial-gradient(circle at 50% 0,#4a4038,#221e1b 70%)}}
.part{{width:820px;margin:40px auto 60px;background:{PAPER};padding:46px 70px 54px;position:relative;box-shadow:0 18px 50px rgba(0,0,0,.5)}}
.top{{display:flex;justify-content:space-between;align-items:baseline}}
.vl{{font-weight:700;letter-spacing:.32em;font-size:22px}}
.t{{text-align:center;margin:18px 0 4px;font-size:34px;font-weight:500}}
.tsub{{text-align:center;font-size:16px;margin-bottom:28px}}
.reh{{display:flex;gap:14px;justify-content:center;margin-bottom:30px}}
.reh a{{display:inline-flex;width:44px;height:44px;align-items:center;justify-content:center;border:1.6px solid;font-weight:700;font-size:22px;text-decoration:none}}
.reh a:hover{{background:{INK};color:{PAPER}}}
section{{margin-top:34px;scroll-margin-top:20px}}
.sh{{display:flex;align-items:center;gap:14px;margin-bottom:8px}}
.box{{display:inline-flex;width:34px;height:34px;align-items:center;justify-content:center;border:1.6px solid;font-weight:700;font-size:18px}}
.sh h2{{margin:0;font-size:22px;font-weight:600}} .sh .tempo{{font-weight:600;font-size:17px}}
.cue{{font-size:15px;font-style:italic;opacity:.85}}
.vs{{position:absolute;right:70px;bottom:22px;font-weight:700;font-size:20px;text-decoration:none}}
.rows div{{display:grid;grid-template-columns:90px 1fr;padding:5px 0;border-bottom:1px solid #ddd6c7}}
"""
    body = f"""{switch(dark=True)}
<div class="part" id="top">
 <div class="top"><span class="vl">VIOLINO</span><span style="font-size:15px">Edition Mayhew SM 3</span></div>
 <div class="t">Stephen Mayhew</div>
 <div class="tsub">Concerts &middot; chamber music &middot; teaching &middot; <span class="lining">Pittsburgh, PA</span></div>
 <nav class="reh" aria-label="Rehearsal letters"><a href="#A" aria-label="A, upcoming">A</a><a href="#B" aria-label="B, biography">B</a><a href="#C" aria-label="C, listen">C</a><a href="#D" aria-label="D, contact">D</a></nav>
 <div style="display:flex;justify-content:center">{svg("theme", 40)}</div>
 <section id="A"><div class="sh"><span class="box">A</span><h2>Upcoming</h2><span class="tempo">Allegro moderato</span></div>
  <div style="display:flex;align-items:center;gap:26px">{svg("rest8", 30)}<p class="cue" style="margin:0">Eight bars&rsquo; rest: [no concerts announced yet; dates to follow]</p></div>
  <div class="rows">{"".join(f"<div><span>{d}</span><span>{v} &middot; <i>{w}</i></span></div>" for d,v,w in CONCERTS)}</div></section>
 <section id="B"><div class="sh"><span class="box">B</span><h2>Biography</h2><span class="tempo">Andante</span></div>
  <div style="display:grid;grid-template-columns:220px 1fr;gap:28px"><img src="{PHOTO}" alt="Portrait of Stephen Mayhew" style="width:220px;filter:grayscale(1)">
  <div><p style="margin-top:0">{BIO_EN}</p><p class="cue">Cue: Terre Haute Symphony Orchestra, violins, <span class="lining">2005&ndash;2012</span>.</p><p>{VOICE}</p></div></div></section>
 <section id="C"><div class="sh"><span class="box">C</span><h2>Listen</h2><span class="tempo">Adagio</span></div>
  {photo_slot("100%","180px","[performance photo or recording still]")}
  <div class="rows">{"".join(f"<div><span>{m}</span><span>{t} &middot; <i>{c}</i></span></div>" for t,c,m in RECORDINGS)}</div></section>
 <section id="D"><div class="sh"><span class="box">D</span><h2>Contact</h2><span class="tempo">Tempo I</span></div><p>{TEACH}<br>{EMAIL}</p></section>
 <p style="font-size:13px;margin-top:40px">{COPY}</p>
 <a class="vs" href="#top">V.S.</a>
</div>"""
    return page("Mayhew: Violin (Urtext) · 03 Violino", css, body)

# ================================================================== 04 contents with incipits
def opt04():
    css = f"""
body{{background:{PAPER}}}
.c{{width:1040px;margin:0 auto;padding:96px 0 40px}}
.c h1{{text-align:center;font-weight:500;font-size:44px;letter-spacing:.06em;margin:0}}
.c .who{{text-align:center;font-size:18px;letter-spacing:.24em;margin:8px 0 54px}}
.hd{{display:flex;justify-content:space-between;font-size:15px;letter-spacing:.1em;border-bottom:1px solid;padding-bottom:6px}}
.e{{display:grid;grid-template-columns:330px 1fr 60px;align-items:center;gap:22px;padding:16px 0;border-bottom:1px solid #d9d3c5;text-decoration:none}}
.e:hover{{background:#f2ede1}}
.e .t{{font-size:22px;line-height:1.15}} .e .t i{{display:block;font-size:15px;opacity:.8;margin-top:3px}}
.e .p{{text-align:right;font-size:20px}}
.e .inc{{display:flex;align-items:center;gap:10px}} .e .inc::after{{content:"";flex:1;border-bottom:2px dotted #9a9385;margin-top:14px}}
.int{{width:1040px;margin:60px auto;display:grid;grid-template-columns:1fr 1fr;gap:70px}}
.int h2{{font-weight:500;font-size:26px;margin:0 0 10px;border-bottom:1px solid;padding-bottom:6px}}
"""
    ents = [("#up", "Demnächst &middot; Upcoming", "Prochainement", "inc-upcoming", "1"),
            ("#bio", "Biographie &middot; Biography", "Biographie", "inc-bio", "4"),
            ("#listen", "Hören &middot; Listen", "Écouter", "inc-listen", "7"),
            ("#contact", "Kontakt &middot; Contact", "Contact", "inc-contact", "10")]
    rows = "".join(f'<a class="e" href="{h}"><span class="t">{a}<i>{b}</i></span><span class="inc">{svg(s, 24)}</span><span class="p">{p}</span></a>' for h, a, b, s, p in ents)
    body = f"""{switch()}
<div class="c">
 <h1>STEPHEN MAYHEW</h1><div class="who">VIOLINE &middot; VIOLIN</div>
 <div class="hd"><span>INHALT &middot; CONTENTS &middot; TABLE DES MATIÈRES</span><span>Seite / Page</span></div>
 <a class="e" href="#bio"><span class="t">Vorwort &middot; Preface<i>Préface</i></span><span class="inc">{svg("name", 22)}</span><span class="p">III</span></a>
 {rows}
</div>
<div class="int">
 <section id="up"><h2>1 &nbsp;Upcoming</h2>{"".join(f"<p style='margin:8px 0'><span class='lining'>{d}</span> &nbsp; {v}<br><i>{w}</i></p>" for d,v,w in CONCERTS)}</section>
 <section id="bio"><h2>4 &nbsp;Biography</h2><img src="{PHOTO}" alt="Portrait of Stephen Mayhew" style="width:180px;float:left;margin:4px 20px 8px 0;filter:grayscale(1)"><p style="margin-top:0">{BIO_EN}</p><p>{VOICE}</p></section>
 <section id="listen"><h2>7 &nbsp;Listen</h2>{"".join(f"<p style='margin:8px 0'>{t} <span style='float:right'>{m}</span><br><i>{c}</i></p>" for t,c,m in RECORDINGS)}</section>
 <section id="contact"><h2>10 &nbsp;Contact</h2><p>{TEACH}</p><p>{EMAIL}</p><p style="font-size:13px;margin-top:40px">{COPY} &middot; Edition Mayhew SM 4</p></section>
</div>"""
    return page("Mayhew: Violin (Urtext) · 04 Contents", css, body)

# ================================================================== 05 critical report as CV
def opt05():
    css = f"""
body{{background:{PAPER}}}
.r{{width:1180px;margin:0 auto;padding:80px 0 60px}}
.r h1{{text-align:center;font-weight:500;font-size:40px;margin:0;letter-spacing:.04em}}
.r .tri{{text-align:center;letter-spacing:.24em;font-size:15px;margin:6px 0 46px}}
.cols{{column-count:2;column-gap:64px;font-size:17px;line-height:1.42}}
.cols h2{{font-size:15px;letter-spacing:.2em;font-weight:600;margin:0 0 8px;break-after:avoid}}
.cols p{{margin:0 0 10px}}
.src{{display:grid;grid-template-columns:44px 1fr;gap:6px 10px;margin-bottom:22px}}
.src b{{font-style:italic;font-weight:600}}
.note{{display:grid;grid-template-columns:78px 1fr;gap:10px;padding:3px 0}}
.note .m{{font-variant-numeric:lining-nums}}
.ab{{display:grid;grid-template-columns:80px 1fr;gap:2px 10px;margin-bottom:22px;font-size:16px}}
"""
    body = f"""{switch()}
<div class="r">
 <h1>Bemerkungen &middot; Comments</h1>
 <div class="tri">KRITISCHER BERICHT ZU &nbsp;STEPHEN MAYHEW, VIOLINE</div>
 <div style="display:grid;grid-template-columns:240px 1fr 300px;gap:48px;margin-bottom:46px;align-items:start">
  <img src="{PHOTO}" alt="Portrait of Stephen Mayhew" style="width:240px;filter:grayscale(1)">
  <div style="font-size:20px"><p style="margin-top:0">{BIO_EN}</p><p>{VOICE}</p></div>
  <div style="font-size:16px"><p style="margin-top:0"><b>Abkürzungen / Abbreviations</b></p>
   <div class="ab"><span>Vl</span><span>Violine / violin</span><span>T / M</span><span>Takt / measure (here: year)</span><span>[ ]</span><span>Ergänzung des Herausgebers / editorial addition, to be supplied</span><span>SM</span><span>Edition Mayhew</span></div></div>
 </div>
 <div class="cols">
  <h2>QUELLEN &middot; SOURCES</h2>
  <div class="src">
   <b>A</b><span>Terre Haute Symphony Orchestra, violin section (semi-professional), <span class="lining">2005&ndash;2012</span>. Principal source for the early readings.</span>
   <b>B</b><span>Rose-Hulman Institute of Technology, B.S. in Computer Science with a Minor in Music, <span class="lining">2012</span>.</span>
   <b>C</b><span><span class="lining">Pittsburgh, PA</span>, present day: concerts, chamber music and teaching. [Ensembles to be supplied.]</span>
   <b>D</b><span>Companion source: <a href="{RESEARCH}">research side</a>, machine learning engineer at Duolingo. Consulted for the cipher in T&nbsp;1.</span>
  </div>
  <h2>EINZELBEMERKUNGEN &middot; INDIVIDUAL COMMENTS</h2>
  <div class="note"><span class="m">T 1 Vl</span><span>Theme on the name: {CIPHER_NOTE}</span></div>
  <div class="note"><span class="m">M 2005 Vl</span><span>A: first concerts with the Terre Haute Symphony Orchestra.</span></div>
  <div class="note"><span class="m">M 2012 Vl</span><span>A ends; B: minor in music completed alongside computer science.</span></div>
  <div class="note"><span class="m">M [year] Vl</span><span>C: [teacher, ensemble or competition: one line each, from your own records].</span></div>
  <h2 style="margin-top:22px">AUFFÜHRUNGEN &middot; PERFORMANCES</h2>
  {"".join(f'<div class="note"><span class="m">{d}</span><span>{v}: {w}. [Programme note.]</span></div>' for d,v,w in CONCERTS)}
  <h2 style="margin-top:22px">TONTRÄGER &middot; RECORDINGS</h2>
  {"".join(f'<div class="note"><span class="m">{m}</span><span>{t}, <i>{c}</i>.</span></div>' for t,c,m in RECORDINGS)}
  <h2 style="margin-top:22px">KORRESPONDENZ &middot; CORRESPONDENCE</h2>
  <p>{TEACH} {EMAIL}</p>
  <p style="font-size:14px;margin-top:20px">{COPY} &middot; Edition Mayhew SM 5</p>
 </div>
</div>"""
    return page("Mayhew: Violin (Urtext) · 05 Comments", css, body)

# ================================================================== 06 trilingual preface
def opt06():
    css = f"""
body{{background:#e6e1d6}}
.spread{{display:grid;grid-template-columns:1fr 1fr;width:1360px;margin:30px auto;box-shadow:0 10px 40px rgba(0,0,0,.18)}}
.l,.r{{background:{PAPER};padding:60px 56px 50px;min-height:860px;position:relative}}
.l{{background:linear-gradient(to right,{PAPER} 92%,#ece6d8)}} .r{{background:linear-gradient(to left,{PAPER} 92%,#ece6d8)}}
.l h1{{text-align:center;font-weight:500;letter-spacing:.06em;font-size:21px;margin:0 0 26px}}
.tri3{{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;font-size:15.5px;line-height:1.42;text-align:justify;hyphens:auto}}
.tri3 h2{{font-size:15px;letter-spacing:.2em;text-align:center;font-weight:600;margin:0 0 10px}}
.tri3 p{{margin:0 0 9px}}
.sig{{text-align:right;font-style:italic;margin-top:14px}}
.fol{{position:absolute;bottom:22px;font-size:16px}}
.r .tt{{text-align:center;font-size:40px;font-weight:500;margin:6px 0 0}}
"""
    body = f"""{switch()}
<div class="spread" id="top">
 <div class="l">
  <h1>VORWORT &nbsp;&middot;&nbsp; PREFACE &nbsp;&middot;&nbsp; PRÉFACE</h1>
  <div class="tri3">
   <div lang="de"><h2>VORWORT</h2><p>{BIO_DE}</p><p>[Ein Satz in eigener Stimme.]</p><p class="sig"><span class="lining">Pittsburgh</span>, [Frühjahr 2026]<br>Stephen Mayhew</p></div>
   <div><h2>PREFACE</h2><p>{BIO_EN}</p><p>{VOICE}</p><p class="sig"><span class="lining">Pittsburgh</span>, [Spring 2026]<br>Stephen Mayhew</p></div>
   <div lang="fr"><h2>PRÉFACE</h2><p>{BIO_FR}</p><p>[Une phrase personnelle.]</p><p class="sig"><span class="lining">Pittsburgh</span>, [printemps 2026]<br>Stephen Mayhew</p></div>
  </div>
  <p style="font-size:13px;margin-top:22px">German and French texts are translations of the English.</p>
  <span class="fol" style="left:56px">IV</span>
 </div>
 <div class="r">
  <div class="tt">Stephen Mayhew</div>
  <div style="text-align:center;font-size:18px;margin-bottom:22px">Konzerte &middot; Concerts</div>
  <div style="margin-left:-6px">{svg("theme", 34)}</div>
  {"".join(f"<p style='margin:10px 0;display:grid;grid-template-columns:96px 1fr;font-size:18px'><span class='lining'>{d}</span><span>{v}<br><i>{w}</i></span></p>" for d,v,w in CONCERTS)}
  <h3 style="font-weight:500;font-size:20px;margin:26px 0 6px">Hören &middot; Listen &middot; Écouter</h3>
  {"".join(f"<p style='margin:6px 0;font-size:17px'>{t}, <i>{c}</i> <span style='float:right'>{m}</span></p>" for t,c,m in RECORDINGS)}
  <p style="margin-top:22px;font-size:17px">{TEACH} {EMAIL}</p>
  <p style="font-size:13px;position:absolute;bottom:22px;left:56px">{COPY} &middot; Edition Mayhew SM 6</p>
  <span class="fol" style="right:56px">1</span>
 </div>
</div>
<div style="width:1360px;margin:0 auto 40px;display:grid;grid-template-columns:360px 1fr;gap:40px;align-items:center">
 <img src="{PHOTO}" alt="Portrait of Stephen Mayhew" style="width:360px;filter:grayscale(1)">{photo_slot("100%","360px")}
</div>"""
    return page("Mayhew: Violin (Urtext) · 06 Preface", css, body)

# ================================================================== 07 open edition on the stand
def opt07():
    css = f"""
body{{background:#1f1c1a;background-image:linear-gradient(#2a2522,#151312)}}
.stand{{min-height:100vh;display:flex;align-items:center;justify-content:center;padding:70px 0 40px}}
.spread{{display:none;width:1240px;height:780px;grid-template-columns:1fr 1fr;filter:drop-shadow(0 26px 40px rgba(0,0,0,.6))}}
.spread:target, body:not(:has(.spread:target)) #s1{{display:grid}}
.pg{{background:{PAPER};padding:50px 54px 44px;position:relative;overflow:hidden}}
.pg.l{{background:linear-gradient(to right,{PAPER} 0,{PAPER} 86%,#e3dccb 97%,#cfc6b2);border-radius:3px 0 0 3px}}
.pg.r{{background:linear-gradient(to left,{PAPER} 0,{PAPER} 86%,#e3dccb 97%,#cfc6b2);border-radius:0 3px 3px 0}}
.fol{{position:absolute;bottom:22px;font-size:16px}} .pg.l .fol{{left:54px}} .pg.r .fol{{right:54px}}
.vs{{position:absolute;right:54px;bottom:48px;font-weight:700;font-size:21px;text-decoration:none}}
.back{{position:absolute;left:54px;bottom:48px;font-style:italic;text-decoration:none;font-size:17px}}
h1{{font-weight:500;font-size:40px;text-align:center;margin:12px 0 0}} h2{{font-weight:500;font-size:24px;margin:0 0 14px;text-align:center}}
.sub{{text-align:center;font-size:17px;margin-bottom:24px}}
.row{{display:grid;grid-template-columns:96px 1fr;padding:7px 0;border-bottom:1px solid #ddd6c7;font-size:18px}}
.lamp{{position:fixed;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50% 10%,rgba(255,236,200,.12),transparent 60%)}}
"""
    body = f"""{switch(dark=True)}<div class="lamp"></div>
<main class="stand">
 <div class="spread" id="s1">
  <div class="pg l"><h2 style="letter-spacing:.2em;font-size:17px">VORWORT &middot; PREFACE</h2>
   <img src="{PHOTO}" alt="Portrait of Stephen Mayhew" style="width:230px;float:right;margin:0 0 14px 22px;filter:grayscale(1)">
   <p style="margin-top:0;font-size:18px">{BIO_EN}</p><p style="font-size:18px">{VOICE}</p><span class="fol">IV</span></div>
  <div class="pg r"><h1>Stephen Mayhew</h1><div class="sub">für Violine &middot; for Violin</div>
   <div style="margin:0 -10px">{svg("theme", 38)}</div><div style="margin:16px -10px 0">{svg("system3", 24)}</div>
   <p style="font-size:13px;margin-top:28px">1) {CIPHER_NOTE}</p>
   <a class="vs" href="#s2">V.S.</a><span class="fol">1</span></div>
 </div>
 <div class="spread" id="s2">
  <div class="pg l"><h2>Demnächst &middot; Upcoming</h2>{"".join(f"<div class='row'><span class='lining'>{d}</span><span>{v}<br><i>{w}</i></span></div>" for d,v,w in CONCERTS)}
   {photo_slot("100%","250px",style="margin-top:26px")}<a class="back" href="#s1">&larr; zurück</a><span class="fol">2</span></div>
  <div class="pg r"><h2>Hören &middot; Listen</h2>{svg("inc-listen", 30)}{"".join(f"<div class='row'><span>{m}</span><span>{t}<br><i>{c}</i></span></div>" for t,c,m in RECORDINGS)}
   <a class="vs" href="#s3">V.S.</a><span class="fol">3</span></div>
 </div>
 <div class="spread" id="s3">
  <div class="pg l"><h2>Unterricht &middot; Teaching</h2><p style="font-size:19px">{TEACH}</p><p style="font-size:19px">{EMAIL}</p><a class="back" href="#s2">&larr; zurück</a><span class="fol">4</span></div>
  <div class="pg r" style="display:flex;flex-direction:column;align-items:center;justify-content:center"><p style="font-size:40px;font-style:italic;margin:0">Fine</p>
   <p style="font-size:13px;position:absolute;bottom:22px;left:54px">{COPY} &middot; Edition Mayhew SM 7</p><a class="vs" href="#s1" style="font-weight:400;font-style:italic">D.C.</a><span class="fol">5</span></div>
 </div>
</main>"""
    return page("Mayhew: Violin (Urtext) · 07 On the stand", css, body)

# ================================================================== 08 navigation markings
def opt08():
    css = f"""
body{{background:{PAPER}}}
.bar{{position:sticky;top:0;z-index:10;background:{PAPER};display:flex;gap:30px;align-items:center;padding:14px 40px;border-bottom:1px solid #cfc8b8;font-size:17px}}
.bar a{{text-decoration:none;display:inline-flex;gap:8px;align-items:center}} .bar .sym{{font-size:28px;line-height:1}}
.hero{{text-align:center;padding:96px 0 40px}}
.ferm{{font-size:110px;line-height:.6;display:block}}
.hero h1{{font-size:84px;font-weight:500;margin:0;letter-spacing:.01em}}
.hero p{{font-size:21px;margin:10px 0 0}}
.w{{width:1100px;margin:0 auto}}
.volta{{display:grid;grid-template-columns:1fr 1fr;gap:0;margin:40px 0}}
.volta>div{{border-top:1.6px solid;border-left:1.6px solid;padding:10px 24px 8px}}
.volta>div:last-child{{border-right:none}}
.volta .n{{font-weight:600;font-size:18px}}
.rep{{display:grid;grid-template-columns:40px 1fr 40px;align-items:center;margin:40px 0}}
.rep .sym{{font-size:90px;line-height:1}}
.mark{{display:flex;align-items:center;gap:16px;margin:54px 0 10px}} .mark .sym{{font-size:44px}} .mark h2{{margin:0;font-weight:500;font-size:28px}}
.fine{{text-align:right;font-style:italic;font-size:30px;margin:40px 0 80px}}
"""
    body = f"""{switch()}
<nav class="bar" aria-label="Road map"><a href="#top"><span class="sym">&#119051;</span> Segno</a><a href="#bio">Biography</a><a href="#listen">Listen</a><a href="#coda"><span class="sym" style="font-size:40px">&#119052;</span> To Coda</a></nav>
<header class="hero" id="top"><span class="ferm sym" aria-hidden="true">&#119056;</span><h1>Stephen Mayhew</h1><p>Violinist &middot; concerts, chamber music and teaching &middot; <span class="lining">Pittsburgh, PA</span></p>
 <div style="margin-top:30px">{svg("name", 30)}</div></header>
<div class="w">
 <div class="mark"><span class="sym">&#119051;</span><h2>Concerts</h2></div>
 <div class="volta">
  <div><span class="n">1.</span> <i>Past</i><p>Terre Haute Symphony Orchestra, violin, <span class="lining">2005&ndash;2012</span>.<br>[Selected past concerts.]</p></div>
  <div><span class="n">2.</span> <i>Upcoming</i>{"".join(f"<p style='margin:6px 0'><span class='lining'>{d}</span> &middot; {v} &middot; <i>{w}</i></p>" for d,v,w in CONCERTS)}</div>
 </div>
 <div class="mark" id="bio"><h2>Biography</h2></div>
 <div style="display:grid;grid-template-columns:300px 1fr;gap:40px"><img src="{PHOTO}" alt="Portrait of Stephen Mayhew" style="width:300px;filter:grayscale(1)"><div><p style="margin-top:0;font-size:21px">{BIO_EN}</p><p style="font-size:21px">{VOICE}</p></div></div>
 <div class="mark"><h2>Teaching</h2><span style="font-style:italic">[repeat as scheduled]</span></div>
 <div class="rep"><span class="sym" aria-hidden="true">&#119046;</span><p style="font-size:21px;text-align:center;margin:0">{TEACH}</p><span class="sym" aria-hidden="true">&#119047;</span></div>
 <div class="mark" id="listen"><h2>Listen</h2></div>
 {photo_slot("100%","300px")}
 {"".join(f"<p style='font-size:19px;margin:8px 0'>{t}, <i>{c}</i> <span style='float:right'>{m}</span></p>" for t,c,m in RECORDINGS)}
 <p style="text-align:right;font-style:italic;font-size:20px;margin-top:30px">D.S. al Coda</p>
 <div class="mark" id="coda"><span class="sym" style="font-size:62px">&#119052;</span><h2>Coda: Contact</h2></div>
 <p style="font-size:21px">{EMAIL}</p>
 <p class="fine"><a href="#top" style="text-decoration:none">Fine</a></p>
 <p style="font-size:13px;margin-bottom:40px">{COPY} &middot; Edition Mayhew SM 8</p>
</div>"""
    return page("Mayhew: Violin (Urtext) · 08 Road map", css, body)

# ================================================================== 09 theme and variations
def opt09():
    css = f"""
body{{background:{PAPER}}}
.w{{width:1120px;margin:0 auto;padding:80px 0 60px}}
h1{{text-align:center;font-weight:500;font-size:48px;margin:0;line-height:1.1}}
.over{{text-align:center;font-size:20px;font-style:italic;margin:10px 0 2px}}
.comp{{text-align:right;font-size:18px;margin:18px 0 0}}
.th{{display:flex;justify-content:center;margin:24px 0 8px}}
.var{{display:grid;grid-template-columns:330px 1fr;gap:50px;padding:34px 0;border-top:1px solid #d6cfbf}}
.var h2{{font-weight:500;font-size:26px;margin:0}} .var .tempo{{font-weight:600;font-size:17px;margin:2px 0 14px}}
"""
    vs = [("Var. I", "Upcoming", "Allegretto", "var1", "".join(f"<p style='margin:6px 0'><span class='lining'>{d}</span> &middot; {v} &middot; <i>{w}</i></p>" for d,v,w in CONCERTS)),
          ("Var. II", "Biography", "Maggiore", "var2", f"<div style='display:grid;grid-template-columns:200px 1fr;gap:26px'><img src='{PHOTO}' alt='Portrait of Stephen Mayhew' style='width:200px;filter:grayscale(1)'><div><p style='margin-top:0'>{BIO_EN}</p><p>{VOICE}</p></div></div>"),
          ("Var. III", "Listen", "Lento (in inversione)", "var3", photo_slot("100%","150px") + "".join(f"<p style='margin:6px 0'>{t}, <i>{c}</i> <span style='float:right'>{m}</span></p>" for t,c,m in RECORDINGS)),
          ("Coda", "Contact", "Tempo I", "inc-contact", f"<p style='margin-top:0'>{TEACH}</p><p>{EMAIL}</p>")]
    blocks = "".join(f'<section class="var"><div><h2>{n}</h2><div class="tempo">{t}</div>{svg(s, 26)}</div><div><h2 style="font-size:22px;margin-bottom:10px">{h}</h2>{b}</div></section>' for n, h, t, s, b in vs)
    body = f"""{switch()}
<div class="w">
 <h1>Thema mit Variationen</h1>
 <div class="over">über den Namen M-A-Y-H-E-W &middot; on the name M-A-Y-H-E-W</div>
 <div class="comp">Stephen Mayhew<br><span style="font-size:15px">Violine &middot; <span class="lining">Pittsburgh, PA</span></span></div>
 <div class="th">{svg("theme", 46)}</div>
 <p style="font-size:14px;margin:0 0 36px">1) {CIPHER_NOTE}</p>
 {blocks}
 <p style="font-size:13px;margin-top:30px">{COPY} &middot; Edition Mayhew SM 9</p>
</div>"""
    return page("Mayhew: Violin (Urtext) · 09 Variations", css, body)

# ================================================================== 10 editorial apparatus
def opt10():
    css = f"""
body{{background:{PAPER}}}
.w{{width:1240px;margin:0 auto;padding:70px 0 50px;display:grid;grid-template-columns:1fr 260px;gap:60px}}
.main h1{{font-weight:500;font-size:70px;margin:0;line-height:1.05;position:relative}}
.fg{{position:relative;display:inline-block}} .fg i{{position:absolute;top:-.95em;left:50%;transform:translateX(-50%);font-style:normal;font-size:16px;font-weight:700}}
.main .lead{{font-size:24px;margin:16px 0 30px;max-width:720px}}
.fn{{font-size:13px;vertical-align:super;font-style:normal}}
.margin{{font-size:15px;line-height:1.4;border-left:1px solid #cfc8b8;padding-left:20px}}
.margin p{{margin:0 0 18px}}
.cat{{width:1240px;margin:20px auto 60px;border-top:3px double;padding-top:24px}}
.cat h2{{text-align:center;letter-spacing:.24em;font-weight:500;font-size:17px;margin:0 0 18px}}
.cat .grid{{column-count:3;column-gap:50px;font-size:16px}}
.cat .grid p{{margin:0 0 8px;break-inside:avoid}}
.notes{{border-top:1px solid;width:240px;margin-top:40px}}
"""
    body = f"""{switch()}
<div class="w">
 <div class="main">
  <h1><span class="fg"><i>2</i>S</span>tephen <span class="fg"><i>1</i>M</span>ayhew</h1>
  <p class="lead">Violinist in <span class="lining">Pittsburgh</span>: concerts, chamber music and teaching.<span class="fn">1)</span></p>
  <svg width="720" height="40" viewBox="0 0 720 40" aria-hidden="true" style="display:block;margin:-6px 0 4px"><path d="M20 30 C 200 -4, 520 -4, 700 30" fill="none" stroke="{INK}" stroke-width="1.4" stroke-dasharray="7 6"/></svg>
  <div style="display:grid;grid-template-columns:280px 1fr;gap:36px">
   <img src="{PHOTO}" alt="Portrait of Stephen Mayhew" style="width:280px;filter:grayscale(1)">
   <div style="font-size:19px"><p style="margin-top:0">{BIO_EN}<span class="fn">2)</span></p><p>{VOICE}</p>
    <p style="margin-top:20px">{svg("theme", 30)}</p></div>
  </div>
  <h2 style="font-weight:500;font-size:26px;margin:44px 0 8px">Upcoming<span class="fn">3)</span></h2>
  {"".join(f"<p style='margin:6px 0;font-size:19px'><span class='lining'>{d}</span> &middot; {v} &middot; <i>{w}</i></p>" for d,v,w in CONCERTS)}
  <h2 style="font-weight:500;font-size:26px;margin:34px 0 8px">Listen</h2>
  {"".join(f"<p style='margin:6px 0;font-size:19px'>{t}, <i>{c}</i> &middot; {m}</p>" for t,c,m in RECORDINGS)}
  <h2 style="font-weight:500;font-size:26px;margin:34px 0 8px">Contact</h2><p style="font-size:19px">{TEACH} {EMAIL}</p>
  <div class="notes"></div>
  <p style="font-size:14px;margin:6px 0">1) Square brackets mark editorial additions still to be supplied from the sources.</p>
  <p style="font-size:14px;margin:6px 0">2) Source A: Terre Haute Symphony Orchestra, <span class="lining">2005&ndash;2012</span>. Source B: Rose-Hulman, minor in music, <span class="lining">2012</span>.</p>
  <p style="font-size:14px;margin:6px 0">3) Dates follow the performers&rsquo; announcements; none supplied yet.</p>
 </div>
 <aside class="margin">
  <p><b>Fingering</b> above the name follows the editor: 1 on M, 2 on S.</p>
  <p><b>Dashed slur:</b> editorial; connects the name to its biography.</p>
  <p><b>Theme</b>: {CIPHER_NOTE}</p>
  <p>{photo_slot("100%","200px")}</p>
 </aside>
</div>
<section class="cat">
 <h2>EDITION MAYHEW &middot; VERZEICHNIS &middot; CATALOGUE</h2>
 <div class="grid">
  <p><b>SM 1</b> [Repertoire: composer, work]</p><p><b>SM 2</b> [Repertoire: composer, work]</p><p><b>SM 3</b> [Repertoire: composer, work]</p>
  <p><b>SM 4</b> [Chamber music: work, ensemble]</p><p><b>SM 5</b> [Chamber music: work, ensemble]</p><p><b>SM 6</b> [Orchestral: Terre Haute Symphony Orchestra, <span class="lining">2005&ndash;2012</span>]</p>
 </div>
 <p style="font-size:13px;margin-top:20px">{COPY}</p>
</section>"""
    return page("Mayhew: Violin (Urtext) · 10 Apparatus", css, body)

OPTS = [opt01, opt02, opt03, opt04, opt05, opt06, opt07, opt08, opt09, opt10]
if ONLY:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "violin.html").write_text(OPTS[int(ONLY) - 1]())
    print("wrote violin.html from option", ONLY)
    sys.exit()
for i, f in enumerate(OPTS, 1):
    d = OUT / f"opt{i:02d}"
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(f())
print("wrote", len(OPTS))
