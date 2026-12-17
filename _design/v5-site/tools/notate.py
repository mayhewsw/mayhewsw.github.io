#!/usr/bin/env python3
"""notate.py: engrave a short passage of music into a self-contained, CSS-scalable inline SVG.

Input:  ABC (default), MEI, Humdrum **kern, MusicXML or Plaine & Easie (auto-detected).
Output: one <svg> element. No width/height, only a viewBox, so it scales with CSS. Glyphs are
        drawn from <defs> inside the SVG (no web font needed). All ids carry a unique prefix,
        so any number of these SVGs can be pasted into one HTML page. No JavaScript involved.
Engine: Verovio (https://www.verovio.org), installed in the scratchpad pylib.

USAGE
  PY=/tmp/claude-1000/s/845859147701/scratchpad
  PYTHONPATH=$PY/pylib python3 $PY/scripts/notate.py tune.abc -o tune.svg
  python3 notate.py -e 'X:1\\nM:3/4\\nL:1/4\\nK:C\\nF A d | A e b |]' -o motif.svg --label "MAYHEW motif"
  python3 notate.py passage.mei -o passage.svg --font Bravura --color "#1d2b33" --text-font inherit
  cat x.krn | python3 notate.py - --from humdrum > x.svg

  Useful options (see --help):  --font Leipzig|Bravura|Leland|Gootville|Petaluma   --header (keep title)
  --size staff|fluid|none   --staff-height 26px   --color CSS   --staff-color CSS   --text-font CSS
  --first-bar N   --bar-numbers system|every|none   --breaks none|auto|line|encoded  --page-width N
  --scale N   --id-prefix STR   --label TEXT   --css 'g.dynam{...}'   --preset urtext|verovio
  --opt verovioOption=value (repeatable)   --html page.html (preview page)   --mei-out x.mei

ABC EXTENSIONS (implemented here; Verovio's own ABC importer drops these)
  !0! .. !5!      fingering above the note (standard ABC)          !fing:4-3!   any fingering text
  .( ... )        dotted slur (ABC 2.1) -> drawn DASHED            .-           dashed tie
  !courtesy!      accidental in round brackets (ABC 2.1)           !bracket!    accidental in [square brackets]
  !editorial!     accidental small above the note (musica ficta)   !(.)!        staccato in brackets
  !(p)! !(mf)!    bracketed (editorial) dynamic                    !(fermata)!  bracketed fermata
  !str:II!        string indication, upright, below                !fn:1)!      footnote marker above
  !expr:dolce!    italic expression text below                     !reh:A!      boxed rehearsal letter
  !above:Solo!    upright text above      !below:txt!  below       !fine!       Fine
  !V.S.!          "V.S." below the note   "^Tutti" / "_text"  upright text above / below
  Native in Verovio: !p! !mf! !f! ..., !trill! (T), !fermata! (H), !upbow! (u), !downbow! (v), "." staccato,
  !accent!, !tenuto!, !segno! !coda! !D.C.! !D.S.!, (3 tuplets, [chords], {grace} notes, w: lyrics.
  Q:"Allegro moderato" prints a tempo word (no metronome mark unless you add one: Q:"Allegro" 1/4=120).
"""
import argparse
import hashlib
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

PYLIB = os.environ.get('NOTATE_PYLIB', '')
if PYLIB not in sys.path:
    sys.path.insert(0, PYLIB)
import verovio  # noqa: E402

MEI_NS = 'http://www.music-encoding.org/ns/mei'
XML_ID = '{http://www.w3.org/XML/1998/namespace}id'
ET.register_namespace('', MEI_NS)
ET.register_namespace('xlink', 'http://www.w3.org/1999/xlink')


def q(tag):
    return '{%s}%s' % (MEI_NS, tag)


# ----------------------------------------------------------------------------- input detection
def detect_format(data):
    s = data.lstrip()
    if s.startswith('**') or re.search(r'^\*\*kern', data, re.M):
        return 'humdrum'
    if '<score-partwise' in data or '<score-timewise' in data:
        return 'musicxml'
    if '<mei' in data:
        return 'mei'
    if re.search(r'^@data:', data, re.M) or re.search(r'^@clef:', data, re.M):
        return 'pae'
    if re.search(r'^\s*K:', data, re.M) or re.search(r'^\s*X:', data, re.M):
        return 'abc'
    raise SystemExit('notate.py: cannot detect input format; use --from')


