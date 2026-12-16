#!/bin/bash
# igtest.sh name:x:target:tz:radius ... : install builds, run the engine test, report, contact sheet
# name = build name; unit name is the same except lozflea2 -> lozflea
G=~/engine/sf-test/data/games/sfmammoth.sdd; cd ~/sfkit; N=0; echo "return {" > $G/testunits.lua
for a in "$@"; do IFS=: read n x t z r <<< "$a"; bash install_test.sh $n; echo "{'${n/lozflea2/lozflea}',$x,'${t:-lozmammoth}',${z:-330},${r:-20}}," >> $G/testunits.lua; N=$((N+1)); done; echo "}" >> $G/testunits.lua
B=$(ls ~/engine/sf-test/data/screenshots | wc -l); (cd ~/engine/sf-test; ./run_mam.sh; grep -E "MAM (FAIL|made|fired|drove)" data/infolog.txt | sed 's/.*MAM //; s/muzzle.*//' | sort | uniq -c; grep -i -E "error" data/infolog.txt | grep -i -E "loz|s3o|dds|MAM" | head -5)
python3 sheet.py $(( $(ls ~/engine/sf-test/data/screenshots | wc -l) - B ))
