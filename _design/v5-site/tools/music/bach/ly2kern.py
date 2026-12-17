#!/usr/bin/env python3
"""Quote bars from a Mutopia LilyPond file of BWV 1001 as Humdrum **kern, one spine per voice.
usage: ly2kern.py FILE.ly FIRST LAST "Voice1,Voice2" METER [TEMPO] > out.krn
Handles the subset these files use: \\relative, notes/rests/spacers, chords <...>, dots, ties ~,
slurs ( ), beams [ ] (all postfix, as in LilyPond), \\trill. Beams are taken from the edition."""
import re, sys
from fractions import Fraction as F

def voice_text(src, name):
    i = re.search(r'^%s\s*=\s*\\relative\s+([a-g](?:is|es|s)*[\',]*)\s*\{' % name, src, re.M)
    start, depth, j = i.end(), 1, i.end()
    while depth:
        depth += {'{': 1, '}': -1}.get(src[j], 0); j += 1
    return i.group(1), src[start:j - 1]

STEPS = 'cdefgab'
def octave_of(ref):            # ref like g'' -> (step, octave) with c'=4
    return (ref[0], 3 + ref.count("'") - ref.count(','))

def parse(ref, body):
    body = re.sub(r'%.*', '', body)
    body = re.sub(r'[\^_]?\\markup\s*\{[^}]*\}', '', body)
    body = re.sub(r'\\(stemUp|stemDown|stemNeutral|repeat volta \d+|bar "[^"]*")', '', body)
    body = re.sub(r'<<(.*?)\\\\.*?>>', r'\1', body, flags=re.S)   # << a \\ b >>: keep the first voice (outside our bars)
    body = body.replace('{', ' ').replace('}', ' ')
    tok = re.compile(r"<[^>]*>[\d.]*(?:\*\d+/\d+)?|[a-g](?:is|es|s)*[',]*\d*\.*|[rsR]\d*\.*(?:\*\d+/\d+)?|\\trill|\\fermata|\\\w+|[\[\]()~|]")
    cur = octave_of(ref); dur = '4'; bar = 1; ev = []
    def rel(n, octs, base):
        i0, i1 = STEPS.index(base[0]), STEPS.index(n); up = (i1 - i0) % 7
        o = base[1] + (1 if up <= 3 and i1 < i0 else 0) - (1 if up > 3 and i1 > i0 else 0)
        return (n, o + octs.count("'") - octs.count(','))
    for t in tok.findall(body):
        if t == '|': bar += 1; continue
        if t in '[]()~' or t in ('\\trill', '\\fermata'):
            if ev: ev[-1]['marks'].append(t)
            continue
        if t.startswith('\\'): continue
        if t[0] == '<':
            m = re.match(r'<([^>]*)>([\d.]*)', t); d = m.group(2)
            if re.match(r'\d', d or ''): dur = d
            notes = []; base = cur; first = None
            for nt in m.group(1).split():
                mm = re.match(r"([a-g])((?:is|es|s)*)([',]*)", nt)
                if not mm: sys.exit("cannot read chord note %r in %r" % (nt, t))
                n, acc, octs = mm.groups()
                base = rel(n, octs, base); notes.append((base, acc)); first = first or base
            cur = first; ev.append(dict(bar=bar, notes=notes, dur=dur, kind='n', marks=[])); continue
        m = re.match(r"([a-g])((?:is|es|s)*)([',]*)(\d*)(\.*)", t)
        if m:
            n, acc, octs, d, dots = m.groups()
            if d: dur = d + dots
            elif dots: dur = re.sub(r'\.*$', '', dur) + dots
            cur = rel(n, octs, cur); ev.append(dict(bar=bar, notes=[(cur, acc)], dur=dur, kind='n', marks=[])); continue
        m = re.match(r"([rsR])(\d*)(\.*)(?:\*(\d+)/(\d+))?", t)
        k, d, dots, a, b = m.groups()
        if d: dur = d + dots
        mult = F(int(a), int(b)) if a else F(1)
        ev.append(dict(bar=bar, notes=[], dur=dur, kind=k, mult=mult, marks=[]))
    return ev

