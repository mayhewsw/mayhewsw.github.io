#!/usr/bin/env python3
"""Research page as a companion to violin option 15: one equation set large in cream on red,
the way the violin page sets one bar of Bach on blue.

usage: gen-research-red.py REPO OUT.html ASSET_PREFIX VIOLIN_HREF [HOME_HREF]

Content (publications, posts, bio facts) comes from gen-research.py, which is run in a
scratch directory so that its own outputs are not touched.
"""
import runpy, sys, tempfile
from pathlib import Path

REPO, OUT, ASSETS, VIOLIN = sys.argv[1], Path(sys.argv[2]), sys.argv[3], sys.argv[4]
HOME = sys.argv[5] if len(sys.argv) > 5 else None
here = Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as td:
    argv, sys.argv = sys.argv, ["gen-research.py", REPO, td, ASSETS, VIOLIN] + ([HOME] if HOME else [])
    import contextlib, io
    with contextlib.redirect_stdout(io.StringIO()):
        R = runpy.run_path(str(here / "gen-research.py"))
    sys.argv = argv
E, bib, order, posts, SITE = R["E"], R["bib"], R["order"], R["posts"], R["SITE"]
tex_title, authors_str, venue_of, human_date = R["tex_title"], R["authors_str"], R["venue_of"], R["human_date"]
import re

RED = "#8f3b37"      # companion to the violin page's blue-grey #5f7d90: same weight, other hue
CREAM = "#f3efe4"
INK = "#16181a"
PAPER = "#fbf8f1"

# Scaled dot-product attention, Eq. (1) of Vaswani et al. (2017), set in HTML so it can share the page's type.
EQ = """<div class="eq" role="math" aria-label="Attention of Q, K, V equals softmax of Q K transpose over the square root of d sub k, times V">
<span class="g"><span class="op">Attention</span><span class="p">(</span><i>Q</i><span class="c">,</span><i>K</i><span class="c">,</span><i>V</i><span class="p">)</span>
<span class="rel">=</span></span>
<span class="g"><span class="op">softmax</span><span class="big">(</span><span class="frac"><span class="num"><i>QK</i><sup>T</sup></span><span class="den"><span class="rad">&radic;</span><span class="ol"><i>d</i><sub><i>k</i></sub></span></span></span><span class="big">)</span><i>V</i></span>
</div>"""
EQ_CREDIT = ("Scaled dot-product attention, Eq. (1) of A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, "
             "&#321;. Kaiser and I. Polosukhin, &ldquo;Attention Is All You Need,&rdquo; NeurIPS 2017.")

ABOUT = ("Stephen Mayhew is a machine learning engineer at Duolingo in Pittsburgh. He received his PhD in computer science from the "
         "University of Pennsylvania in 2019, advised by Dan Roth, with a thesis on low-resource named entity recognition. His research covers "
         "natural language processing, especially named entity recognition, transliteration, and multilingual and cross-lingual methods for "
         "languages with little data. Before Duolingo he worked at the University of Illinois, Microsoft Research, MIT Lincoln Laboratory and "
         f"Johns Hopkins University. He also plays the violin: see <a href=\"{VIOLIN}\">violin</a>.")

def pub(k):
    e = bib[k]
    au = authors_str(re.split(r"\s+and\s+", e["author"])).rstrip(".")
    au = re.sub(r"\s+and\s+and\s+", " and ", au)
    au = E(au).replace("Stephen Mayhew", "<b>Stephen Mayhew</b>").replace("S. Mayhew", "<b>S. Mayhew</b>")
    t = E(tex_title(e["title"]))
    t = f'<a href="{E(e["url"])}">{t}</a>' if e.get("url") else t
    v = venue_of(e)
    return f'<li><span class="y lining">{e["year"]}</span><span><span class="t">{t}</span><span class="m">{au}. <i>{E(v)}</i></span></span></li>'

pubs = sorted(order, key=lambda k: (-int(bib[k]["year"]), order.index(k)))
N_POSTS = 8
def post_row(p):
    dek = f'<span class="m">{E(p["excerpt"])}</span>' if p["excerpt"] else ""
    return (f'<li><span class="y lining">{E(p["date"][:4])}</span><span><a class="t" href="{E(SITE + p["url"])}">{E(p["title"])}</a>'
            f'{dek}</span></li>')

home = f'<a href="{HOME}" title="Home">&larr; home</a><span aria-hidden="true" style="margin-right:10px"></span>' if HOME else ""
nav = f'<nav class="sw" aria-label="Side">{home}<a href="{VIOLIN}">violin</a><span aria-hidden="true">|</span><b aria-current="page">research</b></nav>'

