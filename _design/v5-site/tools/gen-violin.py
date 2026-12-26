#!/usr/bin/env python3
"""Shortlisted Urtext-edition options (01, 02, 03, 04, 09) for the violin side. usage: gen4.py OUT_DIR ASSET_PREFIX RESEARCH_HREF"""
import os, re, sys
from pathlib import Path
import sys as _sys, pathlib as _pl; _sys.path.insert(0, str(_pl.Path(__file__).resolve().parent))
import corner as CORNER
from notes_data import MUSIC_POSTS
NOTES = os.environ.get("NOTES", "notes.html")   # the shared blog

HERE = Path(__file__).parent
OUT, ASSETS, RESEARCH = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
HOME = sys.argv[4] if len(sys.argv) > 4 else None   # optional link to the main site
ONLY = sys.argv[5] if len(sys.argv) > 5 else None   # write just this option as OUT/violin.html
PHOTO = f"{ASSETS}/portrait.jpg"

def svg(name, h, extra=""):
    s = (HERE / "svg" / MUSIC / f"{name}.svg").read_text()
    s = re.sub(r"calc\(\d+px \*", f"calc({h}px *", s, count=1)
    if extra:
        s = s.replace('style="', f'style="{extra};', 1)
    return s

# Real music only: every excerpt is quoted exactly from a public-domain work (see engrave.sh for sources).
MUSIC = os.environ.get("MUSIC", "faure")
PIECES = {
 "faure": dict(
   title="Après un rêve", short="Fauré, <i>Après un rêve</i>",
   credit="Gabriel Fauré, <i>Après un rêve</i>, Op. 7 No. 1 (1877), words by Romain Bussine. The voice part, an octave lower, in alto clef.",
   head="bars 2&ndash;4", system="bars 5&ndash;15",
   sec=dict(up=("Reviens, reviens, radieuse", "bars 38&ndash;42"),
            bio=("Je rêvais le bonheur, ardent mirage", "bars 5&ndash;8"),
            listen=("Tes yeux étaient plus doux, ta voix pure et sonore", "bars 9&ndash;11"),
            contact=("Je t&rsquo;appelle, ô nuit", "bars 34&ndash;38")),
   lyric=True),
 "bach": dict(
   title="Sonata I", short="Bach, Sonata No. 1, BWV 1001",
   credit="J. S. Bach, Sonata No. 1 in G minor for solo violin, BWV 1001, after the Bach-Gesellschaft edition (1879), with Bach&rsquo;s one-flat key signature.",
   head="Adagio, bars 1&ndash;2", system="Presto, bars 1&ndash;24",
   sec=dict(up=("Presto", "bars 1&ndash;4"),
            bio=("Siciliana", "bar 1"),
            listen=("Fuga", "bars 1&ndash;2"),
            contact=("Fuga, third entry", "bars 3&ndash;4")),
   lyric=False),
}
PC = PIECES[MUSIC]
def lab(k):   # section label: a lyric line in italics, or a fugue term
    t = PC["sec"][k][0]
    return f"<i>{t}</i>" if PC["lyric"] else t
def credit(extra=""):
    return f'<p class="credit" style="font-size:14px;font-style:normal;opacity:.8;margin:6px 0 0">{PC["credit"]}{(" " + extra) if extra else ""}</p>'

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
# No computer science here: the day job lives on the research side.
BIO_EN = ("Stephen Mayhew is a violinist in Pittsburgh. From 2005 to 2012 he played with the Terre Haute Symphony Orchestra, "
          "and in 2012 he completed a minor in music at Rose-Hulman Institute of Technology. "
          "He is the founder, director and concertmaster of the Ascension Chamber Players, a string ensemble "
          "based at the Church of the Ascension in Pittsburgh. "
          "He plays a 2025 violin by Fieke Heineken and a 2022 viola by Edwin Halloran. "
          f"By day he is a <a href=\"{RESEARCH}\">computer scientist</a>.")
BIO_FR = ("Stephen Mayhew est violoniste et vit à Pittsburgh. De 2005 à 2012, il a joué au sein du Terre Haute Symphony Orchestra ; "
          "en 2012, il est diplômé du Rose-Hulman Institute of Technology (B.S. en informatique, mineure en musique). "
          "Le jour, il est ingénieur en apprentissage automatique chez Duolingo.")
