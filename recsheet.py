"""python3 recsheet.py: the Maiden's flight recorder: two 3/4 views, top view, and a far game-camera view among wreck pieces -> out/maiden_recorder_sheet.png"""
import json,subprocess,os,numpy as np,s3o
from PIL import Image,ImageDraw
n='maiden_recorder'; b=f'build/{n}/{n}'; W,H=900,640
m=s3o.load(b+'.s3o'); P=m['root']['verts'][:,:3]; lo,hi=P.min(0),P.max(0); c=((lo+hi)/2); c[1]=max(c[1],8); c=c.tolist(); R=80.
md=lambda nm,at=(0,0,0),yaw=0:dict(s3o=f'build/{nm}/{nm}.s3o',tex1=f'build/{nm}/{nm}_1rgb.png',tex1a=f'build/{nm}/{nm}_1a.png',tex2=f'build/{nm}/{nm}_2.png',normal=f'build/{nm}/{nm}_n.png',team=[.1,.35,.9],at=list(at),yaw=yaw)
sh=[dict(yaw=35,pitch=32,dist=R*1.5,target=c,res=[W,H],out='out/rec_a.png'),dict(yaw=215,pitch=36,dist=R*1.5,target=c,res=[W,H],out='out/rec_b.png'),
    dict(yaw=90,pitch=90,dist=R*4,target=c,ortho=95,res=[W,H],out='out/rec_t.png')]
json.dump(dict(samples=40,exposure=.55,glow=2.,ground=[.36,.33,.29],models=[md(n)],shots=sh),open(f'build/{n}/j.json','w'))
ctx=[md(n)]+[md(w,a,y) for w,a,y in (('maiden_hull1',(-170,0,40),30),('maiden_tank',(120,0,-90),-60),('maiden_scrap1',(110,0,90),10)) if os.path.exists(f'build/{w}/{w}.s3o')]
json.dump(dict(samples=40,exposure=.55,glow=2.,ground=[.36,.33,.29],models=ctx,shots=[dict(yaw=20,pitch=60,dist=460,target=[-20,0,0],res=[W,H],out='out/rec_g.png')]),open(f'build/{n}/jg.json','w'))
for j in('j','jg'): subprocess.run(['./rend.sh',f'build/{n}/{j}.json'],stdout=subprocess.DEVNULL)
S=Image.new('RGB',(2*W,2*H))
for i,k in enumerate('abtg'): S.paste(Image.open(f'out/rec_{k}.png').convert('RGB'),(i%2*W,i//2*H))
S.save('out/maiden_recorder_sheet.png'); print('ok')