# ----------------------------------------------------------------------------- ABC pre-processing
DYN_RE = r'p{1,4}|mp|mf|f{1,4}|sfz?|sffz|fp|sfp|rfz?|fz'


class AbcPrep:
    """Turns the ABC extensions into annotation markers ("^@@n") that Verovio keeps as <harm>
    elements attached to the following note; post_mei() then rewrites them as real MEI."""

    def __init__(self):
        self.actions = []

    def marker(self, action):
        self.actions.append(action)
        return '"^@@%d"' % (len(self.actions) - 1)

    def deco(self, name):
        n = name.strip()
        if re.fullmatch(r'[0-5]', n):
            return self.marker(('fing', n))
        for key, kind in (('fing:', 'fing'), ('fn:', 'fn'), ('reh:', 'reh')):
            if n.startswith(key):
                return self.marker((kind, n[len(key):]))
        if n.startswith('str:'):
            return self.marker(('text', 'below', n[4:], 'normal'))
        if n.startswith('expr:'):
            return self.marker(('text', 'below', n[5:], 'italic'))
        if n.startswith('above:'):
            return self.marker(('text', 'above', n[6:], 'normal'))
        if n.startswith('below:'):
            return self.marker(('text', 'below', n[6:], 'normal'))
        if n == 'courtesy':
            return self.marker(('accid', 'paren'))
        if n == 'bracket':
            return self.marker(('accid', 'brack'))
        if n == 'editorial':
            return self.marker(('accid', 'edit'))
        m = re.fullmatch(r'\((%s)\)' % DYN_RE, n)
        if m:
            return self.marker(('dynam', m.group(1)))
        if n in ('(.)', '(staccato)'):
            return self.marker(('artic', 'stacc'))
        if n in ('(>)', '(accent)'):
            return self.marker(('artic', 'acc'))
        if n in ('(fermata)', '(H)'):
            return self.marker(('fermata',))
        if n == 'fine':
            return self.marker(('repeatMark', 'fine'))
        if n in ('V.S.', 'VS', 'vs'):
            return self.marker(('text', 'below', 'V.S.', 'normal'))
        return None  # leave it to Verovio

    def body_line(self, line):
        out = []
        i, n = 0, len(line)
        acc_start = None      # index in out where pending accidentals began
        last_start = None     # index in out where the last note/chord began
        chord_start = None
        while i < n:
            c = line[i]
            if c == '%':
                out.append(line[i:])
                break
            if c == '"':
                j = line.find('"', i + 1)
                if j < 0:
                    out.append(line[i:])
                    break
                text = line[i + 1:j]
                if text[:1] in ('^', '_', '<', '>', '@') and not text.startswith('@@'):
                    place = 'below' if text[0] == '_' else 'above'
                    out.append(self.marker(('text', place, text[1:], 'normal')))
                else:
                    out.append(line[i:j + 1])  # chord symbol, keep
                i = j + 1
                continue
            if c == '!':
                j = line.find('!', i + 1)
                if j < 0:
                    out.append(line[i:])
                    break
                rep = self.deco(line[i + 1:j])
                out.append(rep if rep is not None else line[i:j + 1])
                i = j + 1
                continue
            if c == '[' and re.match(r'\[[A-Za-z]:', line[i:i + 3]):  # inline field [K:..]
                j = line.find(']', i)
                j = n - 1 if j < 0 else j
                out.append(line[i:j + 1])
                i = j + 1
                continue
            if c == '.' and line[i + 1:i + 2] == '(':
                out.append('(' + self.marker(('slur', 'dashed')))
                i += 2
                continue
            if c == '.' and line[i + 1:i + 2] == '-':
                if last_start is not None:
                    out.insert(last_start, self.marker(('tie', 'dashed')))
                out.append('-')
                i += 2
                continue
            if c == '[':
                chord_start = acc_start if acc_start is not None else len(out)
                acc_start = None
                out.append(c)
                i += 1
                continue
            if c == ']' and chord_start is not None:
                out.append(c)
                last_start, chord_start = chord_start, None
                i += 1
                continue
            if c in '^_=':
                if acc_start is None:
                    acc_start = len(out)
                out.append(c)
                i += 1
                continue
            if c in 'ABCDEFGabcdefg':
                start = acc_start if acc_start is not None else len(out)
                acc_start = None
                if chord_start is None:
                    last_start = start
                out.append(c)
                i += 1
                continue
            out.append(c)
            i += 1
        return ''.join(out)

    def run(self, src, keep_header):
        lines = src.replace('\r\n', '\n').split('\n')
        out, in_body = [], False
        if not any(re.match(r'\s*X:', l) for l in lines):
            out.append('X:1')
        if not keep_header and not any(re.match(r'\s*T:', l) for l in lines):
            out.append('T:incipit')
        for line in lines:
            if not in_body:
                out.append(line)
                if re.match(r'\s*K:', line):
                    in_body = True
                continue
            if re.match(r'\s*(%|[A-Za-z]:)', line):  # comments, w: lyrics, fields
                out.append(line)
                continue
            out.append(self.body_line(line))
        return '\n'.join(out) + '\n'