VOICE = "[One sentence in your own voice: what you play, who you play with, and what draws you to it.]"
TEACH = "[How to get in touch about performances.]"   # Stephen does not teach
EMAIL = "[email address]"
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
  <div class="work">Concerts &middot; Chamber music &middot; Recordings</div>
  <div class="inst">CONCERTS &middot; MUSIQUE DE CHAMBRE &middot; ENREGISTREMENTS</div>
  <div class="credits">Violin / Violon<br>Fingering and bowing / Doigtés et coups d&rsquo;archet<br><span class="sc">Stephen Mayhew</span></div>
 </div>
 <div class="foot"><span>EDITION MAYHEW</span><span>SM 1</span></div>
 <a class="open" href="#p1">Open &middot; Ouvrir</a>
</header>
<main>
 <section class="sheet" id="p1"><span class="folio l">II</span>
  <h2>Preface</h2><div class="tri">PREFACE &nbsp;&middot;&nbsp; PRÉFACE</div>
  <div style="display:grid;grid-template-columns:300px 1fr;gap:44px;align-items:start">
   <img src="{PHOTO}" alt="Portrait of Stephen Mayhew" style="width:300px;filter:grayscale(1) contrast(1.05)">
   <div><p style="margin-top:0">{BIO_EN}</p><p>{VOICE}</p><p style="font-size:16px">{photo_slot("100%","150px")}</p></div>
  </div>
 </section>
 <section class="sheet" id="p2"><span class="folio r">1</span>
  <h2>Concerts</h2><div class="tri">UPCOMING &nbsp;&middot;&nbsp; PROCHAINEMENT</div>
  {rows}
  <h2 style="margin-top:60px">Recordings</h2><div class="tri">LISTEN &nbsp;&middot;&nbsp; ÉCOUTER</div>
  {recs}
  <h2 style="margin-top:60px">Contact</h2><div class="tri">CONTACT</div>
  <p style="text-align:center">{TEACH}<br>{EMAIL}</p>
  <p class="copy">{COPY} &middot; Edition Mayhew SM 1 &middot; All rights reserved / Tous droits réservés</p>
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
 <div class="sub">for Violin &middot; pour violon</div>
 <div class="head"><span class="ded">[Dedication: to my teachers]</span><span class="comp">Violinist<br><span class="lining">Pittsburgh, PA</span></span></div>
 <div class="sys">{svg("theme", 46)}</div>
 <div class="sys" style="margin-top:22px">{svg("system3", 34)}</div>
 {credit(f"Above: {PC['head']}; {PC['system']}.")}
 <div style="display:grid;grid-template-columns:360px 1fr;gap:56px;margin-top:40px;align-items:start">
  <img src="{PHOTO}" alt="Portrait of Stephen Mayhew" style="width:360px;filter:grayscale(1)">
  <div style="font-size:20px"><p style="margin-top:0">{BIO_EN}</p><p>{VOICE}</p></div>
 </div>
 <div style="height:150px"></div>
 <div class="foot">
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
 <div class="tsub">Concerts &middot; chamber music &middot; <span class="lining">Pittsburgh, PA</span></div>
 <nav class="reh" aria-label="Rehearsal letters"><a href="#A" aria-label="A, upcoming">A</a><a href="#B" aria-label="B, biography">B</a><a href="#C" aria-label="C, listen">C</a><a href="#D" aria-label="D, contact">D</a></nav>
 <div style="display:flex;justify-content:center">{svg("theme", 40)}</div>
 <div style="text-align:center">{credit()}</div>
 <section id="A"><div class="sh"><span class="box">A</span><h2>Upcoming</h2><span class="tempo" style="font-weight:500">{lab("up")}</span></div>
  <div style="display:flex;align-items:center;gap:26px">{svg("rest8", 30)}<p class="cue" style="margin:0">Eight bars&rsquo; rest: [no concerts announced yet; dates to follow]</p></div>
  <div class="rows">{"".join(f"<div><span>{d}</span><span>{v} &middot; <i>{w}</i></span></div>" for d,v,w in CONCERTS)}</div></section>
 <section id="B"><div class="sh"><span class="box">B</span><h2>Biography</h2><span class="tempo" style="font-weight:500">{lab("bio")}</span></div>
  <div style="display:grid;grid-template-columns:220px 1fr;gap:28px"><img src="{PHOTO}" alt="Portrait of Stephen Mayhew" style="width:220px;filter:grayscale(1)">
  <div><p style="margin-top:0">{BIO_EN}</p><p class="cue">Cue: Terre Haute Symphony Orchestra, violins, <span class="lining">2005&ndash;2012</span>.</p><p>{VOICE}</p></div></div></section>
 <section id="C"><div class="sh"><span class="box">C</span><h2>Listen</h2><span class="tempo" style="font-weight:500">{lab("listen")}</span></div>
  {photo_slot("100%","180px","[performance photo or recording still]")}
  <div class="rows">{"".join(f"<div><span>{m}</span><span>{t} &middot; <i>{c}</i></span></div>" for t,c,m in RECORDINGS)}</div></section>
 <section id="D"><div class="sh"><span class="box">D</span><h2>Contact</h2><span class="tempo" style="font-weight:500">{lab("contact")}</span></div><p>{TEACH}<br>{EMAIL}</p></section>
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
    ents = [("#up", "Upcoming", "Prochainement", "inc-upcoming", "1"),
            ("#bio", "Biography", "Biographie", "inc-bio", "4"),
            ("#listen", "Listen", "Écouter", "inc-listen", "7"),
            ("#contact", "Contact", "Contact", "inc-contact", "10")]
    rows = "".join(f'<a class="e" href="{h}"><span class="t">{a}<i>{b}</i></span><span class="inc">{svg(s, 24)}</span><span class="p">{p}</span></a>' for h, a, b, s, p in ents)
    body = f"""{switch()}
<div class="c">
 <h1>STEPHEN MAYHEW</h1><div class="who">VIOLIN &middot; VIOLON</div>
 <div class="hd"><span>CONTENTS &middot; TABLE DES MATIÈRES</span><span>Page</span></div>
 <a class="e" href="#bio"><span class="t">Preface<i>Préface</i></span><span class="inc">{svg("theme", 22)}</span><span class="p">III</span></a>
 {rows}
 {credit("Incipits, in order: " + "; ".join(f"{PC['sec'][k][0]} ({PC['sec'][k][1]})" for k in ("up", "bio", "listen", "contact")) + ".")}
</div>
<div class="int">
 <section id="up"><h2>1 &nbsp;Upcoming</h2>{"".join(f"<p style='margin:8px 0'><span class='lining'>{d}</span> &nbsp; {v}<br><i>{w}</i></p>" for d,v,w in CONCERTS)}</section>
 <section id="bio"><h2>4 &nbsp;Biography</h2><img src="{PHOTO}" alt="Portrait of Stephen Mayhew" style="width:180px;float:left;margin:4px 20px 8px 0;filter:grayscale(1)"><p style="margin-top:0">{BIO_EN}</p><p>{VOICE}</p></section>
 <section id="listen"><h2>7 &nbsp;Listen</h2>{"".join(f"<p style='margin:8px 0'>{t} <span style='float:right'>{m}</span><br><i>{c}</i></p>" for t,c,m in RECORDINGS)}</section>
 <section id="contact"><h2>10 &nbsp;Contact</h2><p>{TEACH}</p><p>{EMAIL}</p><p style="font-size:13px;margin-top:40px">{COPY} &middot; Edition Mayhew SM 4</p></section>
</div>"""
    return page("Mayhew: Violin (Urtext) · 04 Contents", css, body)

