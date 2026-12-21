"""The top-left corner shared by the blue (musician) and red (computer scientist) pages:
the S mark, which goes home, with "Musician" and "Computer scientist" under it.

It stays fixed while the page scrolls. Over the coloured hero it is cream; once the cream
sections pass under it, it turns ink (the dark mark-ink.png and dark text). On a phone, where
the text runs edge to edge, the ink state becomes a thin paper bar across the top.
"""

INK = "#16181a"
PAPER = "#fbf8f1"
CREAM = "#f3efe4"


def corner(home, assets, current, musician_href, cs_href):
    def item(label, href, key):
        return f'<b aria-current="page">{label}</b>' if current == key else f'<a href="{href}">{label}</a>'
    return (f'<div class="mk"><a class="home" href="{home or "#"}" title="Home">'
            f'<img class="cr" src="{assets}/mark-cream.png" alt="Stephen Mayhew: home">'
            f'<img class="ink" src="{assets}/mark-ink.png" alt="" aria-hidden="true"></a>'
            f'<nav aria-label="Side">{item("Musician", musician_href, "music")}{item("Computer scientist", cs_href, "cs")}</nav></div>')


CSS = f"""
.mk{{position:fixed;top:16px;left:24px;z-index:30;color:{CREAM};text-align:left;transition:color .25s}}
.mk .home{{display:inline-block;line-height:0}} .mk img{{width:58px;height:auto}} .mk img.ink{{display:none}}
.mk nav{{display:flex;flex-direction:column;gap:2px;margin-top:12px;font-size:15px;letter-spacing:.05em;line-height:1.35}}
.mk nav a,.mk nav b{{color:inherit;text-decoration:none}} .mk nav b{{font-weight:600}} .mk nav a{{opacity:.75}}
.mk nav a:hover{{opacity:1;text-decoration:underline;text-underline-offset:4px}}
.mk.paper{{color:{INK}}} .mk.paper img.cr{{display:none}} .mk.paper img.ink{{display:inline}}
@media(max-width:1200px){{
 .mk.paper{{left:0;right:0;top:0;padding:8px 16px;background:{PAPER};border-bottom:1px solid #ddd6c7;display:flex;align-items:center;gap:16px}}
 .mk.paper img{{width:30px}} .mk.paper nav{{flex-direction:row;margin:0;gap:16px}}
}}
@media (prefers-reduced-motion:reduce){{.mk{{transition:none}}}}
"""

# Ink once the hero's bottom edge is above the corner (about 120px from the top).
JS = """<script>{const m=document.querySelector('.mk'),h=document.querySelector('.hero');
if(m&&h&&'IntersectionObserver' in window){const io=new IntersectionObserver(([e])=>m.classList.toggle('paper',!e.isIntersecting),{rootMargin:'-120px 0px 0px 0px'});io.observe(h)}}</script>"""


# The coloured hero is shorter than the screen so the first cream section peeks out below it,
# and its bottom edge carries links to the sections underneath.
def jump(items):
    return ('<nav class="jump" aria-label="On this page">'
            + "".join(f'<a href="#{k}">{label}</a>' for k, label in items) + "</nav>")


HERO_CSS = """
.hero{height:82vh!important;min-height:560px!important}
.hero .cr{position:static!important;margin-top:16px;text-align:center;font-size:14px;opacity:.75}
.hero .cr p{margin:0!important}
.jump{position:absolute;bottom:24px;left:0;right:0;display:flex;justify-content:center;flex-wrap:wrap;gap:6px 28px;padding:0 16px;font-size:14px;letter-spacing:.18em;text-transform:uppercase}
.jump a{color:inherit;text-decoration:none;opacity:.85} .jump a:hover{opacity:1;text-decoration:underline;text-underline-offset:5px}
html{scroll-behavior:smooth} section{scroll-margin-top:64px}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
@media(max-width:640px){.jump{gap:6px 16px;font-size:12px;letter-spacing:.12em}}
"""
