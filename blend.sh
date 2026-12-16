#!/bin/bash
# blend.sh script.py args... : run a script in Windows Blender, headless. Three run at a time, the rest wait.
while :; do for k in 1 2 3; do exec 9>/tmp/sfkit_blender$k.lock; flock -n 9 && break 2; done; sleep .5; done
cd ~/sfkit; s=$1; shift
"/mnt/c/Program Files/Blender Foundation/Blender 3.1/blender.exe" -b --factory-startup --python "$(wslpath -w ~/sfkit/$s)" -- "$@" 2>&1 | grep -v -E '^(Fra:|Saved|Read prefs| Time)|^$|Skelepanel|SimpleBone|register_class'
