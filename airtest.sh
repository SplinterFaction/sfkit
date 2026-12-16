#!/bin/bash
# airtest.sh name:x:radius:target[:dz[:cargo]] ... : install builds into the engine test game, take off, load cargo, attack; report + out/ig_sheet.png. target/cargo may be empty
cd ~/sfkit; . ./fedmap.sh; G=~/engine/sf-test/data/games/sfmammoth.sdd; mkdir -p $G/LuaUI/Configs $G/Gamedata; cp "$R"/LuaUI/Configs/lupsunitfxs.lua $G/LuaUI/Configs/; cp "$R"/Gamedata/unitdefs_pre.lua $G/Gamedata/; mkdir -p $G/Scripts/headers; cp "$R"/Scripts/headers/common_includes_lus.lua $G/Scripts/headers/
echo "return { air=true," > $G/testunits.lua
for a in "$@"; do IFS=: read n x r t z c <<< "$a"; (setbdef $n) || exit 1; cp build/$n/$n.s3o $G/Objects3D/$(shipname $n).s3o; cp build/$n/*.dds $G/Unittextures/
 for f in "$(bdef $n)" "$(udef $n)" "$(scriptpath $n)"; do d="$G/${f#$R/}"; mkdir -p "$(dirname "$d")"; cp "$f" "$d"; done
 echo "{'$n',$x,$([ -n "$t" ] && echo "'$t'" || echo false),${z:-500},$r,$([ -n "$c" ] && echo "'$c'" || echo false)}," >> $G/testunits.lua; done; echo "}" >> $G/testunits.lua
B=$(ls ~/engine/sf-test/data/screenshots | wc -l); (cd ~/engine/sf-test; ./run_mam.sh; grep -E "MAM (FAIL|made|air)" data/infolog.txt | sed 's/.*MAM //' ; grep -i -E "error|bad argument|attempt to" data/infolog.txt | grep -v geostub | sort | uniq -c | head -12)
python3 sheet.py $(( $(ls ~/engine/sf-test/data/screenshots | wc -l) - B )) > /dev/null