# ----------------------------------------------------------------------------- MEI post-processing
def post_mei(mei, actions, first_bar=None, warn=print):
    root = ET.fromstring(mei.encode('utf-8'))
    byid = {el.get(XML_ID): el for el in root.iter() if el.get(XML_ID)}
    parent = {c: p for p in root.iter() for c in p}
    counter = [0]

    def nid():
        counter[0] += 1
        return 'nx%d' % counter[0]

    # Verovio's ABC importer writes some tie @startid without '#'
    for el in root.iter():
        for att in ('startid', 'endid'):
            v = el.get(att)
            if v and not v.startswith('#'):
                el.set(att, '#' + v)

    def related(tid):
        ids = {tid}
        el = byid.get(tid)
        if el is None:
            return ids
        if el.tag == q('chord'):
            ids |= {n.get(XML_ID) for n in el.iter(q('note'))}
        p = parent.get(el)
        if p is not None and p.tag == q('chord'):
            ids.add(p.get(XML_ID))
        return ids

    def notes_of(tid):
        el = byid.get(tid)
        if el is None:
            return []
        if el.tag == q('note'):
            return [el]
        ns = list(el.iter(q('note')))
        with_acc = [x for x in ns if x.find(q('accid')) is not None]
        return with_acc or ns

    def add_ctrl(measure, tag, attrs, text=None, rend=None):
        attrs = dict(attrs)
        attrs[XML_ID] = nid()
        el = ET.SubElement(measure, q(tag), attrs)
        if rend is not None:
            r = ET.SubElement(el, q('rend'), rend)
            r.text = text
        elif text is not None:
            el.text = text
        return el

    for harm in list(root.iter(q('harm'))):
        txt = (''.join(harm.itertext()) or '').strip()
        m = re.fullmatch(r'@@(\d+)', txt)
        if not m:
            continue
        act = actions[int(m.group(1))]
        tid = (harm.get('startid') or '').lstrip('#')
        measure = parent[harm]
        measure.remove(harm)
        kind = act[0]
        start = {'startid': '#' + tid}
        if kind == 'fing':
            add_ctrl(measure, 'fing', dict(start, place='above'), act[1])
        elif kind == 'fn':
            add_ctrl(measure, 'dir', dict(start, place='above', type='footnote-ref'), act[1],
                     rend={'fontsize': 'small', 'fontstyle': 'normal'})
        elif kind == 'reh':
            add_ctrl(measure, 'reh', start, act[1], rend={'rend': 'box'})
        elif kind == 'text':
            _, place, text, style = act
            add_ctrl(measure, 'dir', dict(start, place=place), text, rend={'fontstyle': style})
        elif kind == 'dynam':
            add_ctrl(measure, 'dynam', dict(start, enclose='paren'), act[1])
        elif kind == 'fermata':
            add_ctrl(measure, 'fermata', dict(start, enclose='paren', place='above'))
        elif kind == 'repeatMark':
            add_ctrl(measure, 'repeatMark', dict(start, func=act[1], place='above'))
        elif kind == 'artic':
            target = byid.get(tid)  # a note or a chord: the bracketed articulation goes on it
            if target is not None:
                ET.SubElement(target, q('artic'), {XML_ID: nid(), 'artic': act[1], 'enclose': 'paren'})
        elif kind == 'accid':
            for note in notes_of(tid):
                acc = note.find(q('accid'))
                if acc is None:
                    val = note.get('accid') or note.get('accid.ges') or 'n'
                    acc = ET.SubElement(note, q('accid'), {XML_ID: nid(), 'accid': val})
                if act[1] == 'paren':
                    acc.set('enclose', 'paren')
                elif act[1] == 'brack':
                    acc.set('enclose', 'brack')
                else:
                    acc.set('func', 'edit')
                    acc.set('place', 'above')
        elif kind in ('slur', 'tie'):
            ids = related(tid)
            hits = [s for s in root.iter(q(kind)) if (s.get('startid') or '').lstrip('#') in ids]
            if not hits:
                warn('notate.py: no %s found starting at %s for a dashed %s' % (kind, tid, kind))
            for s in hits:
                s.set('lform', act[1])

    if first_bar is not None:
        for k, meas in enumerate(root.iter(q('measure'))):
            meas.set('n', str(first_bar + k))
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(root, encoding='unicode')


