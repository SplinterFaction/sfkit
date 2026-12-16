"""python3 preview.py <name> [r g b]: 6-view sheet at out/<name>_sheet.png, plus a 64 px and 40 px top view. Size adapts to the model."""
import sys,json,subprocess,os,numpy as np,s3o
from PIL import Image
n=sys.argv[1]; team=[float(x) for x in sys.argv[2:5]] or [.1,.35,.9]; b=f'build/{n}/{n}'
m=s3o.load(b+'.s3o'); P=np.concatenate([p['verts'][:,:3]+np.array(q) for p,q,_ in s3o.walk(m['root']) if len(p['verts'])]); lo,hi=P.min(0),P.max(0); c=[float(x) for x in(lo+hi)/2]; R=float(max(np.ptp(P,0)))
c[1]*=.8; v=[('a',35,26,1.9),('b',212,34,1.9),('c',90,7,2.1),('top',0,90,3),('d',25,24,1.15),('e',155,38,1.15)]
sh=[dict(yaw=y,pitch=p,dist=R*d,target=c,out=f'out/{n}_{k}.png',res=[1000,700],**({'ortho':R*1.75} if k=='top' else {})) for k,y,p,d in v]
json.dump(dict(samples=64,exposure=.55,glow=2.,ground=[.36,.33,.29],models=[dict(s3o=b+'.s3o',tex1=b+'_1rgb.png',tex1a=b+'_1a.png',tex2=b+'_2.png',normal=b+'_n.png',team=team)],shots=sh),open(f'j_prev_{n}.json','w'))
subprocess.run(['./rend.sh',f'j_prev_{n}.json'],stdout=subprocess.DEVNULL)
s=Image.new('RGB',(2000,2100))
for i,(k,*_) in enumerate(v): s.paste(Image.open(f'out/{n}_{k}.png').convert('RGB'),(i%2*1000,i//2*700))
t=Image.open(f'out/{n}_top.png').convert('RGB').crop((150,0,850,700))
for j,px in enumerate((64,40)): s.paste(t.resize((px,px),Image.LANCZOS).resize((190,190),Image.NEAREST),(1800,700+10+j*200))
s.save(f'out/{n}_sheet.png'); print(f'out/{n}_sheet.png')
