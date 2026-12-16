#!/bin/bash
# fedship.sh "message" unit ... : install builds + scripts into the game branch, commit only those files, push
set -e; cd ~/sfkit; . ./fedmap.sh; msg=$1; shift; cd "$R"
[ "$(git branch --show-current)" = loz-remodel ] || { echo "not on loz-remodel"; exit 1; }
export GIT_AUTHOR_NAME="$(git log -1 --format=%an origin/master)" GIT_AUTHOR_EMAIL="$(git log -1 --format=%ae origin/master)"; export GIT_COMMITTER_NAME="$GIT_AUTHOR_NAME" GIT_COMMITTER_EMAIL="$GIT_AUTHOR_EMAIL"
F=(Scripts/headers/walker_includes_lus.lua); [ -n "$EXTRA" ] && while IFS= read -r x; do F+=("$x"); done <<< "$EXTRA"
for n in "$@"; do b=~/sfkit/build/$n; m=$(git ls-files "Objects3D" | grep -i -E "/$(shipname $n)\.s3o$" | head -1); [ -n "$m" ] || { [ -n "$NEW" ] && m=Objects3D/$n.s3o || { echo "no model for $n"; exit 1; }; }
  cp "$b/$n.s3o" "$m"; cp "$b/${n}_1.dds" "$b/${n}_2.dds" "$b/${n}_normal.dds" UnitTextures/; setbdef $n; s=$(scriptpath $n); [ -f ~/sfkit/scripts/${n}_lus.lua ] && cp ~/sfkit/scripts/${n}_lus.lua "$s"
  F+=("$m" UnitTextures/${n}_1.dds UnitTextures/${n}_2.dds UnitTextures/${n}_normal.dds "$(bdef $n)" "$(udef $n)" "$s"); done
git add -- "${F[@]}"; git commit -q -m "$msg" -m "Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>" -- "${F[@]}" || true
for i in 1 2 3 4; do "/mnt/c/program files/git/cmd/git.exe" -c http.postBuffer=157286400 push -q origin loz-remodel && break; sleep 5; done
echo "local $(git rev-parse --short HEAD) remote $("/mnt/c/program files/git/cmd/git.exe" ls-remote origin loz-remodel | cut -c1-9)"; git status --short | head
