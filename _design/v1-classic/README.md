# v1 · Classic

**One name, two rooms.** The homepage becomes two separate sites, violin and research,
joined by a small focus selector that works like a European site's EN / DE language switch.

![Threshold page](screenshots/index.png)

## Pages

| File | What it shows |
| --- | --- |
| `index.html` | Threshold for first visits: a split screen, violin on the left, research on the right. |
| `violin.html` | Dark, photo-led violin page: hero photo, upcoming concerts, biography, listen, teaching, contact. |
| `research.html` | Light research page: bio, selected publications, recent writing. |
| `violin-phone.html`, `research-phone.html` | 390 px phone layouts with a pill-shaped focus switch. |

The VIOLIN / RESEARCH switch sits top right on every page. The idea is that a choice made
on the threshold is remembered, the way a language choice is, and each side keeps its own
URLs (`/violin/…`, `/research/…`).

## Where the look came from

A survey of professional violinists' homepages (Hadelich, Jansen, Kopatchinskaja, Kavakos,
Ibragimova, Ehnes, Benedetti, Ray Chen, Joshua Bell) showed a shared vocabulary:

- full-width photography doing most of the work, often black and white;
- the name as the logo, in spaced capitals or a classic serif;
- small, quiet navigation (biography, concerts, recordings, media, contact);
- concerts as a plain list of date, city and venue, like a printed programme;
- at most one accent colour.

## Type and colour

- Cormorant Garamond for display, Inter for labels.
- Violin: near-black `#0E0E0D`, bone `#EDE8DF`, gold accent `#C9A46A`.
- Research: paper `#F3EFE7`, ink `#1B1A18`, ink-blue accent `#2C4A6B`.

## Status

Superseded by [v2 · Two readings](../v2-two-readings/): this version was elegant but read as
too generic. Violin details are `[bracketed]` placeholders, and the violin photo is a stand-in
until a performance photo exists.

![Violin page](screenshots/violin.png)
![Research page](screenshots/research.png)