# ----------------------------------------------------------------------------- SVG post-processing
PRESETS = {
    # Urtext house style: tempo words in roman (not bold), bar numbers upright and small,
    # fingering bold, boxed rehearsal letters bold.
    'urtext': ('{P} g.tempo{{font-weight:normal}} {P} g.mNum{{font-style:normal}} '
               '{P} g.fing{{font-weight:bold}} {P} g.reh{{font-weight:bold}}'),
    'verovio': '',
}


def scope_css(css, prefix):
    """Prefix every selector of a small stylesheet with #prefix so inline SVGs don't leak styles."""
    out = []
    for block in re.findall(r'([^{}]+)\{([^{}]*)\}', css):
        sels = ','.join('#%s %s' % (prefix, s.strip()) if not s.strip().startswith('#' + prefix) else s.strip()
                        for s in block[0].split(','))
        out.append('%s{%s}' % (sels, block[1]))
    return ''.join(out)


def finalize_svg(svg, a, prefix):
    svg = re.sub(r'<\?xml[^>]*\?>\s*', '', svg).strip()
    svg = re.sub(r'<!DOCTYPE[^>]*>\s*', '', svg)
    root_id = re.search(r'<svg\b[^>]*\sid="([^"]+)"', svg).group(1)
    ids = set(re.findall(r'\sid="([^"]+)"', svg))

    def new(i):
        return prefix if i == root_id else '%s-%s' % (prefix, i)

    # 1. scope Verovio's own stylesheet to the new root id
    svg = re.sub(r'(<style[^>]*>)(.*?)(</style>)',
                 lambda m: m.group(1) + re.sub(r'#%s\b' % re.escape(root_id), '#' + prefix, m.group(2)) + m.group(3),
                 svg, count=1, flags=re.S)
    # 2. unique ids and references
    svg = re.sub(r'(\sid=")([^"]+)(")', lambda m: m.group(1) + new(m.group(2)) + m.group(3), svg)
    svg = re.sub(r'((?:xlink:)?href="#)([^"]+)(")',
                 lambda m: m.group(1) + (new(m.group(2)) if m.group(2) in ids else m.group(2)) + m.group(3), svg)
    svg = re.sub(r'(\s(?:startid|endid|data-id)="#?)([^"]+)(")',
                 lambda m: m.group(1) + (new(m.group(2)) if m.group(2) in ids else m.group(2)) + m.group(3), svg)
    if not a.keep_desc:
        svg = re.sub(r'\s*<desc>Engraved by Verovio[^<]*</desc>', '', svg)

    # 3. colour and text font on the inner definition-scale <svg>
    def fix_inner(m):
        tag = m.group(0)
        if a.color:
            tag = re.sub(r'\scolor="[^"]*"', ' color="%s"' % a.color, tag)
        else:
            tag = re.sub(r'\scolor="[^"]*"', '', tag)  # inherit CSS color from the page
        if a.text_font:
            tag = re.sub(r'\sfont-family="[^"]*"', ' font-family="%s"' % a.text_font.replace('"', "'"), tag)
        return tag
    svg = re.sub(r'<svg\b[^>]*class="definition-scale"[^>]*>', fix_inner, svg, count=1)

    # 4. extra scoped CSS (preset + user CSS + staff colour)
    css = PRESETS[a.preset].format(P='#' + prefix)
    if a.staff_color:
        css += ' #%s g.staff>path{stroke:%s}' % (prefix, a.staff_color)
    if a.css:
        css += ' ' + scope_css(a.css, prefix)
    if css.strip():
        svg = re.sub(r'</style>', css.strip() + '</style>', svg, count=1)

    # 5. geometry: viewBox, staff height -> CSS sizing
    vb = [float(x) for x in re.search(r'<svg\b[^>]*viewBox="([^"]+)"', svg).group(1).split()]
    inner = re.search(r'class="definition-scale"[^>]*viewBox="([^"]+)"', svg)
    ivb = [float(x) for x in inner.group(1).split()] if inner else vb
    k = vb[2] / ivb[2] if ivb[2] else 1.0
    staff = re.search(r'class="staff">\s*((?:<path d="M[-\d.]+ [-\d.]+ L[-\d.]+ [-\d.]+"[^>]*/>\s*){5})', svg)
    staff_h = None
    if staff:
        ys = [float(y) for y in re.findall(r'd="M[-\d.]+ ([-\d.]+) L', staff.group(1))]
        staff_h = (max(ys) - min(ys)) * k
    info = {'id': prefix, 'viewBox': vb, 'staff_height_units': staff_h,
            'width_in_staff_heights': round(vb[2] / staff_h, 4) if staff_h else None,
            'height_in_staff_heights': round(vb[3] / staff_h, 4) if staff_h else None}

    style = ''
    if a.size == 'staff' and staff_h:
        sh = a.staff_height or 'var(--staff-height, 24px)'
        style = 'width:calc(%s * %.4f);max-width:100%%;height:auto;display:inline-block;vertical-align:middle' % (
            sh, vb[2] / staff_h)
    elif a.size == 'fluid':
        style = 'width:100%;height:auto;display:block'
    attrs = ' class="%s"' % ('notation ' + a.svg_class).strip()
    if style:
        attrs += ' style="%s"' % style
    if a.label:
        attrs += ' role="img" aria-label="%s"' % a.label.replace('"', '&quot;')
    svg = re.sub(r'<svg\b', '<svg' + attrs, svg, count=1)
    if a.label:
        svg = re.sub(r'(<svg\b[^>]*>)', lambda m: m.group(1) + '<title>%s</title>' % (
            a.label.replace('&', '&amp;').replace('<', '&lt;')), svg, count=1)
    if a.minify:
        svg = re.sub(r'>\s+<', '><', svg)
    return svg, info


