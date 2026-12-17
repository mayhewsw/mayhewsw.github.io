#!/bin/bash
# Engrave the real-music excerpts in music/<piece>/*.abc to svg/<piece>/*.svg with notate.py (needs verovio on PYTHONPATH).
# Sources: Fauré, Après un rêve, Op. 7 No. 1 (Mutopia edition of Choudens 1880, CC0);
#          Bach, Sonata No. 1 in G minor, BWV 1001 (Mutopia edition of the Bach-Gesellschaft 1879; music/bach/build.sh).
set -e
cd "$(dirname "$0")"
python3 music/faure/build.py
N="python3 notate.py --text-font inherit"
e(){ p=$1 n=$2; shift 2; mkdir -p svg/$p; f=$(ls music/$p/$n.* | head -1)
  if grep -q '^\*met(c)' "$f"; then   # Verovio's Humdrum reader hides the C (common time) sign: show it via MEI
    t=$(mktemp -d); $N $f -o $t/x.svg --mei-out $t/x.mei >/dev/null 2>&1
    sed -e 's/\(<meterSig[^>]*sym="common"[^>]*\) visible="false"/\1/' -e '/<extMeta>/,/<\/extMeta>/d' $t/x.mei > $t/$n.mei; f=$t/$n.mei
  fi
  $N $f -o svg/$p/$n.svg --id-prefix ${p:0:1}${n//-/} "$@" 2>&1 | grep -v Warning || true; test svg/$p/$n.svg -nt $f || { echo "FAILED $p/$n"; exit 1; }; }
for p in faure bach; do
  if [ $p = faure ]; then T=2 S=5 B=5 L=9 U=38 C=34; else T=1 S=1 B=3 L=3 U=7 C=29; fi
  e $p theme --bar-numbers none --staff-height 44px
  e $p system3 --staff-height 34px --first-bar $S --bar-numbers system --breaks auto --page-width 2400
  e $p inc-bio --bar-numbers none --staff-height 26px 
  e $p inc-listen --bar-numbers none --staff-height 26px 
  e $p inc-upcoming --bar-numbers none --staff-height 26px 
  e $p inc-contact --bar-numbers none --staff-height 26px 
  e $p hero --bar-numbers none --staff-height 60px
  e $p motif-gold --bar-numbers none --staff-height 22px --color '#C9A46A'
  # system3 keeps bar numbers: widen its viewBox so the first number is not clipped
  python3 - svg/$p/system3.svg <<'PY'
import re, sys
f = sys.argv[1]; s = open(f).read()
def pad(m):
    x, y, w, h = map(float, m.group(1).split()); return 'viewBox="%g %g %g %g"' % (x - 24, y, w + 24, h)
open(f, 'w').write(re.sub(r'viewBox="([^"]+)"', pad, s, count=1))
PY
  e $p rest8 --bar-numbers none --staff-height 30px
done
