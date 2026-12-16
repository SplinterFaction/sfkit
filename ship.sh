#!/bin/bash
# ship.sh "message" unit[:shipname] ... : install builds into the game branch, commit only those files, push. Local safety copy of the kit too.
set -e
R="/mnt/f/Forboding Angel/splinterfaction"; msg=$1; shift; cd "$R"
[ "$(git branch --show-current)" = loz-remodel ] || { echo "not on loz-remodel"; exit 1; }
export GIT_AUTHOR_NAME="$(git log -1 --format=%an origin/master)" GIT_AUTHOR_EMAIL="$(git log -1 --format=%ae origin/master)"; export GIT_COMMITTER_NAME="$GIT_AUTHOR_NAME" GIT_COMMITTER_EMAIL="$GIT_AUTHOR_EMAIL"
F=()
for a in "$@"; do n=${a%%:*}; s=${a##*:}; b=~/sfkit/build/$n
  cp "$b/$n.s3o" "Objects3D/$s.s3o"; cp "$b/${n}_1.dds" "$b/${n}_2.dds" "$b/${n}_normal.dds" UnitTextures/
  bd=${n/lozflea2/lozflea}; d=$(ls Units-Configs-Basedefs/basedefs/Loz*/*/${bd}_basedef.lua); sed -i -e "s#unittextures/lego2skin_explorernormal.dds#unittextures/${n}_normal.dds#" -e '/buckettex .*lego2skin_explorerbucket/d' "$d"
  grep -q "${n}_normal.dds" "$d" || { echo "normaltex not set in $d"; exit 1; }
  F+=("Objects3D/$s.s3o" UnitTextures/${n}_1.dds UnitTextures/${n}_2.dds UnitTextures/${n}_normal.dds "$d"); done
git add -- "${F[@]}"; git commit -q -m "$msg" -m "Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>" -- "${F[@]}" || true
"/mnt/c/program files/git/cmd/git.exe" -c http.postBuffer=157286400 push -q -u origin loz-remodel; git status -sb | head -4; git log --oneline -1
