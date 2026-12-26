#!/usr/bin/env python3
"""Notes: the one blog shared by the musician and computer scientist pages.

usage: gen-notes.py REPO OUT_DIR ASSET_PREFIX HOME VIOLIN RESEARCH [POST_SLUG]

Writes OUT_DIR/notes.html (every post, newest first, with All / Music / Computers filters, which
also work from the address: notes.html#music, notes.html#computers) and OUT_DIR/note.html, a
sample post page rendered from one real post in _posts (POST_SLUG, by default the newest).

Purple like the landing page, since this is where the two halves meet. Existing posts keep
their current URLs; in this mock-up only the sample post links to note.html.
"""
import contextlib, io, re, runpy, sys, tempfile
from pathlib import Path

REPO, OUT_DIR, ASSETS, HOME, VIOLIN, RESEARCH = sys.argv[1:7]
SLUG = sys.argv[7] if len(sys.argv) > 7 else None
OUT_DIR = Path(OUT_DIR)
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
import corner as CORNER
from notes_data import MUSIC_POSTS, TAG_LABEL

with tempfile.TemporaryDirectory() as td:
    argv, sys.argv = sys.argv, ["gen-research.py", REPO, td, ASSETS, VIOLIN]
    with contextlib.redirect_stdout(io.StringIO()):
        R = runpy.run_path(str(here / "gen-research.py"))
    sys.argv = argv
E, SITE = R["E"], R["SITE"]
cs_posts = [dict(p, tag="computers") for p in R["posts"]]
sample = cs_posts[0] if SLUG is None else next(p for p in cs_posts if SLUG in p["url"])

PURPLE, CREAM, INK, PAPER = "#6c5170", "#f3efe4", "#16181a", "#fbf8f1"
MONTHS = "January February March April May June July August September October November December".split()


def nice_date(d):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d):
        return d
    y, m, dd = d.split("-")
    return f"{int(dd)} {MONTHS[int(m) - 1]} {y}"


def href(p):
    if p is sample:
        return "note.html"
    return p["url"] if p["url"].startswith("#") else SITE + p["url"]


BASE_CSS = f"""
*{{box-sizing:border-box}} html,body{{margin:0}}
body{{background:{PAPER};font-family:"EB Garamond",Garamond,"Times New Roman",serif;color:{INK};font-size:19px;line-height:1.5;font-variant-numeric:oldstyle-nums proportional-nums}}
a{{color:inherit}} .lining{{font-variant-numeric:lining-nums tabular-nums}}
.hero{{background:{PURPLE};color:{CREAM};display:flex;align-items:flex-end;justify-content:center;position:relative}}
{CORNER.CSS}
{CORNER.FOOTER_CSS}
html{{scroll-behavior:smooth}} @media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}}}
"""