CSS = f"""
*{{box-sizing:border-box}} html,body{{margin:0}}
body{{background:{PAPER};font-family:"EB Garamond",Garamond,"Times New Roman",serif;color:{INK};font-size:19px;line-height:1.45;font-variant-numeric:oldstyle-nums proportional-nums}}
a{{color:inherit}} .lining{{font-variant-numeric:lining-nums tabular-nums}}
.sw{{position:fixed;top:18px;right:26px;z-index:20;font-size:16px;letter-spacing:.04em;display:flex;gap:2px;align-items:center;color:{CREAM};mix-blend-mode:normal}}
.sw a,.sw b{{padding:6px 9px;text-decoration:none}} .sw b{{font-weight:600}} .sw a{{opacity:.75}} .sw a:hover{{opacity:1}}
.hero{{background:{RED};height:100vh;min-height:640px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:{CREAM};position:relative;padding:0 20px}}
.eq{{font-size:clamp(22px,2.9vw,42px);display:flex;align-items:center;flex-wrap:wrap;justify-content:center;gap:0 .12em;line-height:1;white-space:nowrap}}
.eq .g{{display:inline-flex;align-items:center;white-space:nowrap}} .eq i{{font-style:italic}} .eq .op{{margin-right:.04em}} .eq .rel{{margin:0 .3em}} .eq .p{{margin:0 .02em}} .eq .c{{margin:0 .22em 0 .02em}}
.eq .big{{font-size:2.1em;font-weight:400;line-height:.8;transform:scaleX(.7);margin:0 -.04em}}
.eq .frac{{display:inline-flex;flex-direction:column;align-items:center;margin:0 .1em;font-size:.86em}}
.eq .num{{padding:0 .15em .1em;border-bottom:.045em solid currentColor}} .eq .den{{padding-top:.08em;display:flex;align-items:flex-start}}
.eq .rad{{font-size:1.05em;line-height:1;position:relative;top:.02em}} .eq .ol{{border-top:.045em solid currentColor;padding:.04em .16em 0 .04em;margin:.035em 0 0 -.07em}}
.eq sup{{font-size:.6em;vertical-align:.7em;margin-left:.03em}} .eq sub{{font-size:.6em;vertical-align:-.25em}}
.hero h1{{font-weight:500;font-size:30px;letter-spacing:.42em;padding-left:.42em;margin:72px 0 6px;text-align:center}}
.hero .s{{font-size:16px;letter-spacing:.24em;padding-left:.24em;opacity:.85;text-align:center}}
.hero .cr{{position:absolute;bottom:26px;left:20px;right:20px;text-align:center;font-size:14px;opacity:.75}}
.w{{max-width:860px;margin:0 auto;padding:60px 20px}}
section{{padding:26px 0;border-bottom:1px solid #ddd6c7}} section h2{{font-weight:500;font-size:26px;margin:0 0 12px}}
.bio{{display:grid;grid-template-columns:190px 1fr;gap:26px;align-items:start}} .bio img{{width:190px;filter:grayscale(1)}}
.bio p{{margin-top:0}}
ol.l{{list-style:none;padding:0;margin:0}} ol.l li{{display:grid;grid-template-columns:70px 1fr;column-gap:18px;padding:9px 0;border-bottom:1px solid #ebe5d8}}
ol.l .t{{display:block;font-size:20px;line-height:1.3;text-decoration:none}} ol.l a.t:hover,ol.l .t a:hover{{text-decoration:underline}} ol.l .t a{{text-decoration:none}}
ol.l .m{{display:block;font-size:16px;opacity:.8;margin-top:2px}} ol.l .y{{opacity:.7;padding-top:2px}}
details summary{{cursor:pointer;margin-top:14px;font-style:italic}}
.links a{{margin-right:18px}}
@media(max-width:640px){{.bio{{grid-template-columns:1fr}} ol.l li{{grid-template-columns:48px 1fr}} .hero h1{{font-size:22px}} .eq{{font-size:7.4vw;flex-direction:column;gap:.15em}} .hero .s{{letter-spacing:.14em;font-size:14px}}}}
"""

posts_html = "".join(post_row(p) for p in posts[:N_POSTS])
more_posts = "".join(post_row(p) for p in posts[N_POSTS:])
body = f"""{nav}
<header class="hero">{EQ}<h1>STEPHEN MAYHEW</h1><div class="s">MACHINE LEARNING &middot; PITTSBURGH</div>
 <div class="cr">{EQ_CREDIT}</div></header>
<div class="w">
<section id="about"><h2>About</h2><div class="bio"><img src="{ASSETS}/biopic-square-best.jpg" alt="Portrait of Stephen Mayhew"><div><p>{ABOUT}</p>
<p class="links"><a href="https://github.com/mayhewsw">GitHub</a><a href="https://scholar.google.com/citations?user=-uLaJq4AAAAJ">Google Scholar</a><a href="{SITE}/assets/resume.pdf">CV</a></p></div></div></section>
<section id="writing"><h2>Writing</h2><ol class="l">{posts_html}</ol>
<details><summary>{len(posts) - N_POSTS} earlier posts</summary><ol class="l">{more_posts}</ol></details></section>
<section id="publications"><h2>Publications</h2><ol class="l">{"".join(pub(k) for k in pubs)}</ol></section>
<p style="font-size:13px;margin-top:30px">&copy; 2026 Stephen Mayhew</p>
</div>"""

OUT.write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Stephen Mayhew: Research</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&amp;display=swap">
<style>{CSS}</style>
</head>
<body>
{body}
</body>
</html>
""")
print("ok", len(pubs), "pubs;", len(posts), "posts")
