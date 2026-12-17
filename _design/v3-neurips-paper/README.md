# v3 · NeurIPS paper (research side)

The research side reads as a NeurIPS paper titled **Stephen Mayhew: Computer Scientist**.

- `paper.html` is the desktop page (1440px); `paper-phone.html` is the 390px reflow.
- Typography follows the official NeurIPS 2025/2026 style files: Times (Tinos) 10pt on 10.95pt at 1pt = 1.7px, a 5.5in text block, 4pt and 1pt title rules, a centred bold Abstract with a 3pc indent on both sides, `\large\bf` numbered sections, `\parindent 0` and `\parskip 5.5pt`, a 2in footnote rule, natbib-numeric references in `\small`, booktabs tables, and hyperref's default link boxes (red for internal references, green for citations, cyan for URLs).
- **Sections:** the Abstract is the bio; 1 Introduction is the background, with Table 1 listing the LORELEI languages. 2 Related work cites all 26 entries of `publications.bib`, grouped into run-in `\paragraph` heads. Sections 3–10 are the eight most recent blog posts, each quoting its excerpt and first paragraph verbatim; Appendix A lists the older posts. Appendix B has the race PRs from `about.html`, presented as a results table. The paper checklist uses the official colours: [Yes] blue, [No] orange, [N/A] gray.
- **Camera-ready / Submission** switch, CSS only: submission mode shows lineno-style numbers in the left margin, the template's "Anonymous Author(s) / Affiliation / Address / email" block, and the notice "Submitted to the Internet. Do not distribute." The page does not claim to be submitted to or accepted at any venue.
- The author footnote (∗, as `\thanks` gives it) links to the violin side.

## Regenerating

`tools/gen.py` builds both pages from `publications.bib` and `_posts/`. `tools/lines.py` then measures every text line in a headless browser (Playwright) and writes the submission-mode line numbers into the HTML, so the page itself needs no JavaScript.

    python3 tools/gen.py <repo> <out_dir> ../../assets ../v2-two-readings/violin.html
    python3 tools/lines.py <out_dir>/paper.html 1440
    python3 tools/lines.py <out_dir>/paper-phone.html 390