def length(d, mult=F(1)):
    n = int(re.match(r'\d+', d).group()); dots = d.count('.')
    l = F(1, n); add = l
    for _ in range(dots): add /= 2; l += add
    return l * mult

def kpitch(step, octv, acc):
    a = {'': '', 'is': '#', 'es': '-', 's': '-', 'isis': '##', 'eses': '--'}[acc]
    if octv >= 4: p = step * (octv - 3)
    else: p = step.upper() * (4 - octv)
    return p + a

def tokens(ev):
    """-> list of (bar, onset-in-bar, kern token)"""
    out = []; tie_open = set(); pos = {}
    for e in ev:
        b = e['bar']; t0 = pos.get(b, F(0))
        L = length(e['dur'], e.get('mult', F(1)))
        if e['kind'] in 'rR': tok = e['dur'] + 'r'
        elif e['kind'] == 's': tok = e['dur'] + 'ryy'
        else:
            parts = []
            tied = '~' in e['marks']
            for (st, o), acc in e['notes']:
                key = (st, o, acc)
                pre = ('[' if tied and key not in tie_open else '')
                suf = (']' if key in tie_open and not tied else '_' if key in tie_open else '')
                parts.append((pre, e['dur'] + kpitch(st, o, acc), suf))
            tie_open = {(st, o, acc) for (st, o), acc in e['notes']} if tied else set()
            sl0 = '(' if '(' in e['marks'] else ''
            tail = (')' if ')' in e['marks'] else '') + ('L' if '[' in e['marks'] else '') + ('J' if ']' in e['marks'] else '') + ('T' if '\\trill' in e['marks'] else '')
            parts[0] = (sl0 + parts[0][0], parts[0][1], parts[0][2] + tail)
            tok = ' '.join(p + m + s for p, m, s in parts)
        out.append((b, t0, tok)); pos[b] = t0 + L
    return out

def main():
    f, first, last, names, meter = sys.argv[1:6]
    tempo = sys.argv[6] if len(sys.argv) > 6 else None
    first, last = int(first), int(last); src = open(f).read()
    vs = []
    for nm in names.split(','):
        ref, body = voice_text(src, nm)
        vs.append([x for x in tokens(parse(ref, body)) if first <= x[0] <= last])
    if len(vs) > 1:   # stems: top voice up, the others down, as engraved in the edition
        stem = lambda tok, c: ' '.join(p if 'r' in re.sub(r'[^a-gA-Gr]', '', p)[:1] or 'r' in p else p + c for p in tok.split(' '))
        vs = [[(b, t, stem(tok, '/' if i == 0 else '\\')) for (b, t, tok) in v] for i, v in enumerate(vs)]
    n = len(vs); J = lambda xs: '\t'.join(xs)
    # one **kern spine, split into layers (*^) so all voices share the staff, as in the edition
    lines = ['**kern', '*clefG2', '*k[b-]', '*M' + meter] + (['*met(c)'] if meter == '4/4' else []) 
    for k in range(1, n):
        lines.append(J(['*^'] + ['*'] * (k - 1)))
    for b in range(first, last + 1):
        lines.append(J(['=%d' % b] * n))
        if b == first and tempo:
            lines.append(J(['!LO:TX:a:B:t=' + tempo] + ['!'] * (n - 1)))
        times = sorted({t for v in vs for (bb, t, _) in v if bb == b})
        for t in times:
            lines.append(J([next((tok for (bb, tt, tok) in v if bb == b and tt == t), '.') for v in vs]))
    lines.append(J(['=='] * n))
    if n > 1:
        lines.append(J(['*v'] * n))
    lines.append('*-')
    print('\n'.join(lines))

main()