# ================================================================== 09 one piece, section by section
def opt09():
    css = f"""
body{{background:{PAPER}}}
.w{{width:1120px;margin:0 auto;padding:80px 0 60px}}
h1{{text-align:center;font-weight:500;font-size:48px;margin:0;line-height:1.1}}
.over{{text-align:center;font-size:20px;font-style:italic;margin:10px 0 2px}}
.comp{{text-align:right;font-size:18px;margin:18px 0 0}}
.th{{display:flex;justify-content:center;margin:24px 0 8px}}
.var{{display:grid;grid-template-columns:330px 1fr;gap:50px;padding:34px 0;border-top:1px solid #d6cfbf}}
.var h2{{font-weight:500;font-size:23px;margin:0;line-height:1.2}} .var .tempo{{font-size:15px;margin:4px 0 14px}}
"""
    vs = [(lab("up"), "Upcoming", PC["sec"]["up"][1], "inc-upcoming", "".join(f"<p style='margin:6px 0'><span class='lining'>{d}</span> &middot; {v} &middot; <i>{w}</i></p>" for d,v,w in CONCERTS)),
          (lab("bio"), "Biography", PC["sec"]["bio"][1], "inc-bio", f"<div style='display:grid;grid-template-columns:200px 1fr;gap:26px'><img src='{PHOTO}' alt='Portrait of Stephen Mayhew' style='width:200px;filter:grayscale(1)'><div><p style='margin-top:0'>{BIO_EN}</p><p>{VOICE}</p></div></div>"),
          (lab("listen"), "Listen", PC["sec"]["listen"][1], "inc-listen", photo_slot("100%","150px") + "".join(f"<p style='margin:6px 0'>{t}, <i>{c}</i> <span style='float:right'>{m}</span></p>" for t,c,m in RECORDINGS)),
          (lab("contact"), "Contact", PC["sec"]["contact"][1], "inc-contact", f"<p style='margin-top:0'>{TEACH}</p><p>{EMAIL}</p>")]
    blocks = "".join(f'<section class="var"><div><h2>{n}</h2><div class="tempo">{t}</div>{svg(s, 26)}</div><div><h2 style="font-size:22px;margin-bottom:10px">{h}</h2>{b}</div></section>' for n, h, t, s, b in vs)
    body = f"""{switch()}
<div class="w">
 <h1>{PC["title"]}</h1>
 <div class="comp">Stephen Mayhew<br><span style="font-size:15px">Violin &middot; <span class="lining">Pittsburgh, PA</span></span></div>
 <div class="th">{svg("theme", 46)}</div>
 <div style="text-align:center">{credit(PC["head"] + ".")}</div>
 <div style="height:30px"></div>
 {blocks}
 <p style="font-size:13px;margin-top:30px">{COPY} &middot; Edition Mayhew SM 9</p>
</div>"""
    return page("Mayhew: Violin (Urtext) · 09 " + PC["title"], css, body)


