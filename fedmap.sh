# model file name used by the game for each Fed build
shipname(){ case $1 in fedak) echo fedakmk1;; fedthud) echo ehbotthud_legs;; fedgoliath) echo fedgoliath3;; fedjuggernaut) echo fedjuggernaut2;; fedcommander*) echo fedcommander2${1#fedcommander};; *) echo $1;; esac; }
R="/mnt/f/Forboding Angel/splinterfaction"
bdef(){ ls "$R"/Units-Configs-Basedefs/basedefs/[FL]*[12]/${1%_up?}_basedef.lua "$R"/Units-Configs-Basedefs/basedefs/[FL]*[12]/*/${1%_up?}_basedef.lua 2>/dev/null | head -1; }
udef(){ ls "$R"/Units/[FL]*[12]/$1.lua "$R"/Units/[FL]*[12]/*/$1.lua 2>/dev/null | head -1; }
setbdef(){ if [[ $1 == *engineer_up1 ]]; then   # only this stage is new; the basedef is shared, so the override sits in the unit file
   grep -qF "$1_normal.dds" "$(udef $1)" || python3 - "$(udef $1)" $1 <<'P'
import sys; p,n=sys.argv[1:]; s=open(p,newline='').read(); e='\r\n' if '\r\n' in s else '\n'; i=s.index('_basedef.lua")')+len('_basedef.lua")')
open(p,'w',newline='').write(s[:i]+e+e+'unitDef.customParams.normaltex = "unittextures/%s_normal.dds"'%n+e+'unitDef.customParams.buckettex = nil'+s[i:])
P
   return 0; fi
 case $1 in fedcommander*) t='" .. unitName .. "_normal.dds';; *) t="$1_normal.dds";; esac   # the tiers share one basedef
 sed -i -e "s#unittextures/lego2skin_explorernormal.dds#unittextures/$t#" -e '/buckettex .*lego2skin_explorerbucket/d' "$(bdef $1)"; grep -qF "$t" "$(bdef $1)" || { echo "normaltex not set for $1"; return 1; }; }
scriptpath(){ find "$R/Scripts" -name "$(tr -d '\r' < "$(udef $1)" | sed -n 's/^ *script *= *[["]*\([^]"]*\).*/\1/p' | xargs basename)"; }
