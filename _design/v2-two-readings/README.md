# v2 · Two readings

**One name, read two ways.** Both careers are about annotation: musicians mark up scores in
pencil, NLP researchers mark up text with entity spans. Both sides share the same paper and
type, and each is marked up with its own pencil, after the red/blue pencils used on scores
and proofs.

![Threshold page](screenshots/index.png)

## Pages

| File | What it shows |
| --- | --- |
| `index.html` | Threshold: the name set large, with a red slur and *dolce* above it and blue `B-PER` / `I-PER` brackets below. Visitors choose *Read as music* or *Read as language*. |
| `violin.html` | Red pencil. Rehearsal letters A–D as navigation, a staff under the name, upcoming concerts drawn as bars of music (bar numbers, repeat signs), dynamics in the margins, a fermata over the photo, and a final barline with *Fine*. |
| `research.html` | Blue pencil. The bio set as an NER training example with PER / ORG / LOC spans, a detection box on the photo, token-indexed navigation, publications with venue tags, and `</s>` to close. |
| `violin-phone.html`, `research-phone.html` | 390 px phone layouts. |

The violin / research switch keeps the same place on every page. First visits land on the
threshold; later visits would remember the last reading.

## Type and colour

- Bodoni Moda for display and text (the look of engraved music title pages), IBM Plex Mono
  for annotations and labels.
- Violin: score paper `#F2ECDF`, ink `#191715`, red pencil `#C2361F`.
- Research: paper `#F7F6F1`, ink `#141519`, blue pencil `#2347A8`.

## Status

Exploration. Followed by an experiment that styles the research side as a NeurIPS paper.
Violin details are `[bracketed]` placeholders, and the violin photo is a stand-in until a
performance photo exists.

![Violin page](screenshots/violin.png)
![Research page](screenshots/research.png)
