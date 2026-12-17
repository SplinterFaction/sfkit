import sys,os,re
from PIL import Image,ImageDraw
d=os.path.expanduser('~/engine/sf-test/data/'); n=int(sys.argv[1]); f=sorted(os.listdir(d+'screenshots'),key=lambda x:os.path.getmtime(d+'screenshots/'+x))[n:]
lab=re.findall(r'MIS SHOT,? (.*)',open(d+'infolog.txt',errors='ignore').read()); k=6; S=Image.new('RGB',(k*330,(len(f)+k-1)//k*330))
for i,x in enumerate(f):
    im=Image.open(d+'screenshots/'+x).convert('RGB'); w,h=im.size; im=im.crop(((w-h)//2,0,(w+h)//2,h)).resize((328,328)); ImageDraw.Draw(im).text((6,6),lab[i] if i<len(lab) else '?',(255,255,0)); S.paste(im,(i%k*330,i//k*330))
S.save(os.path.expanduser('~/sfkit/out/missiles_engine.png')); print(len(f),len(lab))
