#!/bin/bash
# fedpics.sh name ... : renders of finished Fed units into the user's folder: full sheet, plus old next to new
cd ~/sfkit; O="/mnt/i/claude space/Splinterfaction Texture and Models/${DIR:-fed-walkers-remodel}/pictures"; mkdir -p "$O"
for n in "$@"; do cp out/${n}_sheet.png "$O/$n.png"; python3 - "$n" "$O/${n}_old-vs-new.png" <<'P'
import sys; from PIL import Image,ImageOps
n,o=sys.argv[1:]; W,H=1000,700; im=Image.new('RGB',(2*W,2*H))
for i,f in enumerate((f'o_{n}_a',f'{n}_a',f'o_{n}_t',f'{n}_top')): im.paste(ImageOps.fit(Image.open(f'out/{f}.png').convert('RGB'),(W,H),Image.LANCZOS),(i%2*W,i//2*H))
im.save(o)
P
done; ls -la "$O"
