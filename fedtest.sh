#!/bin/bash
# fedtest.sh name:x:radius ... : put builds + scripts + defs into the engine test game, then stand, shoot, walk away while shooting back. Report and contact sheet out/ig_sheet.png
# AIR=1 uses an aircraft as target
cd ~/sfkit; . ./fedmap.sh; G=~/engine/sf-test/data/games/sfmammoth.sdd; mkdir -p $G/Scripts/headers; cp "$R"/Scripts/headers/*walker* "$R"/Scripts/headers/common_includes_lus.lua $G/Scripts/headers/
echo "return { walk=true," > $G/testunits.lua
for a in "$@"; do IFS=: read n x r <<< "$a"; setbdef $n || exit 1; cp build/$n/$n.s3o $G/Objects3D/$(shipname $n).s3o; cp build/$n/*.dds $G/Unittextures/
 for f in "$(bdef $n)" "$(udef $n)"; do d="$G/${f#$R/}"; mkdir -p "$(dirname "$d")"; cp "$f" "$d"; done
 s=$(scriptpath $n); [ -f scripts/${n}_lus.lua ] && cp scripts/${n}_lus.lua "$s"; d="$G/${s#$R/}"; mkdir -p "$(dirname "$d")"; cp "$s" "$d"
 echo "{'$n',$x,'${TGT:-lozmammoth}',${TZ_:-420},${r:-20}}," >> $G/testunits.lua; done; echo "}" >> $G/testunits.lua
B=$(ls ~/engine/sf-test/data/screenshots | wc -l); (cd ~/engine/sf-test; ./run_mam.sh; grep -E "MAM (FAIL|made|fired|drove|walk)" data/infolog.txt | sed 's/.*MAM //' | awk '/fired/{k=$2" "$4; if(c[k]++<4)print; next}{print} END{for(k in c)print "shots",k,c[k]}'; grep -i -E "error|bad argument|attempt to" data/infolog.txt | grep -i -E "fed|walker|s3o|dds|MAM|script" | sort | uniq -c | head -8)
python3 sheet.py $(( $(ls ~/engine/sf-test/data/screenshots | wc -l) - B )) > /dev/null
