#!/usr/bin/env python3
"""Generate the NeurIPS-paper research page from the repo's publications.bib and _posts.

usage: gen.py REPO OUT_DIR ASSET_PREFIX VIOLIN_HREF
writes OUT_DIR/paper.html and OUT_DIR/paper-phone.html (line numbers added later by lines.py)
"""
import html, json, re, sys
from pathlib import Path

REPO, OUT, ASSETS, VIOLIN = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4]
HOME = sys.argv[5] if len(sys.argv) > 5 else None  # optional link to the main site
SITE = "https://mayhewsw.github.io"
E = html.escape

# ---------------------------------------------------------------- bibtex
def parse_bib(text):
    out = []
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", text):
        typ, key, i = m.group(1).lower(), m.group(2), m.end()
        fields = {}
        while True:
            fm = re.compile(r"\s*(\w+)\s*=\s*").match(text, i)
            if not fm:
                break
            name, i = fm.group(1).lower(), fm.end()
            if text[i] in '{"':
                close, depth, j = ("}" if text[i] == "{" else '"'), 0, i
                j += 1
                start = j
                while True:
                    c = text[j]
                    if c == "{": depth += 1
                    elif c == "}" and depth > 0: depth -= 1
                    elif c == close and depth == 0: break
                    j += 1
                val, i = text[start:j], j + 1
            else:
                vm = re.compile(r"[^,}\s]+").match(text, i)
                val, i = vm.group(0), vm.end()
            fields[name] = re.sub(r"\s+", " ", val).strip()
            cm = re.compile(r"\s*,").match(text, i)
            if not cm:
                break
            i = cm.end()
        out.append({"type": typ, "key": key, **fields})
    return out

def tex_title(t, sentence=True):
    """BibTeX-style sentence case: lowercase all but the first letter, keep {braced} text and all-caps words."""
    parts, res, first = re.split(r"(\{[^{}]*\})", t), [], True
    for p in parts:
        if p.startswith("{"):
            res.append(p[1:-1]); first = False; continue
        if not sentence:
            res.append(p); continue
        words = []
        for w in re.split(r"(\s+|-)", p):
            if not w.strip() or w == "-":
                words.append(w); continue
            keep = sum(ch.isupper() for ch in w) >= 2 or (first and w[:1].isalpha())
            words.append(w if keep else w.lower())
            if w[:1].isalpha(): first = False
        res.append("".join(words))
    s = "".join(res)
    for w in ("Wikipedia", "Wikification", "Balto-Slavic"):  # braced in a careful .bib
        s = re.sub(w, w, s, flags=re.I)
    return s if t.startswith("{") else s[:1].upper() + s[1:]

def norm_author(a):
    a = a.strip().strip(",")
    if a == "D, Roth": return "D. Roth"
    if a == "Mayhew, Stephen D": return "Stephen Mayhew"
    if "," in a:
        last, first = [x.strip() for x in a.split(",", 1)]
        a = f"{first} {last}".strip()
    return re.sub(r"\s+", " ", a.replace("{", "").replace("}", ""))

def authors_str(lst):
    lst = [norm_author(x) for x in lst]
    if len(lst) > 6:
        return ", ".join(lst[:6]) + ", et al."
    if len(lst) <= 2:
        return " and ".join(lst)
    return ", ".join(lst[:-1]) + ", and " + lst[-1]

def venue_of(e):
    v = e.get("booktitle") or e.get("journal") or ""
    if e["type"] == "phdthesis": return "PhD thesis, University of Pennsylvania"
    return v.replace("{", "").replace("}", "")

bib = {e["key"]: e for e in parse_bib((REPO / "publications.bib").read_text())}
DROP = {"sammons2014overview": "SSWKTUMRA14", "tsai2018illinois": "TSMSR16"}  # same work listed twice
for k in DROP: bib.pop(k)
assert len(bib) == 26, len(bib)