# ------------------------------------------------------------------ round 5: new home-page ideas (11-15)
# No "Upcoming": few concerts are announced. Photos, biography, recordings, contact.
VIDEO = "YqLzZbpvyS8"   # Stephen plays Telemann, Fantasia No. 10 in D major, TWV 40:23 (confirmed; posted by David McWilliams)
VIDEO_CAP = ("G. P. Telemann, Fantasia No. 10 in D major for violin without bass, TWV 40:23: "
             "<i>Presto</i>, <i>Largo</i>, <i>Allegro</i>. Stephen Mayhew, violin. [Year, venue.]")
# Ascension Chamber Players, 1 November 2025, Church of the Ascension (Oakland, Pittsburgh). All three
# videos are on Stephen's channel (posted 13 Dec 2025); details from their descriptions.
CONCERT_HEAD = "With the Ascension Chamber Players, Church of the Ascension, Pittsburgh, 1 November 2025."
CONCERT = [
    ("khWvLYPPA_I", "Grieg, Holberg Suite, Ascension Chamber Players",
     "E. Grieg, <i>From Holberg&rsquo;s Time</i> (Holberg Suite), Op. 40."),
    ("O28G4jCo_Xs", "Bach, Concerto for Two Violins, BWV 1043, Ascension Chamber Players",
     "J. S. Bach, Concerto for Two Violins in D minor, BWV 1043. William Mayhew and Stephen Mayhew, soloists."),
    ("q79y8BjuflM", "Chris Massa, 3 Arguments, Ascension Chamber Players",
     "Chris Massa, <i>3 Arguments</i>: Galileo, Darwin, Lincoln."),
]
# Stephen's SoundCloud album: Bach, Cello Suite No. 1 on viola, recorded at home
# (https://soundcloud.com/stephen-mayhew-783898183/sets/bach-cello-suite-no-1-in-g; playlist id from SoundCloud's oEmbed).
ALBUM_URL = "https://soundcloud.com/stephen-mayhew-783898183/sets/bach-cello-suite-no-1-in-g"
ALBUM_PLAYER = ("https://w.soundcloud.com/player/?url=https%3A//api.soundcloud.com/playlists/2251699991"
                "&color=%235f7d90&auto_play=false&hide_related=true&show_comments=false&show_user=true&show_reposts=false&show_teaser=false&visual=false")
