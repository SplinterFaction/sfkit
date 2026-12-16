. ./fedmap.sh
SPLIT=" fissionpowerplant fusionpowerplant coldfusionpowerplant blackholepowerplant geothermalpowerplant geometalmaker supplydepot mediumsupplydepot smallstorage mediumstorage largestorage condenser researchcenter "
issplit(){ [[ $1 == fed* || $1 == loz* ]] && [[ $SPLIT == *" ${1:3} "* ]]; }
bmodel(){ case $1 in *metalextractor_up?) echo ${1%_up?};; cloakingtower|largecloakingtower|healstation) echo fed$1;; *) echo $1;; esac; }                       # five extractor stages, one model
budef(){ (cd "$R"; issplit $1 && echo "Units/$([[ $1 == fed* ]] && echo 'Federation of Kala - Faction 1' || echo 'Loz Alliance - Faction 2')/Buildings/$1.lua" || git ls-files Units | grep -E "/$1\.lua$" | head -1); }
bbdef(){ (cd "$R"; cat "$(budef $1)" 2>/dev/null | tr -d "\r" | sed -n 's/^VFS.Include("units-configs-basedefs\/\(basedefs.*\)").*/\1/p' | while read -r p; do git ls-files Units-Configs-Basedefs | grep -i -F -- "$p" | head -1; done); }
# bldinstall name root: model, textures, script, definitions of one building into a game folder; prints nothing, sets BF to the files (relative)
bldinstall(){ local n=$1 D=$2 m u b f; m=$(bmodel $n); BF=(); [ -f build/$m/${m}_normal.dds ] && [ -f scripts/${n}_lus.lua ] || { echo "not built: $n"; return 1; }
 cp build/$m/$m.s3o "$D/Objects3D/$m.s3o"; T=UnitTextures; [ -d "$D/Unittextures" ] && [ "$D" != "$R" ] && T=Unittextures; cp build/$m/${m}_1.dds build/$m/${m}_2.dds build/$m/${m}_normal.dds "$D/$T/"
 sed 's/\r$//; s/$/\r/' scripts/${n}_lus.lua > "$D/Scripts/${n}_lus.lua"
 BF=("Objects3D/$m.s3o" "$T/${m}_1.dds" "$T/${m}_2.dds" "$T/${m}_normal.dds" "Scripts/${n}_lus.lua"); u=$(budef $n); b=$(bbdef $n)
 if issplit $n; then python3 splitbld.py "$D" $n; BF+=("$u"); return 0; fi
 for f in "$u" ${b:+"$b"}; do [ "$D" = "$R" ] || { mkdir -p "$D/$(dirname "$f")"; cp "$R/$f" "$D/$f"; }; BF+=("$f"); done
 python3 - "$D/$u" "${b:+$D/$b}" $n $m <<'P'
import sys,re
u,b,n,m=sys.argv[1:]; s=open(u,newline='').read()
s,k1=re.subn(r'(?mi)^(\s*objectName\s*=\s*)(\[\[|")[^\]"]*(\]\]|")',lambda q:q[1]+q[2]+m+'.s3o'+q[3],s,count=1); s,k2=re.subn(r'(?mi)^(\s*script\s*=\s*)(\[\[|")[^\]"]*(\]\]|")',lambda q:q[1]+q[2]+n+'_lus.lua'+q[3],s,count=1); assert k1 and k2,(n,k1,k2)
def tex(s,v): s=re.sub(r'(?mi)^(\s*normaltex\s*=\s*)"unittextures/[^"]*"',lambda q:q[1]+v,s); return re.sub(r'(?mi)^\s*buckettex\s*=.*\r?\n','',s)
shared=re.search('metalextractor_basedef|airplant_basedef|seaplant_basedef',b or '')
if b: t=open(b,newline='').read(); t2=tex(t,'"unittextures/" .. objectName:match("^[^.]+") .. "_normal.dds"' if shared else f'"unittextures/{m}_normal.dds"'); assert '_normal.dds' in t2; open(b,'w',newline='').write(t2)
else: s=tex(s,f'"unittextures/{m}_normal.dds"'); assert '_normal.dds' in s
open(u,'w',newline='').write(s)
P
}
