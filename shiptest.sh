#!/bin/bash
# shiptest.sh name:x:radius ... : builds + scripts + defs into the engine test game, dig a sea, float, shoot ships/aircraft, sail away while shooting. Report + out/ig_sheet.png
cd ~/sfkit; . ./fedmap.sh; G=~/engine/sf-test/data/games/sfmammoth.sdd; cp "$R"/Scripts/headers/*_includes_lus.lua $G/Scripts/headers/
echo "return { ship=true," > $G/testunits.lua
for a in "$@"; do IFS=: read n x r <<< "$a"; setbdef $n || exit 1; cp build/$n/$n.s3o $G/Objects3D/$(shipname $n).s3o; cp build/$n/*.dds $G/Unittextures/
 for f in "$(bdef $n)" "$(udef $n)"; do d="$G/${f#$R/}"; mkdir -p "$(dirname "$d")"; cp "$f" "$d"; done
 s=$(scriptpath $n); cp scripts/${n}_lus.lua "$s"; d="$G/${s#$R/}"; mkdir -p "$(dirname "$d")"; cp "$s" "$d"
 echo "{'$n',$x,'${TGT:-lozexecutioner}',${TZ_:-420},${r:-30}}," >> $G/testunits.lua; done; echo "}" >> $G/testunits.lua
B=$(ls ~/engine/sf-test/data/screenshots | wc -l); (cd ~/engine/sf-test; ./run_mam.sh; grep -E "MAM (FAIL|made|floats|muzzle|shots|sailed)" data/infolog.txt | sed 's/.*MAM //'; grep -i -E "error|bad argument|attempt to" data/infolog.txt | grep -v "geostub\|widgets.lua" | sort | uniq -c | head -8)
python3 sheet.py $(( $(ls ~/engine/sf-test/data/screenshots | wc -l) - B )) > /dev/null
