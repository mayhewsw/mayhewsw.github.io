# v5 · Assembled site

The three pieces wired together as one site:

| Page | What it is | Built from |
| --- | --- | --- |
| `index.html` | Main door: the v1 "classic" split. The left half is violin (photo plus the opening of the theme engraved in gold); the right half is computer science (a faint ghost of the paper's title block). The hovered half widens; on phones the halves stack. The name's colour inverts across the seam (`mix-blend-mode: difference`). | `tools/home.py` |
| `violin.html` | The Urtext violin side. **Option 01 (Cover) is a placeholder until one is chosen from the shortlist 01, 02, 03, 04, 09.** | `tools/gen-violin.py` (v4) |
| `research.html`, `research-phone.html` | The NeurIPS paper research side. | `tools/gen-research.py` (v3, camera-ready only: the Submission toggle and its line numbers were removed after review) |

Navigation: the door links to both sides. Each side has a violin | research switch and a link back home: "← home" on the violin side, "← Stephen Mayhew" in the research side's toolbar. No page uses JavaScript.

## Rebuild (from this folder)

    python3 tools/home.py . ../../assets tools/svg/motif-gold.svg
    python3 tools/gen-research.py ../.. /tmp/r ../../assets violin.html index.html
    mv /tmp/r/paper.html research.html; mv /tmp/r/paper-phone.html research-phone.html
    python3 tools/gen-violin.py . ../../assets research.html index.html 01   # picks the violin option: shortlist 01, 02, 03, 04, 09

## Review notes (round 1)

- Research side: drop the Camera-ready/Submission toggle; camera-ready only.
- Violin side: options 05, 06, 07, 08 and 10 are out. Avoid a fake gutter shadow between two pages (06, 07), and avoid a fermata over the name (08): it reads as "at rest".

## Review notes (round 2)

- The M-A-Y-H-E-W cipher is gone everywhere: no lyrics under the notes, no "on the name", no cipher footnotes. Unlike B-A-C-H, the letters have no real connection to the music. All notation now uses a plain, newly written theme in D major (`tools/svg/`).
- He likes the blue-grey cover colour (option 01).
- `tools/gen-violin.py` now holds only the shortlisted options.