ALBUM_CAP = "J. S. Bach, Cello Suite No. 1 in G major, BWV 1007, played on viola. Recorded at home."
LINKS = [("YouTube", "https://www.youtube.com/@mayhewsw"), ("SoundCloud", "https://soundcloud.com/stephen-mayhew-783898183"), ("[Other recordings]", "#")]
INC = {"notes": "inc-upcoming", "bio": "inc-bio", "listen": "inc-listen", "contact": "inc-contact"}
PSEC = lambda k: PC["sec"]["up" if k in ("photos", "notes") else k]
# Blog posts on music (a Jekyll category on the real site). Titles in [brackets] are placeholders.
POSTS = [("[Date]", "Why the viola should be in a different clef", "[One line: the outrageous idea, in brief.]"),
         ("[Date]", "Every Golden Scale",
          "An iPad and iPhone app that plays scales and arpeggios along with you, for intonation practice. "
          "<a href='https://apps.apple.com/us/app/every-golden-scale/id6804267323'>App Store</a>.")]
def plab(k):
    t = PSEC(k)[0]
    return f"<i>{t}</i>" if PC["lyric"] else t
SECS = [("bio", "Biography", "Biographie"), ("listen", "Listen", "Écouter"), ("notes", "Notes", "Notes"),
        ("contact", "Contact", "Contact")]
def body_of(k):
    if k == "photos":
        return ("<div class='ph'>" + "".join(f"<img src='{ASSETS}/{f}' alt='{a}'>" for f, a in PHOTOS)
                + "".join(f"<div class='slot'>[photo {i}]</div>" for i in range(len(PHOTOS) + 1, 5)) + "</div>")
    if k == "bio":
        # No portrait here: the hero already carries a large photo.
        return (f"<div class='bio'><div><p style='margin-top:0'>{BIO_EN}</p><p>{VOICE}</p></div></div>"
                f"<div style='margin-top:26px'>{body_of('photos')}</div>")
    if k == "notes":   # the newest music posts from the shared blog, then a way into it
        def row(p):
            dek = f"<span class=dek>{p['excerpt']}</span>" if p["excerpt"] else ""
            return f"<div class='post'><span class='d lining'>{p['date']}</span><a class='pt' href='{p['url']}'>{p['title']}</a>{dek}</div>"
        return ("".join(row(p) for p in MUSIC_POSTS[:3])
                + f"<p class='allnotes'><a href='{NOTES}#music'>All notes &rarr;</a></p>")
    if k == "listen":
        def yt(vid, title):
            return (f"<div class='vid'><iframe src='https://www.youtube-nocookie.com/embed/{vid}' loading='lazy' "
                    f"title='{title}' allow='encrypted-media; picture-in-picture' referrerpolicy='strict-origin-when-cross-origin' allowfullscreen></iframe></div>")
        lead, *pair = CONCERT
        return (f"<p class='concert'>{CONCERT_HEAD}</p>"
                f"{yt(lead[0], lead[1])}<p class='vcap'>{lead[2]}</p>"
                "<div class='pair'>" + "".join(f"<div>{yt(v, t)}<p class='vcap'>{c}</p></div>" for v, t, c in pair) + "</div>"
                f"<div class='solo'>{yt(VIDEO, 'Telemann, Fantasia No. 10 in D major, played by Stephen Mayhew')}"
                f"<p class='vcap'>{VIDEO_CAP}</p></div>"
                f"<div class='album'><iframe src='{ALBUM_PLAYER}' loading='lazy' title='Bach, Cello Suite No. 1, played on viola by Stephen Mayhew (SoundCloud)' "
                f"allow='autoplay; encrypted-media'></iframe></div>"
                f"<p class='vcap'>{ALBUM_CAP}</p>"
                f"<p class='links'>{' &middot; '.join(f'<a href={chr(39)}{u}{chr(39)}>{t}</a>' for t, u in LINKS)}</p>")
    return f"<p style='margin-top:0'>{TEACH}</p><p>{EMAIL}</p>"
COMMON = """
.ln{margin:6px 0}
.bio{max-width:680px}
.ph{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:0 0 10px} .ph img,.ph .slot{width:100%;aspect-ratio:4/5;object-fit:cover}
.ph img{filter:grayscale(1)} .ph .slot{border:1px solid currentColor;display:flex;align-items:center;justify-content:center;font-style:italic;opacity:.6}
.vid{position:relative;aspect-ratio:16/9;max-width:820px} .vid iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.vcap{font-size:16px;margin:10px 0 4px}
.concert{font-style:italic;margin:0 0 14px}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:20px;max-width:820px;margin-top:24px} .pair .vcap{font-size:15px}
.solo{margin-top:40px}
@media(max-width:640px){.pair{grid-template-columns:1fr}}
.album{max-width:820px;margin-top:36px} .album iframe{display:block;width:100%;height:352px;border:0}
.post{display:grid;grid-template-columns:110px 1fr;column-gap:18px;padding:10px 0;border-bottom:1px solid #ddd6c7;text-decoration:none}
.post .pt{font-size:21px;text-decoration:none} .post .dek{grid-column:2;font-style:italic;font-size:16px;opacity:.8} .post .pt:hover{text-decoration:underline} .links{font-size:17px;letter-spacing:.03em}
"""