# ---------------------------------------------------------------- related work (citation order defines numbering)
RW = [
 ("Low-resource named entity recognition.",
  "The thesis {MayhewThesis2019} studies named entity recognition (NER) for languages with little or no annotated training data. "
  "One line of this work moves annotation across languages: through Wikification {tsai-etal-2016-cross}, through cheap translation {mayhew-etal-2017-cheap}, "
  "and from several source languages at once in a Balto-Slavic shared task {tsygankova-etal-2019-bsnlp2019}. Another looks at models and data directly: "
  "character language models for multilingual NER {yu-etal-2018-strength}, training on partially annotated data {mayhew-etal-2019-named}, and building models "
  "from annotations made by non-speakers {tsygankova-etal-2021-building}. Two neighbouring problems round this out: transliteration in any language by way of "
  "surrogate languages {mayhew2016transliteration}, and text with unreliable capitalization, handled with truecasing pretraining {MayhewGuRo20} and "
  "studied for NER and part-of-speech tagging when nothing is capitalized {mayhew-etal-2019-ner}."),
 ("Benchmarks and annotation tools.",
  "Universal NER {mayhew-etal-2024-universal} is a gold-standard multilingual NER benchmark. TALEN {mayhew-roth-2018-talen} is a tool for annotating entities in low-resource languages."),
 ("Multilingual models and classification.",
  "An empirical study {k2020cross} measures the cross-lingual ability of multilingual BERT. For documents, dataless classification extends to languages with a small Wikipedia "
  "presence {song2016cross}, and further toward zero-shot topic classification in any language {song2019toward}."),
 ("Evaluations and shared tasks.",
  "The LoReHLT evaluations of the LORELEI program produced a system description every year from 2016 to 2019 {TSMSR16, MDSTRLPZZS17, MUYHJPTCLGDSSR18, MTMWLYFSZYKHSSR19}. "
  "Earlier, TAC systems covered entity discovery and linking, event extraction and slot filler validation {SSWKTUMRA14, tsai2016illinois}, and entity linking was made "
  "faster (and better) with cascades {MayhewRo15}, at a workshop of the conference that was still called NIPS."),
 ("Software and applications.",
  "CogCompNLP {KSZRCSRRLDTRMFWYSGUANLR18} and IllinoisCloudNLP {WFDMSR14} package NLP tools as a library and as cloud services. Applications include citation resolution "
  "and suggestion in constitutional law {shaffer-mayhew-2019-legal} and simultaneous translation and paraphrase for language education {staple20}."),
]
order = []
for _, txt in RW:
    for grp in re.findall(r"\{([^}]+)\}", txt):
        for k in [x.strip() for x in grp.split(",")]:
            if k not in order: order.append(k)
assert sorted(order) == sorted(bib), set(bib) ^ set(order)
num = {k: i + 1 for i, k in enumerate(order)}

def ref_html(k):
    e = bib[k]
    au = authors_str(re.split(r"\s+and\s+", e["author"]))
    au = re.sub(r"\s+and\s+and\s+", " and ", au)
    title = tex_title(e["title"])
    v = venue_of(e)
    venue = f"<i>{E(v)}</i>" if v else ""
    if e["type"] == "techreport": venue = f"Technical report, <i>{E(v)}</i>"
    elif e["type"] in ("inproceedings",) and v: venue = f"In <i>{E(v)}</i>"
    s = f"{E(au.rstrip('.'))}. {E(title)}{'' if title.endswith(('.', '?')) else '.'} {venue + ', ' if venue else ''}{e['year']}."
    if e.get("url"):
        s += f' URL <a class="url tt" href="{E(e["url"])}">{url_breaks(e["url"])}</a>.'
    return s

def cite_html(group):
    ks = [x.strip() for x in group.split(",")]
    ns = sorted(num[k] for k in ks)
    bits = []
    for n in ns:
        k = order[n - 1]
        e = bib[k]
        au = E(authors_str(re.split(r"\s+and\s+", e["author"])).rstrip("."))
        card = (f'<span class="card"><b>[{n}]</b> {E(tex_title(e["title"]))}<br><span class="cardmeta">'
                f'{au}. {E(venue_of(e))}, {e["year"]}.</span></span>')
        bits.append(f'<a class="cite" href="#ref{n}">{n}{card}</a>')
    return '<span class="citewrap">[' + ", ".join(bits) + "]</span>"

def rw_html():
    out = []
    for head, txt in RW:
        body = E(txt)
        body = re.sub(r"\{([^}]+)\}", lambda m: cite_html(m.group(1)), body)
        out.append(f'<p class="runin-para"><span class="runin">{E(head)}</span>{body}</p>')
    return "\n".join(out)

# ---------------------------------------------------------------- posts
def post_meta(path):
    raw = path.read_text()
    fm = re.match(r"---\n(.*?)\n---\n(.*)", raw, re.S)
    meta = dict(re.findall(r"^(\w+):\s*(.*)$", fm.group(1), re.M))
    meta = {k: v.strip().strip('"') for k, v in meta.items()}
    y, mo, d, slug = re.match(r"(\d{4})-(\d{1,2})-(\d{1,2})-(.*)\.(md|markdown|html)$", path.name).groups()[:4]
    url = meta.get("permalink") or f"/{y}/{int(mo):02d}/{int(d):02d}/{slug}/"
    title = meta.get("title") or slug.replace("-", " ").replace("_", " ").title()
    body = fm.group(2)
    paras = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
    first = next((p for p in paras if not p.startswith(("#", "<", "!", "{%", "|", "```", "- ", "* ", ">", "$$"))), "")
    return {"date": f"{y}-{int(mo):02d}-{int(d):02d}", "title": title, "url": url, "excerpt": meta.get("excerpt", ""), "first": first}

