# model file name used by the game for each Fed build
shipname(){ case $1 in fedak) echo fedakmk1;; fedthud) echo ehbotthud_legs;; fedgoliath) echo fedgoliath3;; fedjuggernaut) echo fedjuggernaut2;; fedcommander*) echo fedcommander2${1#fedcommander};; *) echo $1;; esac; }
R="/mnt/f/Forboding Angel/splinterfaction"
bdef(){ ls "$R"/Units-Configs-Basedefs/basedefs/Fed*/$1_basedef.lua "$R"/Units-Configs-Basedefs/basedefs/Fed*/*/$1_basedef.lua 2>/dev/null | head -1; }
udef(){ ls "$R"/Units/Fed*/$1.lua "$R"/Units/Fed*/*/$1.lua 2>/dev/null | head -1; }
setbdef(){ sed -i -e "s#unittextures/lego2skin_explorernormal.dds#unittextures/$1_normal.dds#" -e '/buckettex .*lego2skin_explorerbucket/d' "$(bdef $1)"; grep -q "$1_normal.dds" "$(bdef $1)" || { echo "normaltex not set for $1"; return 1; }; }
scriptpath(){ find "$R/Scripts" -name "$(tr -d '\r' < "$(udef $1)" | sed -n 's/^ *script *= *[["]*\([^]"]*\).*/\1/p' | xargs basename)"; }
