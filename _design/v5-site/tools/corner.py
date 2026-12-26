"""Shared frame for the three pages (layout C, "split down the middle").

- One top bar, the same on every page: the S mark on the left (it goes home), and
  "Musician · Computer scientist" on the right, the current page in bold. It is cream over
  the coloured hero and turns to a paper bar with ink type once the page scrolls past it.
- Every hero is the same split: the colour half on the left holds the symbol and the name,
  the toned photo fills the right half. On a phone the photo is a band across the top.
- Spaced capitals are for the name only; everything else is plain Garamond.
"""

INK = "#16181a"
PAPER = "#fbf8f1"
CREAM = "#f3efe4"


def corner(home, assets, current, musician_href, cs_href):
    """The top bar. current is "music", "cs" or None (the landing page)."""
    def item(label, href, key):
        return f'<b aria-current="page">{label}</b>' if current == key else f'<a href="{href}">{label}</a>'
    return (f'<header class="tb"><a class="home" href="{home or "#"}" title="Home">'
            f'<img class="cr" src="{assets}/mark-cream.png" alt="Stephen Mayhew: home">'
            f'<img class="ink" src="{assets}/mark-ink.png" alt="" aria-hidden="true"></a>'
            + ("" if True else  # side links removed at Stephen's request; the S mark goes home
               f'<nav aria-label="Side">{item("Musician", musician_href, "music")}<span aria-hidden="true">&middot;</span>'
               f'{item("Computer scientist", cs_href, "cs")}</nav>')
            + '</header>')


CSS = f"""
.tb{{position:fixed;top:0;left:0;right:0;z-index:30;display:flex;align-items:center;justify-content:space-between;
 padding:16px 28px;color:{CREAM};transition:color .25s,background-color .25s}}
.tb .home{{display:inline-block;line-height:0}} .tb img{{width:46px;height:auto;transition:width .25s}} .tb img.ink{{display:none}}
.tb nav{{display:flex;align-items:baseline;gap:12px;font-size:17px;font-family:"EB Garamond",Garamond,serif}}
.tb nav a,.tb nav b{{color:inherit;text-decoration:none}} .tb nav b{{font-weight:600}} .tb nav a{{opacity:.9}} .tb:not(.paper) nav{{text-shadow:0 1px 6px rgba(0,0,0,.35)}} .tb nav span{{opacity:.6}}
.tb nav a:hover{{opacity:1;text-decoration:underline;text-underline-offset:4px}}
.tb.paper{{color:{INK};background:{PAPER};border-bottom:1px solid #ddd6c7;padding-top:8px;padding-bottom:8px}}
.tb.paper img{{width:30px}} .tb.paper img.cr{{display:none}} .tb.paper img.ink{{display:inline}}
@media(max-width:640px){{.tb{{padding:12px 16px}} .tb img{{width:38px}} .tb nav{{font-size:15px;gap:8px}}}}
@media (prefers-reduced-motion:reduce){{.tb,.tb img{{transition:none}}}}
"""

# Paper once the hero has scrolled up past the bar.
JS = """<script>{const m=document.querySelector('.tb'),h=document.querySelector('.hero');
if(m&&h&&'IntersectionObserver' in window){const io=new IntersectionObserver(([e])=>m.classList.toggle('paper',!e.isIntersecting),{rootMargin:'-70px 0px 0px 0px'});io.observe(h)}}</script>"""


def jump(items):   # section links: no longer used in layout C
    return ""


# The hero is a little shorter than the screen, so the first cream section shows beneath it.
HERO_CSS = """
.hero{height:82vh!important;min-height:560px!important}
.hero .s{letter-spacing:.02em!important;padding-left:0!important;font-style:italic;font-size:19px!important;opacity:.85}
html{scroll-behavior:smooth} section{scroll-margin-top:64px}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""


def hero_photo(src, alt="Stephen Mayhew", pos="50% 30%", phone_pos=None):
    style = f"object-position:{pos}" + (f";--pp:{phone_pos}" if phone_pos else "")
    return f'<figure class="hp"><img src="{src}" alt="{alt}" style="{style}"></figure>'


# Exactly half and half.
PHOTO_CSS = """
.hero{padding-right:50%!important}
.hero .hp{position:absolute;top:0;right:0;bottom:0;width:50%;margin:0}
.hero .hp img{width:100%;height:100%;object-fit:cover;display:block}
.hero > .bar{width:100%;padding:0 72px;text-align:center}
.hero > .bar,.hero > .eq{opacity:.5;transition:opacity .3s ease}
.hero a.src{color:inherit;text-decoration:none;display:inline-block}
.hero > .bar:has(a.src:hover),.hero > .eq:has(a.src:hover),.hero > .bar:has(a.src:focus-visible),.hero > .eq:has(a.src:focus-visible){opacity:.85}
.hero .hp::after{content:"";position:absolute;inset:0 0 auto 0;height:150px;background:linear-gradient(rgba(0,0,0,.5),rgba(0,0,0,0));pointer-events:none}
@media(max-width:700px){
 .hero > .bar{padding:0 34px}
 .hero{padding-right:0!important;padding-left:0!important;height:auto!important;min-height:0!important;justify-content:flex-start!important;padding-bottom:56px!important}
 .hero .hp{position:relative;width:100vw;height:46vh;order:-1;margin:0 0 40px;align-self:center}
 .hero .hp img[style*="--pp"]{object-position:var(--pp)!important}
}
"""


# One quiet line at the foot of every page: all three destinations, the current one in bold.
def footer(current, violin, research, notes):
    items = [("music", "Musician", violin), ("cs", "Computer scientist", research), ("notes", "Notes", notes)]
    links = '<span aria-hidden="true"> &middot; </span>'.join(
        f'<b aria-current="page">{t}</b>' if k == current else f'<a href="{h}">{t}</a>' for k, t, h in items)
    return f'<footer class="ft"><nav aria-label="Site">{links}</nav><p>&copy; 2026 Stephen Mayhew</p></footer>'


FOOTER_CSS = f"""
.ft{{max-width:860px;margin:0 auto;padding:34px 20px 46px;text-align:center;color:{INK}}}
.ft nav{{font-size:18px}} .ft nav a{{color:inherit;text-decoration:none;opacity:.75}} .ft nav a:hover{{opacity:1;text-decoration:underline;text-underline-offset:4px}}
.ft nav b{{font-weight:600}} .ft nav span{{opacity:.5}}
.ft p{{font-size:13px;opacity:.6;margin:10px 0 0}}
"""