posts = sorted((post_meta(p) for p in (REPO / "_posts").iterdir()), key=lambda p: p["date"], reverse=True)
assert len(posts) == 26

def md_inline(s):
    out, i = [], 0
    for m in re.finditer(r"\[([^\]]+)\]\(([^)\s]+)\)", s):
        out.append(E(s[i:m.start()]))
        out.append(f'<a class="url" href="{E(m.group(2))}">{E(m.group(1))}</a>')
        i = m.end()
    out.append(E(s[i:]))
    t = "".join(out)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![*\w])\*([^*]+)\*(?!\*)", r"<i>\1</i>", t)
    t = re.sub(r"`([^`]+)`", r'<span class="tt">\1</span>', t)
    return t.replace(" -- ", " &ndash; ")

FIGS = {  # post url -> (image, caption using only what the post says)
 "/2022/05/03/how-old-are-acl-references/": ("average_age.png", "Number of accepted papers, count of ACL references, and age of ACL references, per ACL year. Mean and median shown."),
 "/2022/01/30/conll-span-embeddings/": ("conll-tags/ALL-by-label.png", "A visualization of the embeddings of each CoNLL entity phrase, by label. The full section has interactive versions."),
 "/2020/11/26/xnli-details/": ("XNLI-creation.png", "Creating the XNLI dev and test sets: 7500 English examples, professionally translated into 14 other languages."),
}
for u, (img, _) in FIGS.items():
    assert (REPO / "assets" / img).exists(), img

def url_breaks(u):
    """like the url package: allow a line break after each slash"""
    return E(u).replace("/", "/<wbr>").replace(".", ".<wbr>")

def human_date(d):
    y, m, dd = d.split("-")
    months = "January February March April May June July August September October November December".split()
    return f"{int(dd)} {months[int(m) - 1]} {y}"

N_SECTIONS = 8
fig_no = [1]  # figure 1 is the teaser
def post_sections(phone):
    out = []
    for i, p in enumerate(posts[:N_SECTIONS]):
        n = 3 + i
        fig = ""
        if p["url"] in FIGS:
            img, cap = FIGS[p["url"]]
            fig_no[0] += 1
            w = "100%" if phone else "62%"
            fig = (f'<figure><img src="{ASSETS}/{img}" alt="{E(cap)}" style="width:{w}"><figcaption><span>'
                   f'<span class="caption-label">Figure {fig_no[0]}:</span> {E(cap)}</span></figcaption></figure>')
        lead = f'<p><i>{E(p["excerpt"])}</i></p>' if p["excerpt"] else ""
        full = SITE + p["url"]
        out.append(f'''<section id="s{n}">
<h2><span class="secnum">{n}</span><span>{E(p["title"])}</span></h2>
{lead}<p>{md_inline(p["first"])}</p>
{fig}<p>Originally posted {human_date(p["date"])}. The full section is available at <a class="url tt" href="{E(full)}">{url_breaks(full.replace("https://", ""))}</a>.</p>
</section>''')
    return "\n".join(out)

def appendix_posts():
    rows = "\n".join(f'<li><a class="url" href="{E(SITE + p["url"])}">{E(p["title"])}</a> <span class="tt">({p["date"]})</span></li>' for p in posts[N_SECTIONS:])
    return rows

# ---------------------------------------------------------------- page
LAST_SEC = 3 + N_SECTIONS
TOC = ([("intro", "1", "Introduction"), ("related", "2", "Related work")]
       + [(f"s{3+i}", str(3 + i), p["title"]) for i, p in enumerate(posts[:N_SECTIONS])]
       + [("conclusion", str(LAST_SEC), "Conclusion"), ("refs", "", "References"),
          ("appA", "A", "Additional sections"), ("appB", "B", "Additional results"), ("checklist", "", "Paper checklist")])

