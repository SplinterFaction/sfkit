"""python3 peek.py out.png name...: front shot + top of several builds on one sheet"""
import sys; from PIL import Image,ImageDraw
N=sys.argv[2:]; c=4; W,H=420,294; s=Image.new('RGB',(c*W,(len(N)+c-1)//c*2*H)); d=ImageDraw.Draw(s)
for i,n in enumerate(N):
    x,y=i%c*W,i//c*2*H
    for j,k in enumerate(('a','top')):
        try: s.paste(Image.open(f'out/{n}_{k}.png').convert('RGB').resize((W,H),Image.LANCZOS),(x,y+j*H))
        except OSError: pass
    d.text((x+6,y+4),n,fill=(255,255,255))
s.save(sys.argv[1])
