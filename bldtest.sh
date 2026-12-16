#!/bin/bash
# bldtest.sh name:x:radius[:target[:dz]] ... : buildings into the engine test game (SEA=1 digs a sea). Split buildings get their thin unit file from splitbld.py. Report + out/ig_sheet.png
cd ~/sfkit; . ./bldmap.sh; G=~/engine/sf-test/data/games/sfmammoth.sdd; cp "$R"/Scripts/headers/*_includes_lus.lua $G/Scripts/headers/
echo "return { bld=true, ${SEA:+sea=true,}" > $G/testunits.lua
for a in "$@"; do IFS=: read n x r t dz <<< "$a"; bldinstall $n "$G" || exit 1
 echo "{'$n',$x,'${t:--}',${dz:-350},${r:-30}}," >> $G/testunits.lua; done; echo "}" >> $G/testunits.lua
B=$(ls ~/engine/sf-test/data/screenshots | wc -l); (cd ~/engine/sf-test; ./run_mam.sh; grep -E "MAM (FAIL|made|factory|building|finished|left|muzzle|shots|switched|wreck)" data/infolog.txt | sed 's/.*MAM //'; grep -i -E "error|bad argument|attempt to" data/infolog.txt | grep -v "geostub\|widgets.lua" | sort | uniq -c | head -8)
python3 sheet.py $(( $(ls ~/engine/sf-test/data/screenshots | wc -l) - B )) > /dev/null
