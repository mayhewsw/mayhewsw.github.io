#!/bin/bash
# Quote BWV 1001 (Sonata No. 1 in G minor for solo violin) as **kern from the Mutopia LilyPond files
# (Bach-Gesellschaft Edition 1879, Band 27.1). Fetch them first, e.g.:
#   for i in 1 2 3 4; do gh api repos/MutopiaProject/MutopiaProject/contents/ftp/BachJS/BWV1001/bwv-1001_$i/bwv-1001_$i.ly --jq .content | base64 -d > m$i.ly; done
# usage: build.sh DIR_WITH_m1-m4.ly
set -e; D=$1; cd "$(dirname "$0")"; K="python3 -I ly2kern.py"
$K $D/m1.ly 1 2 melodyOne,melodyTwo,melodyThree 4/4 Adagio > theme.krn
$K $D/m1.ly 1 2 melodyOne,melodyTwo,melodyThree 4/4 > motif-gold.krn
$K $D/m1.ly 1 1 melodyOne,melodyTwo,melodyThree 4/4 > hero.krn
$K $D/m4.ly 1 24 melody 3/8 Presto > system3.krn
$K $D/m4.ly 1 4 melody 3/8 > inc-upcoming.krn
$K $D/m3.ly 1 1 melodyOne,melodyTwo,melodyThree 12/8 > inc-bio.krn
$K $D/m2.ly 1 2 melodyTwo,melodyThree 4/4 > inc-listen.krn
$K $D/m2.ly 3 4 melodyOne,melodyTwo,melodyThree 4/4 > inc-contact.krn
printf 'X:1\nM:3/8\nL:1/8\nK:Gdor\nZ8 |]\n' > rest8.abc