# ================================================================== 11 blue edition: the cover colour carries the page
def opt11():
    css = COMMON + f"""
body{{background:{BLUE}}}
.panel{{width:880px;margin:90px auto 70px;background:#f3efe4;padding:64px 80px 56px;color:#0e1418}}
.top{{display:flex;justify-content:space-between;font-size:14px;letter-spacing:.22em}}
h1{{text-align:center;font-weight:500;font-size:54px;letter-spacing:.14em;margin:44px 0 4px;padding-left:.14em}}
.inst{{text-align:center;font-size:17px;letter-spacing:.3em;padding-left:.3em}}
.rule{{width:120px;border-top:1px solid;margin:34px auto}}
.head{{display:flex;justify-content:center}}
.cr{{text-align:center}}
nav.toc{{display:flex;justify-content:center;gap:34px;margin:40px 0 10px;font-size:18px;letter-spacing:.06em}}
nav.toc a{{text-decoration:none;border-bottom:1px solid transparent}} nav.toc a:hover{{border-color:currentColor}}
section{{border-top:1px solid #cfc8b8;padding:30px 0 8px;margin-top:30px}}
section h2{{font-weight:500;font-size:26px;margin:0}} section .fr{{font-style:italic;font-size:16px;opacity:.75;margin-bottom:14px}}
.foot{{display:flex;justify-content:space-between;font-size:13px;letter-spacing:.12em;margin-top:46px}}
"""
    secs = "".join(f'<section id="{k}"><h2>{en}</h2><div class="fr">{fr}</div>{body_of(k)}</section>' for k, en, fr in SECS)
    body = f"""{switch(dark=True)}
<div class="panel">
 <div class="top"><span>URTEXT</span><span>EDITION MAYHEW</span></div>
 <h1>STEPHEN MAYHEW</h1>
 <div class="inst">VIOLIN</div>
 <div class="rule"></div>
 <div class="head">{svg("theme", 40)}</div>
 <div class="cr">{credit(PC["head"] + ".")}</div>
 <nav class="toc" aria-label="Sections">{"".join(f'<a href="#{k}">{en}</a>' for k, en, _ in SECS)}</nav>
 {secs}
 <div class="foot"><span>{COPY}</span><span>SM 11</span></div>
</div>"""
    return page("Mayhew: Violin (Urtext) · 11 Blue edition", css, body)

# ================================================================== 12 movements: the site laid out as a work
def opt12():
    css = COMMON + f"""
body{{background:{PAPER}}}
.w{{width:1060px;margin:0 auto;padding:90px 0 60px}}
header{{display:grid;grid-template-columns:1fr auto;align-items:end;border-bottom:2px solid;padding-bottom:16px}}
h1{{font-weight:500;font-size:64px;margin:0;line-height:1}}
.who{{text-align:right;font-size:18px;line-height:1.35}}
.mv{{display:grid;grid-template-columns:90px 1fr;gap:20px;padding:34px 0;border-bottom:1px solid #d8d1c2}}
.num{{font-size:44px;font-weight:500;line-height:1}}
.mv h2{{font-weight:500;font-size:30px;margin:0;display:flex;gap:16px;align-items:baseline}}
.mv h2 .lab{{font-size:20px;opacity:.8}} .mv h2 .bars{{font-size:14px;opacity:.6;margin-left:auto}}
.mv .inc{{margin:14px 0 16px}}
"""
    roman = ["I", "II", "III", "IV"]
    mvs = "".join(f'<section class="mv" id="{k}"><div class="num">{roman[i]}</div><div><h2>{en}<span class="lab">{plab(k)}</span><span class="bars">{PSEC(k)[1]}</span></h2>'
                  f'<div class="inc">{svg(INC[k], 34)}</div>{body_of(k)}</div></section>' for i, (k, en, _) in enumerate(SECS))
    body = f"""{switch()}
<div class="w">
 <header><h1>Stephen Mayhew</h1><div class="who">Violin<br><span class="lining">Pittsburgh, PA</span></div></header>
 {credit("Each movement opens with a passage from it.")}
 {mvs}
 <p style="font-size:13px;margin-top:30px">{COPY}</p>
</div>"""
    return page("Mayhew: Violin (Urtext) · 12 Movements", css, body)

