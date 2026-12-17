# v4 · Urtext options (violin side)

Ten answers to "how does a website look like an Urtext edition?" Pick one, or combine several.
See `screenshots/contact-sheet.png` for all ten first screens; open `optNN/index.html` to scroll a whole option.

| # | Option | Idea |
| --- | --- | --- |
| 01 | Cover | The landing screen is the edition's cover: an homage blue-grey with a cream label, MAYHEW in spaced caps, "Urtext", the fingering-and-bowing credit and the sigla SM 1. Below it are interior pages. |
| 02 | First page of music | Page 1 of a score: the name where the work title goes, a dedication, an engraved opening system, a footnote 1), the copyright line and V.S. at the foot. Nav items are bar numbers. |
| 03 | Violino | An orchestral part on a dark stand: VIOLINO at top left, rehearsal letters A–D as navigation, an 8-bar multirest for "no concerts announced yet", and a cue line. |
| 04 | Contents with incipits | The Inhalt / Contents / Table des matières page. Each section has a few engraved bars, leader dots and a page number. |
| 05 | Comments as CV | The critical report: sources (A = Terre Haute Symphony Orchestra, B = Rose-Hulman...), abbreviations, and "M 2005 Vl" notes. |
| 06 | Trilingual preface | Vorwort / Preface / Préface in three columns, facing page 1 of the music as a two-page spread. |
| 07 | On the stand | The open edition as a spread on a music stand. V.S. turns the page (CSS :target); D.C. goes back to the start. |
| 08 | Road map | Segno, To Coda, D.S. al Coda and Fine are the navigation. A fermata sits over the name, volta brackets separate past (1.) and upcoming (2.) concerts, and repeat signs frame teaching. |
| 09 | Theme and variations | A theme on the name, with Var. I–III and a Coda as the sections. |
| 10 | Editorial apparatus | The editor's layer as content: fingerings over the name, a dashed editorial slur, footnotes, a margin column and an "Edition Mayhew" catalogue. |

**The name as music.** M-A-Y-H-E-W in the French system (as in Ravel's *Menuet sur le nom d'Haydn*) gives F A D A E B. Engraved with Verovio (`tools/notate.py`); every SVG is inline, and no page uses JavaScript.

**Content rules.** Only true facts appear (Terre Haute Symphony Orchestra 2005–2012; B.S. with a minor in music, Rose-Hulman, 2012; Pittsburgh). Everything unknown is in [square brackets], which is also the Urtext convention for editorial additions. The pages evoke an Urtext edition without using any publisher's name, logo or catalogue numbers; the sigla "SM n" are the site's own.

Regenerate with `python3 tools/gen4.py <out_dir> ../../../assets ../../v3-neurips-paper/paper.html`.
