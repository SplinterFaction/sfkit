#!/bin/bash
exec 9>/tmp/sfkit_blender.lock; flock 9   # one Blender at a time
# blend.sh script.py args... : run a script in Windows Blender, headless
cd ~/sfkit; s=$1; shift
"/mnt/c/Program Files/Blender Foundation/Blender 3.1/blender.exe" -b --factory-startup --python "$(wslpath -w ~/sfkit/$s)" -- "$@" 2>&1 | grep -v -E '^(Fra:|Saved|Read prefs| Time)|^$|Skelepanel|SimpleBone|register_class'