# ----------------------------------------------------------------------------- main
def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('input', nargs='?', help='input file (ABC/MEI/Humdrum/MusicXML/PAE) or - for stdin')
    p.add_argument('-e', '--expr', help='music given inline; "\\n" is turned into newlines')
    p.add_argument('--from', dest='fmt', choices=['auto', 'abc', 'mei', 'humdrum', 'musicxml', 'pae'], default='auto')
    p.add_argument('-o', '--out', help='write the SVG here (default: stdout)')
    p.add_argument('--font', default='Leipzig', choices=['Leipzig', 'Bravura', 'Leland', 'Gootville', 'Petaluma'],
                   help='SMuFL music font (Leipzig = classic German engraving; default)')
    p.add_argument('--scale', type=int, default=40, help='Verovio scale (only changes viewBox units)')
    p.add_argument('--page-width', type=int, default=2100, help='line length for --breaks auto (Verovio units)')
    p.add_argument('--breaks', default='none', choices=['none', 'auto', 'line', 'encoded', 'smart'],
                   help='none = one system (incipit); auto = fill page width, justified')
    p.add_argument('--header', action='store_true', help='keep the title/composer header (hidden by default)')
    p.add_argument('--first-bar', type=int, help='number the first bar N (bar numbers then show at system starts)')
    p.add_argument('--bar-numbers', default='system', choices=['system', 'every', 'none'])
    p.add_argument('--size', default='staff', choices=['staff', 'fluid', 'none'],
                   help='staff: width tied to a staff height (consistent across incipits); fluid: 100%% width')
    p.add_argument('--staff-height', help='CSS length for one staff (default var(--staff-height, 24px))')
    p.add_argument('--color', help='CSS colour for the music (default: inherit page colour)')
    p.add_argument('--staff-color', help='CSS colour for staff lines only')
    p.add_argument('--text-font', help='CSS font-family for tempo/text (e.g. inherit, or "Bodoni Moda, serif")')
    p.add_argument('--preset', default='urtext', choices=['urtext', 'verovio'], help='house style tweaks')
    p.add_argument('--css', help='extra CSS, auto-scoped to this SVG, e.g. "g.fing{fill:#555}"')
    p.add_argument('--label', help='accessible name (aria-label + <title>)')
    p.add_argument('--id-prefix', help='prefix for all ids (default: derived from output name + content hash)')
    p.add_argument('--svg-class', default='', help='extra class on the root <svg>')
    p.add_argument('--keep-desc', action='store_true', help='keep the "Engraved by Verovio" <desc>')
    p.add_argument('--minify', action='store_true', help='strip whitespace between tags')
    p.add_argument('--opt', action='append', default=[], metavar='KEY=VALUE', help='any Verovio option')
    p.add_argument('--html', help='also write a minimal preview page with the SVG inline')
    p.add_argument('--mei-out', help='also write the MEI that was engraved (edit it for fine control)')
    p.add_argument('--abc-out', help='also write the pre-processed ABC (debugging)')
    p.add_argument('--quiet', action='store_true')
    a = p.parse_args(argv)

    if a.expr is not None:
        data = a.expr.replace('\\n', '\n')
    elif a.input in (None, '-'):
        data = sys.stdin.read()
    else:
        with open(a.input, encoding='utf-8') as fh:
            data = fh.read()
    fmt = detect_format(data) if a.fmt == 'auto' else a.fmt
    say = (lambda *x: None) if a.quiet else (lambda *x: print(*x, file=sys.stderr))

    opts = {
        'svgViewBox': True, 'svgRemoveXlink': True, 'adjustPageHeight': True,
        'adjustPageWidth': a.breaks == 'none', 'breaks': a.breaks, 'scale': a.scale,
        'pageWidth': a.page_width if a.breaks != 'none' else 60000, 'font': a.font,
        'header': 'auto' if a.header else 'none', 'footer': 'none',
        'pageMarginLeft': 0, 'pageMarginRight': 0, 'pageMarginTop': 10, 'pageMarginBottom': 10,
        'smuflTextFont': 'embedded', 'xmlIdChecksum': True,
    }
    if a.bar_numbers == 'every':
        opts['mnumInterval'] = 1
    for kv in a.opt:
        k, _, v = kv.partition('=')
        try:
            opts[k] = json.loads(v)
        except ValueError:
            opts[k] = v

    tk = verovio.toolkit()
    actions = []
    if fmt == 'abc':
        prep = AbcPrep()
        data = prep.run(data, a.header)
        actions = prep.actions
        if a.abc_out:
            open(a.abc_out, 'w', encoding='utf-8').write(data)
    tk.setOptions(dict(opts, inputFrom=fmt))
    if not tk.loadData(data):
        raise SystemExit('notate.py: Verovio could not read the input:\n' + tk.getLog())
    log = tk.getLog().strip()
    # Round-trip through MEI so the extensions, bar numbers and fixes can be applied.
    mei = post_mei(tk.getMEI(), actions, a.first_bar, warn=say)
    if a.bar_numbers == 'none':
        mei = re.sub(r'(<measure\b[^>]*?)\sn="[^"]*"', r'\1', mei)
    if a.mei_out:
        open(a.mei_out, 'w', encoding='utf-8').write(mei)
    tk2 = verovio.toolkit()
    tk2.setOptions(dict(opts, inputFrom='mei'))
    if not tk2.loadData(mei):
        raise SystemExit('notate.py: Verovio could not re-read the processed MEI:\n' + tk2.getLog())
    log2 = tk2.getLog().strip()
    if tk2.getPageCount() > 1:
        say('notate.py: warning: output has %d pages; only page 1 is written (use --breaks none or a wider --page-width)'
            % tk2.getPageCount())
    svg = tk2.renderToSVG(1)

    prefix = a.id_prefix
    if not prefix:
        base = re.sub(r'[^A-Za-z0-9]+', '-', os.path.splitext(os.path.basename(a.out or 'notation'))[0]).strip('-')
        prefix = 'n-%s-%s' % (base or 'x', hashlib.sha1((data + json.dumps(opts, sort_keys=True)).encode()).hexdigest()[:6])
    svg, info = finalize_svg(svg, a, prefix)

    if a.out:
        with open(a.out, 'w', encoding='utf-8') as fh:
            fh.write(svg + '\n')
    else:
        sys.stdout.write(svg + '\n')
    if a.html:
        with open(a.html, 'w', encoding='utf-8') as fh:
            fh.write('<!doctype html>\n<html lang="en"><meta charset="utf-8"><title>%s</title>\n'
                     '<style>body{margin:48px;background:#fbfaf6;color:#161616;font-family:Georgia,serif;'
                     '--staff-height:32px}</style>\n<body>\n%s\n</body></html>\n' % (a.label or 'notation', svg))
    for msg in (log, log2):
        for line in msg.splitlines():
            if 'Annotations are not fully support' in line or 'Title field missing' in line:
                continue  # expected: our markers travel as annotations
            say('verovio: ' + line)
    say('notate.py: %s  %s  viewBox=%s  width=%s staff-heights  %d bytes' % (
        fmt, prefix, ' '.join('%g' % v for v in info['viewBox']), info['width_in_staff_heights'], len(svg)))
    return svg, info


if __name__ == '__main__':
    main()
