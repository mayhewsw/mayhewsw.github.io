#!/usr/bin/env python3
"""Write the Fauré excerpts as Humdrum **kern (alto clef, voice part an octave lower).
Source: Après un rêve, Op. 7 No. 1, Mutopia edition (Choudens 1880), CC0. L/J = beam start/end, by the beat."""
from pathlib import Path
HERE = Path(__file__).parent
B = {
 2: "4G 4c 4d", 3: "[4e- 12e-]L 12d 12cJ 12e-L 12d 12cJ", 4: "2c 4B-",
 5: "8d-L 8FJ 4d- 8cL 8BnJ", 6: "4.c 8c 8.B-L 16A-J", 7: "[4G (12G]L 12A- 12B-J 12A-L 12B- 12cJ)", 8: "2.G",
 9: "4G 6E- 12F 6G 12A-", 10: "[4B- 12B-]L 12F 12FJ 12FL 12En 12FJ", 11: "2A- 4G",
 12: "4c 4.c 8c-", 13: "4B- 4E- 4E-", 14: "[4F 12F]L 12G- 12A-J 12G-L 12A- 12B-J", 15: "2B- 4E-",
}
def kern(first, bars, tempo=None):
    out = "**kern\n*clefC3\n*k[b-e-a-]\n*c:\n*M3/4\n"
    for i, b in enumerate(bars):
        out += "=%d\n" % (first + i)
        if i == 0 and tempo:
            out += "!LO:TX:a:B:t=%s\n" % tempo
        out += "\n".join(b.split()) + "\n"
    return out + "==\n*-\n"
r = lambda a, b: [B[i] for i in range(a, b + 1)]
files = {
 "theme": kern(2, r(2, 4), "Andantino"),
 "motif-gold": kern(2, r(2, 4)),
 "hero": kern(2, r(2, 3)),
 "system3": kern(5, r(5, 15)),
 "inc-bio": kern(5, r(5, 8)),
 "inc-listen": kern(9, r(9, 11)),
 "inc-upcoming": kern(38, ["2r 4G", "2c 4c", "2c 8.cL 16dJ", "2.e-", "2d 4r"]),
 "inc-contact": kern(34, ["2r 8.B-L 16B-J", "2e- 4d-", "([4d- 12d-]L 12c) 12B-J 12A-L 12G 12FJ",
                          "[4G (12G]L 12A- 12GJ 12FL 12G 12A-J)", "2G 4r"]),
}
for n, s in files.items():
    (HERE / f"{n}.krn").write_text(s)
