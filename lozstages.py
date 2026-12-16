"""python3 lozstages.py out.png name1 name2 ...: models side by side, top and 3/4 rows (own lineup tool for the loz eco buildings)"""
import sys,json,subprocess,numpy as np,s3o
from PIL import Image
out=sys.argv[1]; N=sys.argv[2:]; gap=float(__import__('os').environ.get('GAP','90'))
M=[]; 
for i,n in enumerate(N):
    b=f'build/{n}/{n}'; M.append(dict(s3o=b+'.s3o',tex1=b+'_1rgb.png',tex1a=b+'_1a.png',tex2=b+'_2.png',normal=b+'_n.png',team=[.1,.35,.9],at=[(i-(len(N)-1)/2)*gap,0,0]))
W=gap*len(N)
sh=[dict(yaw=180,pitch=90,dist=600,target=[0,0,0],ortho=W,out='out/_st_top.png',res=[int(480*len(N)),480]),
    dict(yaw=20,pitch=30,dist=W*1.5,target=[0,15,0],out='out/_st_a.png',res=[int(480*len(N)),600])]
json.dump(dict(samples=48,exposure=.55,glow=2.,ground=[.36,.33,.29],models=M,shots=sh),open('j_lozstages.json','w'))
subprocess.run(['./rend.sh','j_lozstages.json'],stdout=subprocess.DEVNULL)
a=Image.open('out/_st_top.png').convert('RGB'); b=Image.open('out/_st_a.png').convert('RGB')
s=Image.new('RGB',(a.width,a.height+b.height)); s.paste(b,(0,0)); s.paste(a,(0,b.height)); s.save(out); print(out)