# ================================================================== 13 thematic catalogue
def opt13():
    css = COMMON + f"""
body{{background:{PAPER}}}
.w{{width:1000px;margin:0 auto;padding:86px 0 60px}}
.t{{text-align:center}} .t h1{{font-weight:500;font-size:40px;letter-spacing:.08em;margin:0}}
.t .s{{font-size:18px;font-style:italic;margin-top:4px}}
.ent{{border-top:1px solid;margin-top:40px;padding-top:12px}}
.eh{{display:flex;align-items:baseline;gap:18px}} .eh b{{font-size:26px;font-weight:600}} .eh h2{{font-size:26px;font-weight:500;margin:0}}
.eh span{{margin-left:auto;font-size:15px}}
.inc{{margin:12px 0 10px}}
dl{{display:grid;grid-template-columns:150px 1fr;gap:4px 18px;font-size:17px;margin:8px 0 0}} dt{{font-variant:small-caps;letter-spacing:.06em}} dd{{margin:0}}
"""
    fields = {
      "notes": [("Writings", body_of("notes"))],
      "bio": [("Orchestral", "Terre Haute Symphony Orchestra, <span class='lining'>2005&ndash;2012</span>"),
              ("Study", "Minor in music, Rose-Hulman Institute of Technology, <span class='lining'>2012</span>"),
              ("Residence", "Pittsburgh, PA"), ("Note", BIO_EN + " " + VOICE)],
      "listen": [("Recording", body_of("listen"))],
      "contact": [("Engagements", TEACH), ("Address", EMAIL)],
    }
    ents = "".join(f'<section class="ent" id="{k}"><div class="eh"><b>SM {i + 1}</b><h2>{en}</h2><span>{PC["short"]}, {plab(k)}, {PSEC(k)[1]}</span></div>'
                   f'<div class="inc">{svg(INC[k], 30)}</div>'
                   f'<dl>{"".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in fields[k])}</dl></section>' for i, (k, en, _) in enumerate(SECS))
    body = f"""{switch()}
<div class="w">
 <div class="t"><h1>STEPHEN MAYHEW</h1><div class="s">Thematic catalogue of a violinist&rsquo;s work</div></div>
 {ents}
 {credit()}
 <p style="font-size:13px;margin-top:20px">{COPY}</p>
</div>"""
    return page("Mayhew: Violin (Urtext) · 13 Catalogue", css, body)

# ================================================================== 14 running staff
def opt14():
    css = COMMON + f"""
body{{background:{PAPER}}}
.hero{{padding:110px 56px 30px}}
.hero .sv{{width:100%}} .hero .sv svg{{width:100%!important;height:auto!important}}
.rh{{position:fixed;top:20px;left:28px;font-size:16px;letter-spacing:.16em;z-index:20}}
h1{{font-weight:500;font-size:44px;margin:30px 0 0 0;letter-spacing:.02em}}
.hero .cr{{max-width:900px}}
.sys{{display:grid;grid-template-columns:300px 1fr;gap:46px;padding:34px 56px;border-top:1px solid #ddd6c7}}
.sys .m h2{{font-weight:500;font-size:24px;margin:0 0 10px}} .sys .m .lab{{font-size:15px;opacity:.8;margin-bottom:8px}}
.sys .b{{max-width:720px}}
"""
    rows = "".join(f'<section class="sys" id="{k}"><div class="m"><h2>{en}</h2><div class="lab">{plab(k)}, {PSEC(k)[1]}</div>'
                   f'{svg(INC[k], 22)}</div><div class="b">{body_of(k)}</div></section>' for k, en, _ in SECS)
    body = f"""{switch()}
<div class="rh">STEPHEN MAYHEW &middot; VIOLIN</div>
<header class="hero"><div class="sv">{svg("theme", 60)}</div><h1>Stephen Mayhew</h1><div class="cr">{credit(PC["head"] + ".")}</div></header>
{rows}
<p style="font-size:13px;padding:20px 56px">{COPY}</p>"""
    return page("Mayhew: Violin (Urtext) · 14 Running staff", css, body)