def page(title, css, body):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400&display=swap" rel="stylesheet">
<link rel="icon" href="{ASSETS}/mark-ink.png">
<style>{css}</style>
</head>
<body>
{body}
</body>
</html>
"""


# ------------------------------------------------------------------ the list
def row(p):
    dek = f'<span class="m">{p["excerpt"] if p["tag"] == "music" else E(p["excerpt"])}</span>' if p["excerpt"] else ""
    return (f'<li data-tag="{p["tag"]}"><span class="y lining">{E(p["date"][:4]) if p["date"][0].isdigit() else E(p["date"])}</span>'
            f'<span><a class="t" href="{E(href(p))}">{E(p["title"])}</a>{dek}<span class="tag">{TAG_LABEL[p["tag"]]}</span></span></li>')


all_posts = MUSIC_POSTS + cs_posts      # the music drafts are the newest
LIST_CSS = BASE_CSS + f"""
.hero{{height:260px;padding-bottom:46px}}
.hero h1{{font-weight:400;font-size:52px;margin:0;line-height:1}}
.w{{max-width:860px;margin:0 auto;padding:34px 20px 20px}}
.filt{{display:flex;gap:26px;justify-content:center;font-size:19px;margin:0 0 26px}}
.filt a{{text-decoration:none;opacity:.65;padding-bottom:3px;border-bottom:1px solid transparent}}
.filt a:hover{{opacity:1}} .filt a[aria-current="true"]{{opacity:1;border-bottom-color:currentColor}}
ol.l{{list-style:none;padding:0;margin:0}} ol.l li{{display:grid;grid-template-columns:78px 1fr;column-gap:18px;padding:12px 0;border-bottom:1px solid #ebe5d8}}
ol.l .t{{display:block;font-size:21px;line-height:1.3;text-decoration:none}} ol.l a.t:hover{{text-decoration:underline}}
ol.l .m{{display:block;font-size:16px;opacity:.8;margin-top:2px}} ol.l .y{{opacity:.7;padding-top:3px}}
ol.l .tag{{display:block;font-size:14px;font-style:italic;opacity:.55;margin-top:3px}}
body[data-f="music"] li[data-tag="computers"],body[data-f="computers"] li[data-tag="music"]{{display:none}}
@media(max-width:640px){{.hero{{height:200px;padding-bottom:34px}} .hero h1{{font-size:42px}} ol.l li{{grid-template-columns:52px 1fr}}}}
"""
FILTER_JS = """<script>{const set=()=>{const h=location.hash.slice(1);const f=(h==='music'||h==='computers')?h:'all';
document.body.dataset.f=f;document.querySelectorAll('.filt a').forEach(a=>a.setAttribute('aria-current',a.getAttribute('href')==='#'+f?'true':'false'))};
window.addEventListener('hashchange',set);set()}</script>"""

notes_body = f"""{CORNER.corner(HOME, ASSETS, None, VIOLIN, RESEARCH)}
<header class="hero"><h1>Notes</h1></header>
<div class="w">
<nav class="filt" aria-label="Filter notes"><a href="#all">All</a><a href="#music">Music</a><a href="#computers">Computers</a></nav>
<ol class="l">{"".join(row(p) for p in all_posts)}</ol>
</div>
{CORNER.footer("notes", VIOLIN, RESEARCH, "notes.html")}
{CORNER.JS}
{FILTER_JS}"""
(OUT_DIR / "notes.html").write_text(page("Stephen Mayhew: Notes", LIST_CSS, notes_body))

# ------------------------------------------------------------------ one post
import markdown

src = next(f for f in (Path(REPO) / "_posts").iterdir() if sample["url"].rstrip("/").split("/")[-1] in f.name)
text = src.read_text()
text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
html = markdown.markdown(text, extensions=["extra", "sane_lists"])
html = re.sub(r'href="https?://mayhewsw\.github\.io/', f'href="{SITE}/', html)

POST_CSS = BASE_CSS + f"""
.hero{{height:96px}}
.w{{max-width:680px;margin:0 auto;padding:40px 20px 30px}}
.back{{font-size:17px;text-decoration:none;opacity:.7}} .back:hover{{opacity:1;text-decoration:underline;text-underline-offset:4px}}
.meta{{margin:26px 0 4px;font-size:16px;opacity:.7}} .meta .tag{{font-style:italic}}
article h1{{font-weight:500;font-size:40px;line-height:1.15;margin:0 0 26px}}
article h2{{font-weight:500;font-size:27px;margin:38px 0 10px}} article h3{{font-weight:500;font-size:22px;margin:30px 0 8px}}
article img{{max-width:100%}} article code{{font-size:.85em}} article pre{{overflow:auto;background:#f1ece0;padding:12px 14px;font-size:15px}}
article blockquote{{margin:20px 0;padding-left:18px;border-left:2px solid #ddd6c7;font-style:italic}}
article ul{{columns:auto 9em}} article li{{break-inside:avoid}}
.more{{margin:44px 0 0;padding-top:20px;border-top:1px solid #ddd6c7;font-size:19px}} .more a{{text-decoration:none}} .more a:hover{{text-decoration:underline}}
@media(max-width:640px){{article h1{{font-size:32px}}}}
"""
post_body = f"""{CORNER.corner(HOME, ASSETS, None, VIOLIN, RESEARCH)}
<header class="hero" aria-hidden="true"></header>
<div class="w">
<a class="back" href="notes.html">&larr; Notes</a>
<p class="meta lining">{nice_date(sample["date"])} &middot; <span class="tag">{TAG_LABEL[sample["tag"]]}</span></p>
<article><h1>{E(sample["title"])}</h1>
{html}
</article>
<p class="more"><a href="notes.html#{sample["tag"]}">More notes on {sample["tag"]} &rarr;</a></p>
</div>
{CORNER.footer("notes", VIOLIN, RESEARCH, "notes.html")}
{CORNER.JS}"""
(OUT_DIR / "note.html").write_text(page(f"{E(sample['title'])}: Stephen Mayhew", POST_CSS, post_body))
print("wrote notes.html and note.html from", src.name)
