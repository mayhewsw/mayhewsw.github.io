# v5 · Assembled site

The three pieces wired together as one site:

| Page | What it is | Built from |
| --- | --- | --- |
| `index.html` | Main door: the v1 "classic" split. The left half is violin (photo plus the M-A-Y-H-E-W motif engraved in gold); the right half is computer science (a faint ghost of the paper's title block). The hovered half widens; on phones the halves stack. The name's colour inverts across the seam (`mix-blend-mode: difference`). | `tools/home.py` |
| `violin.html` | The Urtext violin side. **Option 01 (Cover) is a placeholder until one is chosen.** | `tools/gen-violin.py` (v4) |
| `research.html`, `research-phone.html` | The NeurIPS paper research side. | `tools/gen-research.py` + `tools/lines.py` (v3) |

Navigation: the door links to both sides. Each side has a violin | research switch and a link back home: "← home" on the violin side, "← Stephen Mayhew" in the research side's toolbar. No page uses JavaScript.

## Rebuild (from this folder)

    python3 tools/home.py . ../../assets tools/svg/motif-gold.svg
    python3 tools/gen-research.py ../.. /tmp/r ../../assets violin.html index.html
    mv /tmp/r/paper.html research.html; mv /tmp/r/paper-phone.html research-phone.html
    python3 tools/lines.py "$PWD/research.html" 1440; python3 tools/lines.py "$PWD/research-phone.html" 390
    python3 tools/gen-violin.py . ../../assets research.html index.html 01   # 01-10 picks the violin option