# ================================================================== 15 one bar on blue
PHOTOS = [("violin-portrait.jpg", "Stephen Mayhew holding his violin and bow")]   # the photo strip under the biography; more to come

HERO_CREDIT = {"bach": "J. S. Bach, Sonata No. 1 in G minor for solo violin, BWV 1001",
               "faure": "Gabriel Faur&eacute;, <i>Apr&egrave;s un r&ecirc;ve</i>, Op. 7 No. 1"}

def opt15():
    css = COMMON + f"""
body{{background:{PAPER}}}
.hero{{background:{BLUE};height:100vh;min-height:640px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#f3efe4;position:relative}}
.hero .bar svg, .hero .bar svg *{{fill:#f3efe4;stroke:#f3efe4;color:#f3efe4}}
.hero h1{{font-weight:500;font-size:30px;letter-spacing:.42em;padding-left:.42em;margin:46px 0 6px}}
.hero .s{{font-size:16px;letter-spacing:.24em;padding-left:.24em;opacity:.85}}
{CORNER.CSS}
{CORNER.HERO_CSS}
{CORNER.PHOTO_CSS}
{CORNER.FOOTER_CSS}
.allnotes{{margin:16px 0 0;font-size:18px}} .allnotes a{{text-decoration:none}} .allnotes a:hover{{text-decoration:underline;text-underline-offset:4px}}
.hero .cr{{position:absolute;bottom:26px;left:0;right:0;text-align:center}} .hero .cr p{{color:#f3efe4;opacity:.75}}
.w{{max-width:860px;margin:0 auto;padding:60px 20px}}
section{{padding:26px 0;border-bottom:1px solid #ddd6c7}} section h2{{font-weight:500;font-size:26px;margin:0 0 12px}}
@media(max-width:640px){{.hero .bar{{width:100%;padding:0 34px}} .hero .bar svg{{width:100%!important;height:auto!important}}
 .hero h1{{font-size:22px;margin-top:34px}} .hero .s{{letter-spacing:.14em;font-size:14px}} .hero .cr{{left:16px;right:16px}}
 .bio{{grid-template-columns:1fr}} .ph{{grid-template-columns:repeat(2,1fr)}} .post{{grid-template-columns:1fr}} .post .dek{{grid-column:1}}}}
"""
    secs = "".join(f'<section id="{k}"><h2>{en}</h2>{body_of(k)}</section>' for k, en, _ in SECS)
    body = f"""{CORNER.corner(HOME, ASSETS, "music", "#", RESEARCH)}
<header class="hero">{CORNER.hero_photo(ASSETS + "/violin-blue.jpg", "Stephen Mayhew with his violin", "40% 6%", "30% 4%")}<div class="bar"><a class="src" href="https://imslp.org/wiki/Violin_Sonata_No.1_in_G_minor,_BWV_1001_(Bach,_Johann_Sebastian)" title="Bach, Sonata No. 1 in G minor, BWV 1001: free scores on IMSLP">{svg("hero", 60)}</a></div>
<!-- {HERO_CREDIT[MUSIC]} -->
 <h1>STEPHEN MAYHEW</h1><div class="s">Musician</div>
 {CORNER.jump([(k, en) for k, en, _ in SECS])}</header>
<!-- {"Notes from the Mutopia Project edition (CC BY-SA 4.0) of the Bach-Gesellschaft score (1879), Adagio bar 1." if MUSIC == "bach" else "Notes from the Mutopia Project edition (CC0) of the Choudens print (1880), bars 2-3."} -->
<div class="w">{secs}</div>
{CORNER.footer("music", "#", RESEARCH, NOTES)}
{CORNER.JS}"""
    return page("Mayhew: Violin (Urtext) · 15 One bar", css, body)

OPTS = {1: opt01, 2: opt02, 3: opt03, 4: opt04, 9: opt09, 11: opt11, 12: opt12, 13: opt13, 14: opt14, 15: opt15}  # shortlist; 05-08 and 10 were rejected
if ONLY:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "violin.html").write_text(OPTS[int(ONLY)]())
    print("wrote violin.html from option", ONLY)
    sys.exit()
for i, f in OPTS.items():
    d = OUT / f"opt{i:02d}"
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(f())
print("wrote", len(OPTS))