CSS = r"""
:root{--pt:1.7px;--rm:"Tinos","Nimbus Roman","TeX Gyre Termes","Times New Roman",Times,serif;--sf:"Arimo","Nimbus Sans",Helvetica,Arial,sans-serif;--tt:"Libertinus Mono","Latin Modern Mono","CMU Typewriter Text","Courier New",monospace;}
*{box-sizing:border-box}
html,body{margin:0}
body{background:#3b3d40;font-family:var(--rm);color:#000}
.mode{position:absolute;opacity:0;pointer-events:none}
.bar{position:sticky;top:0;z-index:10;height:48px;display:flex;align-items:center;gap:18px;padding:0 20px;background:#2a2b2e;color:#e6e6e6;font:13px/1 var(--sf);border-bottom:1px solid #1c1d1f}
.bar .doc{font-family:var(--rm);font-size:15px;color:#fff;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.bar .doc b{font-weight:700}
.bar .doc a.home{color:#c9cacd;text-decoration:none}.bar .doc a.home:hover{color:#fff}
.seg{display:inline-flex;border:1px solid #5d6066;border-radius:3px;overflow:hidden}
.seg label{display:inline-flex;align-items:center;min-height:30px;padding:0 11px;cursor:pointer;color:#c9cacd;white-space:nowrap}
.seg label+label{border-left:1px solid #5d6066}
body:not(:has(#m-sub:checked)) label[for=m-cr], body:has(#m-sub:checked) label[for=m-sub]{background:#e6e6e6;color:#111}
.mode:focus-visible + .mode + .bar .seg, .mode:focus-visible + .bar .seg{outline:2px solid #8ab4ff;outline-offset:2px}
.switch{margin-left:auto;display:flex;gap:4px;font:15px/1 var(--rm)}
.switch a{display:inline-flex;align-items:center;min-height:30px;padding:0 8px;color:#c9cacd;text-decoration:none}
.switch a:hover{color:#fff}
.switch span[aria-current]{display:inline-flex;align-items:center;padding:0 8px;color:#fff;font-weight:700}
.switch .sep{color:#7b7e84;padding:0}
.viewer{display:grid;grid-template-columns:1fr calc(612*var(--pt)) 1fr;padding:28px 0 64px}
.outline{grid-column:1;justify-self:end;align-self:start;position:sticky;top:76px;width:172px;margin-right:22px;font:12px/1.35 var(--sf);color:#b9bbbf}
.outline .h{font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:#8d9096;margin:0 0 10px}
.outline a{display:flex;gap:6px;padding:3px 0;color:#c9cacd;text-decoration:none}
.outline a:hover{color:#fff}
.outline a span:first-child{flex:none;width:16px;text-align:right;color:#8d9096}
.sheet{grid-column:2;background:#fff;padding:calc(72*var(--pt)) calc(108*var(--pt));box-shadow:0 2px 14px rgba(0,0,0,.45)}
.sheet+.sheet{margin-top:22px}
.paper{position:relative;font-size:calc(10*var(--pt));line-height:calc(10.95*var(--pt));text-align:justify;hyphens:auto;font-kerning:normal;font-synthesis:none}
.paper p{margin:calc(5.5*var(--pt)) 0 0}
.paper a{color:inherit;text-decoration:none}
.paper a.url,.paper a.cite,.paper a.ref{box-shadow:0 0 0 1px #00ffff;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.paper a.cite{box-shadow:0 0 0 1px #00ff00}
.paper a.ref{box-shadow:0 0 0 1px #ff0000}
.tt{font-family:var(--tt);font-size-adjust:.431;hyphens:none}

.title-box{padding-top:calc(7.227*var(--pt))}
.title-box h1{margin:0;border-top:calc(4*var(--pt)) solid #000;border-bottom:calc(1*var(--pt)) solid #000;padding:calc(14.14*var(--pt)) 0 calc(11.29*var(--pt));font-size:calc(17.28*var(--pt));line-height:calc(20*var(--pt));font-weight:700;text-align:center;hyphens:manual}
.authors{display:grid;margin-top:calc(27.16*var(--pt));text-align:center;hyphens:manual}
.author{grid-area:1/1}
.author .name{font-weight:700}
.author.anon{visibility:hidden}
body:has(#m-sub:checked) .author.anon{visibility:visible}
body:has(#m-sub:checked) .author.real{visibility:hidden}
.paper .abstract>h2{display:block;margin:calc(28.18*var(--pt)) 0 0;font-size:calc(12*var(--pt));line-height:calc(14*var(--pt));font-weight:700;text-align:center}
.abstract>p{margin:calc(11.9*var(--pt)) calc(36*var(--pt)) 0}
.paper h2{display:flex;column-gap:1em;font-size:calc(12*var(--pt));line-height:calc(14*var(--pt));margin:calc(15.35*var(--pt)) 0 calc(11.4*var(--pt));font-weight:700;text-align:left;hyphens:manual}
.abstract+section>h2{margin-top:calc(20.35*var(--pt))}
.paper h2+p{margin-top:0}
.paper .secnum{flex:none}
.paper p.runin-para{margin-top:calc(12.25*var(--pt))}
.paper h2+p.runin-para{margin-top:0}
.paper .runin{font-weight:700;margin-right:1em}
.paper ul,.paper ol{list-style:none;margin:calc(9.5*var(--pt)) 0 0;padding-left:calc(36*var(--pt))}
.paper li{position:relative;margin-top:calc(4*var(--pt))}
.paper li:first-child{margin-top:0}
.paper ul>li::before{content:"\2022";position:absolute;right:calc(100% + 5*var(--pt))}
.paper ol{counter-reset:e}
.paper ol>li{counter-increment:e}
.paper ol>li::before{content:counter(e) ".";position:absolute;right:calc(100% + 5*var(--pt))}
.paper ol.check>li::before{font-weight:400}
.paper figure{margin:calc(12*var(--pt)) 0 0}
.paper figure img{display:block;margin:0 auto;max-width:100%}
.paper figcaption{margin-top:calc(9.1*var(--pt));text-align:center}
.paper figcaption>span{display:inline-block;text-align:justify;text-align-last:left}
.paper figure.table>figcaption{margin:0 0 calc(8*var(--pt))}
.paper .wrapfig{float:right;width:calc(118*var(--pt));margin:calc(2*var(--pt)) 0 calc(6*var(--pt)) calc(14*var(--pt))}
.paper .wrapfig figcaption{margin-top:calc(5*var(--pt));text-align:left}
table.booktabs{border-collapse:collapse;margin:0 auto;line-height:calc(10.95*var(--pt));text-align:left}
table.booktabs th,table.booktabs td{padding:0 calc(6*var(--pt));font-weight:400;vertical-align:baseline}
table.booktabs thead tr:first-child>*{border-top:calc(.8*var(--pt)) solid #000;padding-top:calc(2.925*var(--pt))}
table.booktabs thead tr:last-child>*{border-bottom:calc(.5*var(--pt)) solid #000;padding-bottom:calc(1.8*var(--pt))}
table.booktabs tbody tr:first-child>*{padding-top:calc(2.925*var(--pt))}
table.booktabs tbody tr:last-child>*{border-bottom:calc(.8*var(--pt)) solid #000;padding-bottom:calc(1.8*var(--pt))}
table.booktabs .r{text-align:right}
.refs{font-size:calc(9*var(--pt));line-height:calc(10*var(--pt))}
.refs ol{padding-left:calc(18*var(--pt));margin-top:0}
.refs ol>li{counter-increment:none;margin-top:calc(8*var(--pt))}
.refs ol>li::before{content:"[" attr(data-n) "]";right:calc(100% + 5*var(--pt))}
.refs li:target{background:#fff6c4}
.footnotes{margin-top:calc(9*var(--pt));font-size:calc(8*var(--pt));line-height:calc(9.5*var(--pt));text-align:justify}
.footnotes::before{content:"";display:block;width:calc(144*var(--pt));border-top:calc(.4*var(--pt)) solid #000;margin-bottom:calc(2.6*var(--pt))}
.footnotes p{margin:calc(.7*var(--pt)) 0 0}
.fnmark{display:inline-block;width:1.8em;text-align:right}
.fnmark sup,sup.fn{font-size:.75em;vertical-align:.55em;line-height:0}
.notice{margin-top:calc(20*var(--pt));font-size:calc(8*var(--pt));line-height:calc(9.5*var(--pt))}
.notice .sub{display:none}
body:has(#m-sub:checked) .notice .sub{display:inline}
body:has(#m-sub:checked) .notice .cr{display:none}
.pageno{text-align:center;margin-top:calc(30*var(--pt));font-size:calc(10*var(--pt))}
.citewrap{white-space:nowrap}
.cite{position:relative}
.card{display:none;position:absolute;left:-8px;top:calc(100% + 6px);z-index:5;width:340px;padding:10px 12px;background:#fff;border:1px solid #000;box-shadow:3px 3px 0 #000;font:calc(8.5*var(--pt))/1.3 var(--rm);text-align:left;white-space:normal;hyphens:none}
.card .cardmeta{color:#333}
.cite:hover .card,.cite:focus .card{display:block}
.ans-yes{color:#0000ff}.ans-no{color:#ff8000}.ans-na{color:#808080}
.check .q{display:block}
.paper .applist{text-align:left;hyphens:manual}
.lns{position:absolute;top:0;right:calc(100% + 10*var(--pt));width:40px;display:none;font:calc(6*var(--pt))/1 var(--sf);text-align:right;font-variant-numeric:tabular-nums;text-align:right}
.lns span{position:absolute;right:0}
body:has(#m-sub:checked) .lns{display:block}
.mark-anon{display:none}
body:has(#m-sub:checked) .mark-real{display:none}
body:has(#m-sub:checked) .mark-anon{display:inline}
"""

