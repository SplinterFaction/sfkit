#!/bin/bash
# bldpics.sh short:name ... : sheet + old-vs-new into the user's folder. short = name in bldlist.txt
cd ~/sfkit; for p in "$@"; do s=${p%%:*}; n=${p##*:}; cp out/ob_${s}_a.png out/o_${n}_a.png; cp out/ob_${s}_t.png out/o_${n}_t.png; DIR=buildings-remodel ./fedpics.sh $n > /dev/null; done
