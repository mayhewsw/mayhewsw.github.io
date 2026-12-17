# v5 · Assembled site

The three pieces wired together as one site:

| Page | What it is | Built from |
| --- | --- | --- |
| `index.html` | Main door: the v1 "classic" split. The left half is violin (photo plus the opening of Fauré's *Après un rêve* engraved in gold); the right half is computer science (a faint ghost of the paper's title block). The hovered half widens; on phones the halves stack. The name's colour inverts across the seam (`mix-blend-mode: difference`). | `tools/home.py` |
| `violin.html` | The Urtext violin side. **Option 01 (Cover) is a placeholder until one is chosen from the shortlist 01, 02, 03, 04, 09.** | `tools/gen-violin.py` (v4) |
| `research.html`, `research-phone.html` | The NeurIPS paper research side. | `tools/gen-research.py` (v3, camera-ready only: the Submission toggle and its line numbers were removed after review) |

Navigation: the door links to both sides. Each side has a violin | research switch and a link back home: "← home" on the violin side, "← Stephen Mayhew" in the research side's toolbar. No page uses JavaScript.

## Rebuild (from this folder)

    python3 tools/home.py . ../../assets tools/svg/motif-gold.svg
    python3 tools/gen-research.py ../.. /tmp/r ../../assets violin.html index.html
    mv /tmp/r/paper.html research.html; mv /tmp/r/paper-phone.html research-phone.html
    PYTHONPATH=<verovio> tools/engrave.sh      # music/<piece>/* -> svg/<piece>/*.svg
    MUSIC=faure python3 tools/gen-violin.py . ../../assets research.html index.html 01   # option: 01, 02, 03, 04, 09; MUSIC=faure|bach

## Review notes (round 1)

- Research side: drop the Camera-ready/Submission toggle; camera-ready only.
- Violin side: options 05, 06, 07, 08 and 10 are out. Avoid a fake gutter shadow between two pages (06, 07), and avoid a fermata over the name (08): it reads as "at rest".

## Review notes (round 2)

- The M-A-Y-H-E-W cipher is gone everywhere: no lyrics under the notes, no "on the name", no cipher footnotes. Unlike B-A-C-H, the letters have no real connection to the music. All notation now uses a plain, newly written theme in D major (`tools/svg/`).
- He likes the blue-grey cover colour (option 01).
- `tools/gen-violin.py` now holds only the shortlisted options.

## Review notes (round 3)

- No invented music: every excerpt is quoted exactly from a real work.
  - **Fauré, *Après un rêve*, Op. 7 No. 1** (default): the voice part, an octave lower, in alto clef. Source: the Mutopia edition of the Choudens 1880 print (CC0). Section labels are lines of Bussine's poem, each with its bars (e.g. Contact = "Je t'appelle, ô nuit", bars 34–38).
  - ~~Bach, WTC I, Fugue 2~~. Replaced in round 4 by **Bach, Sonata No. 1 in G minor for solo violin, BWV 1001**: Adagio bars 1–2 (head), Presto bars 1–24 (page 02) and 1–4, Siciliana bar 1, Fuga bars 1–2 and 3–4. Bach's own one-flat key signature and C time signature. Source: the Mutopia LilyPond edition of the Bach-Gesellschaft 1879 score, converted bar by bar to Humdrum by `tools/music/bach/ly2kern.py`, keeping the edition's voices, beams, slurs, ties and trill.
  - The pitches were checked against the sources (`tools/music/`).
- Beams follow the beat: quarter-note groups in the fugue's common time; triplet and dotted groups in the Fauré's 3/4.
- Alto clef is the viola's clef, while the page copy says violin. Open question.

## Review notes (round 5)

- German removed everywhere. English stays, with French as the second language where there was one.
- New home-page ideas, alongside the shortlist (each works with MUSIC=faure|bach):
  - **11 Blue edition**: the cover blue carries the page. One cream panel holds the head excerpt and the sections; no shadow.
  - **12 Movements**: the site set out as a work in four movements (I Upcoming … IV Contact). Each opens with its passage.
  - **13 Thematic catalogue**: entries SM 1–4, each with an incipit and catalogue fields (scoring, orchestral service, education, recordings).
  - **14 Running staff**: the head excerpt engraved full-width as the hero. Sections run as "systems", with their incipits in the margin like instrument names.
  - **15 One bar on blue**: one bar engraved in cream on the cover blue, with the name in spaced capitals (`svg/<piece>/hero.svg`).