PHONE_CSS = r"""
body{background:#3b3d40}
.phone{width:390px;margin:0 auto;background:#3b3d40}
.phone .viewer{display:block;padding:0 0 12px}
.phone .paper{text-align:left;hyphens:auto}
.phone .paper .abstract>p{text-align:justify}
.phone .bar{position:sticky;height:auto;flex-wrap:wrap;gap:8px 10px;padding:10px 12px}
.phone .bar .doc{flex-basis:100%;font-size:14px}
.phone .seg label{min-height:44px;padding:0 10px}
.phone .switch a,.phone .switch span[aria-current]{min-height:44px}
.phone .sheet{padding:calc(26*var(--pt)) calc(14*var(--pt)) calc(22*var(--pt)) calc(26*var(--pt));margin:12px 8px 24px;box-shadow:0 2px 10px rgba(0,0,0,.4)}
.phone .abstract>p{margin-left:calc(10*var(--pt));margin-right:calc(10*var(--pt))}
.phone .paper ul,.phone .paper ol{padding-left:calc(20*var(--pt))}
.phone .refs ol{padding-left:calc(20*var(--pt))}
.phone .lns{right:calc(100% + 4*var(--pt))}
.phone .paper .wrapfig{float:none;width:62%;margin:calc(10*var(--pt)) auto 0}
.phone .paper .wrapfig figcaption{text-align:center}
.phone .card{width:250px}
.phone .contents{margin-top:calc(10*var(--pt));font-size:calc(9*var(--pt));line-height:calc(10*var(--pt))}
.phone .contents a{display:inline-flex;min-height:28px;align-items:center}
"""

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Tinos:ital,wght@0,400;0,700;1,400;1,700&amp;family=Arimo&amp;family=Libertinus+Mono&amp;display=swap">'

