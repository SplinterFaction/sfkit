#!/bin/bash
# bldship.sh "message" building ... : install buildings into the game branch (fed+loz pairs of a shared building switch the build menus over), commit those files only, push. EXTRA="path\npath"
set -e; cd ~/sfkit; . ./bldmap.sh 2>/dev/null; msg=$1; shift
[ "$(git -C "$R" branch --show-current)" = loz-remodel ] || { echo "not on loz-remodel"; exit 1; }
F=(Scripts/headers/building_includes_lus.lua Scripts/headers/gun_includes_lus.lua); [ -n "$EXTRA" ] && while IFS= read -r x; do F+=("$x"); done <<< "$EXTRA"
P=(); for n in "$@"; do bldinstall $n "$R"; F+=("${BF[@]}"); if issplit $n && [[ $n == fed* ]]; then [[ " $* " == *" loz${n:3} "* ]] || { echo "loz${n:3} missing"; exit 1; }; P+=(${n:3}); fi; done
[ ${#P[@]} -gt 0 ] && while IFS= read -r x; do [ -n "$x" ] && F+=("$x"); done < <(python3 rewire.py "$R" "${P[@]}")
cd "$R"; export GIT_AUTHOR_NAME="$(git log -1 --format=%an origin/master)" GIT_AUTHOR_EMAIL="$(git log -1 --format=%ae origin/master)"; export GIT_COMMITTER_NAME="$GIT_AUTHOR_NAME" GIT_COMMITTER_EMAIL="$GIT_AUTHOR_EMAIL"
git add -- "${F[@]}" 2>/dev/null; git commit -q -m "$msg" -m "Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>" -- "${F[@]}" || true
for i in 1 2 3 4; do "/mnt/c/program files/git/cmd/git.exe" -c http.postBuffer=157286400 push -q origin loz-remodel && break; sleep 5; done
echo "local $(git rev-parse --short HEAD) remote $("/mnt/c/program files/git/cmd/git.exe" ls-remote origin loz-remodel | cut -c1-9)"; git status --short | head