def lorelei_table():
    rows = [("2016", "Uyghur", "Illinois"), ("2017", "Oromo, Tigrinya", "Illinois"),
            ("2018", "Sinhalese, Kinyarwanda", "Penn"), ("2019", "Ilocano, Odia", "Penn")]
    body = "".join(f"<tr><td>{y}</td><td>{l}</td><td>{s}</td></tr>" for y, l, s in rows)
    return (f'<figure class="table"><figcaption><span><span class="caption-label">Table 1:</span> LORELEI evaluation languages. '
            f'NER systems were built with no gold training data in the target language. Best result: top NER scores in 2019 (over 79 F1).</span></figcaption>'
            f'<table class="booktabs"><thead><tr><th>Year</th><th>Target languages</th><th>Team</th></tr></thead><tbody>{body}</tbody></table></figure>')

def running_table():
    rows = [("2016", "Indianapolis Monumental Marathon", "42.2&nbsp;km", "3:13:59"),
            ("2017", "Terre Haute Memorial Day 5k (1st overall)", "5&nbsp;km", "17:35"),
            ("2017", "Philly Mayor&rsquo;s Cup 10 Mile (3rd in age group)", "16.1&nbsp;km", "1:04:44"),
            ("2017", "Philadelphia Half Marathon", "21.1&nbsp;km", "1:21:46")]
    body = "".join(f'<tr><td>{y}</td><td>{r}</td><td class="r">{d}</td><td class="r">{t}</td></tr>' for y, r, d, t in rows)
    return (f'<figure class="table"><figcaption><span><span class="caption-label">Table 2:</span> Personal records. Lower is better. '
            f'No baselines were run.</span></figcaption><table class="booktabs"><thead><tr><th>Year</th><th>Race</th>'
            f'<th class="r">Distance</th><th class="r">Time</th></tr></thead><tbody>{body}</tbody></table></figure>')

def page(phone):
    toc_links = "".join(f'<a href="#{i}"><span>{n}</span><span>{E(t)}</span></a>' for i, n, t in TOC)
    outline = "" if phone else f'<nav class="outline" aria-label="Outline"><p class="h">Outline</p>{toc_links}</nav>'
    contents = ""
    if phone:
        contents = ('<p class="contents"><b>Contents.</b> ' + " &middot; ".join(
            f'<a class="ref" href="#{i}">{n + " " if n else ""}{E(t)}</a>' for i, n, t in TOC if i in ("intro", "related", "s3", "refs", "appA", "checklist")) + "</p>")
    fig_no[0] = 1
    posts_html = post_sections(phone)
    teaser = (f'<figure class="wrapfig"><img src="{ASSETS}/biopic-square-best.jpg" alt="Black-and-white headshot of Stephen Mayhew" style="width:100%">'
              f'<figcaption><span class="caption-label">Figure 1:</span> The author, 2016.</figcaption></figure>')
    s = n_last = LAST_SEC
    body = f'''
<input class="mode" type="radio" name="mode" id="m-cr" checked>
<input class="mode" type="radio" name="mode" id="m-sub">
<header class="bar">
  <span class="doc">{(f'<a class="home" href="{HOME}" title="Home">&larr; Stephen Mayhew</a> &nbsp;&middot;&nbsp; ' if HOME else "")}<b>mayhew.pdf</b> &nbsp;Stephen Mayhew: Computer Scientist</span>
  <span class="seg" role="group" aria-label="Version"><label for="m-cr">Camera-ready</label><label for="m-sub">Submission</label></span>
  <nav class="switch" aria-label="Side"><a href="{VIOLIN}">violin</a><span class="sep">|</span><span aria-current="page">research</span></nav>
</header>
<main class="viewer">
{outline}
<div class="sheet">
<article class="paper" lang="en" id="paper">
<div class="lns" aria-hidden="true"></div>
<header class="title-box">
<h1>Stephen Mayhew: Computer Scientist</h1>
<div class="authors">
<div class="author real"><div class="name">Stephen Mayhew<a class="ref" href="#fn-star"><sup class="fn">&lowast;</sup></a></div><div>Duolingo</div><div>Pittsburgh, PA</div><div class="tt">github.com/mayhewsw</div></div>
<div class="author anon" aria-hidden="true"><div class="name">Anonymous Author(s)</div><div>Affiliation</div><div>Address</div><div class="tt">email</div></div>
</div>
</header>
<section class="abstract">
<h2>Abstract</h2>
<p><span class="mark-real">Stephen Mayhew</span><span class="mark-anon">The author</span> is a machine learning engineer at Duolingo in Pittsburgh. He received his PhD in computer science from the University of Pennsylvania, advised by Dan Roth, with a thesis on low-resource named entity recognition. His research covers natural language processing, especially named entity recognition, transliteration, and multilingual and cross-lingual methods for languages with little data. Before Duolingo he worked at the University of Illinois, Microsoft Research, MIT Lincoln Laboratory and Johns Hopkins University. He also plays the violin, which is the subject of a companion paper.</p>
</section>
<section id="intro">
<h2><span class="secnum">1</span><span>Introduction</span></h2>
{teaser}
<p>Most people meet named entity recognition (NER) without knowing it: a system reads <i>Stephen Mayhew works at Duolingo in Pittsburgh</i> and marks a person, an organization and a location. The task is well studied for English news text, much less so for languages with little annotated data, unreliable capitalization or an unfamiliar script. That gap is the subject of this paper.</p>
<p>The author is a machine learning engineer at Duolingo. He began his PhD at the University of Illinois at Urbana-Champaign in 2014, advised by Dan Roth, and finished it at the University of Pennsylvania in 2019 with the Cognitive Computation Group, writing a thesis on low-resource named entity recognition&nbsp;{cite_html("MayhewThesis2019")}. Before that he received an M.S. from Illinois (2014; thesis: <i>Trustworthiness and the Importance of Graph Structure</i>) and a B.S. in computer science with a minor in music from Rose-Hulman Institute of Technology (2012). He was a research intern at MIT Lincoln Laboratory (2012) and Microsoft Research (2015), and at the SCALE 2013 workshop at Johns Hopkins University he built <span class="tt">slinky</span>, a streaming entity linker.</p>
<p>Much of the work below was tested in the LORELEI evaluations, where teams built NER systems for a target language with no gold annotated training data (Table&nbsp;<a class="ref" href="#tab1">1</a>).</p>
<div id="tab1">{lorelei_table()}</div>
<p>Our contributions are as follows:</p>
<ul>
<li>We survey 26 publications on low-resource and multilingual NER and nearby problems (Section&nbsp;<a class="ref" href="#related">2</a>).</li>
<li>We present the eight most recent blog posts as Sections&nbsp;<a class="ref" href="#s3">3</a>&ndash;<a class="ref" href="#s{2 + N_SECTIONS}">{2 + N_SECTIONS}</a>, and the remaining {len(posts) - N_SECTIONS} in Appendix&nbsp;<a class="ref" href="#appA">A</a>.</li>
<li>We release the code (<a class="url tt" href="https://github.com/mayhewsw">github.com/mayhewsw</a>), a CV (<a class="url" href="{SITE}/assets/resume.pdf">resume.pdf</a>) and a citation index (<a class="url" href="https://scholar.google.com/citations?user=-uLaJq4AAAAJ">Google Scholar</a>).</li>
</ul>
</section>
<footer>
<div class="footnotes"><p id="fn-star"><span class="fnmark"><sup>&lowast;</sup></span><span class="mark-real">Also a violinist: Terre Haute Symphony Orchestra, 2005&ndash;2012. The companion paper is at <a class="url" href="{VIOLIN}">violin</a>.</span><span class="mark-anon">Use footnote for providing further information about author (webpage, alternative address).</span></p></div>
<p class="notice"><span class="cr">Homepage. Continuously revised.</span><span class="sub">Submitted to the Internet. Do not distribute.</span></p>
</footer>
</article>
</div>
<div class="sheet">
<article class="paper" lang="en">
<div class="lns" aria-hidden="true"></div>
{contents}
<section id="related">
<h2><span class="secnum">2</span><span>Related work</span></h2>
{rw_html()}
</section>
{posts_html}
<section id="conclusion">
<h2><span class="secnum">{n_last}</span><span>Conclusion</span></h2>
<p>We have presented a computer scientist. Future work includes more languages: the Universal NER project plans a data release roughly once per year (Section&nbsp;<a class="ref" href="#s4">4</a>). Correspondence may be directed through <a class="url tt" href="https://github.com/mayhewsw">github.com/mayhewsw</a>; the violin is addressed in the companion paper (<a class="url" href="{VIOLIN}">violin</a>).</p>
</section>
<section id="ack">
<h2><span>Acknowledgments and Disclosure of Funding</span></h2>
<p><span class="mark-real">Figure&nbsp;<a class="ref" href="#intro">1</a>: Rob Mayhew / ashlaureen photography.</span><span class="mark-anon">Acknowledgments are withheld for anonymity.</span> This homepage received no external funding.</p>
</section>
<section id="refs" class="refsec">
<h2><span>References</span></h2>
<div class="refs"><ol>
{chr(10).join(f'<li id="ref{num[k]}" data-n="{num[k]}">{ref_html(k)}</li>' for k in order)}
</ol></div>
</section>
<section id="appA">
<h2><span class="secnum">A</span><span>Additional sections</span></h2>
<p>Earlier posts, newest first. Each is a complete section on the blog.</p>
<ul class="applist">
{appendix_posts()}
</ul>
</section>
<section id="appB">
<h2><span class="secnum">B</span><span>Additional results</span></h2>
<p>For completeness we report results outside natural language processing (Table&nbsp;<a class="ref" href="#tab2">2</a>). Limitations: the about page lists <i>Known Bugs: None</i>, a claim the author has not independently verified.</p>
<div id="tab2">{running_table()}</div>
</section>
<section id="checklist">
<h2><span>Paper Checklist</span></h2>
<ol class="check">
<li><b>Claims</b><span class="q">Question: Do the main claims made in the abstract and introduction accurately reflect the paper&rsquo;s contributions and scope?</span><span class="q">Answer: <span class="ans-yes">[Yes]</span></span><span class="q">Justification: Every claim about the author is taken from his CV, his old homepage or his blog.</span></li>
<li><b>Limitations</b><span class="q">Question: Does the paper discuss the limitations of the work performed by the authors?</span><span class="q">Answer: <span class="ans-yes">[Yes]</span></span><span class="q">Justification: See Appendix&nbsp;<a class="ref" href="#appB">B</a>.</span></li>
<li><b>Experiment statistical significance</b><span class="q">Question: Does the paper report error bars suitably and correctly defined or other appropriate information about the statistical significance of the experiments?</span><span class="q">Answer: <span class="ans-no">[No]</span></span><span class="q">Justification: Each race in Table&nbsp;<a class="ref" href="#tab2">2</a> was run once.</span></li>
<li><b>Experiments compute resources</b><span class="q">Question: For each experiment, does the paper provide sufficient information on the computer resources needed to reproduce the experiments?</span><span class="q">Answer: <span class="ans-na">[N/A]</span></span><span class="q">Justification: The experiments in Table&nbsp;<a class="ref" href="#tab2">2</a> ran on legs.</span></li>
<li><b>Open access to data and code</b><span class="q">Question: Does the paper provide open access to the data and code?</span><span class="q">Answer: <span class="ans-yes">[Yes]</span></span><span class="q">Justification: <a class="url tt" href="https://github.com/mayhewsw">github.com/mayhewsw</a>.</span></li>
<li><b>Declaration of LLM usage</b><span class="q">Question: Does the paper describe the usage of LLMs if it is an important, original, or non-standard component of the core methods?</span><span class="q">Answer: <span class="ans-na">[N/A]</span></span><span class="q">Justification: The core methods predate LLMs. This page&rsquo;s layout and prose were drafted with an LLM coding assistant from the author&rsquo;s CV, homepage and blog.</span></li>
</ol>
</section>
<p class="pageno">2</p>
</article>
</div>
</main>'''
    if phone:
        body = f'<div class="phone">{body}</div>'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Stephen Mayhew: Computer Scientist</title>
{FONTS}
<style>{CSS}{PHONE_CSS if phone else ""}{":root{--pt:1.6px}" if phone else ""}</style>
</head>
<body>
{body}
</body>
</html>
'''

OUT.mkdir(parents=True, exist_ok=True)
(OUT / "paper.html").write_text(page(False))
(OUT / "paper-phone.html").write_text(page(True))
json.dump({"order": order, "posts": [p["title"] for p in posts]}, open(OUT / "meta.json", "w"), indent=1)
print("ok", len(order), "refs;", len(posts), "posts")
