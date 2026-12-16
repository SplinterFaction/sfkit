"""python3 myview.py <name> : full-body 3/4 views (front-left, rear-right, front low) -> out/<name>_x.png (own helper, not shared)"""
import sys,json,subprocess,numpy as np,s3o
from PIL import Image
n=sys.argv[1]; b=f'build/{n}/{n}'; m=s3o.load(b+'.s3o')
P=np.concatenate([p['verts'][:,:3]+np.array(q) for p,q,_ in s3o.walk(m['root']) if len(p['verts'])]); lo,hi=P.min(0),P.max(0); c=[float(x) for x in(lo+hi)/2]; R=float(max(np.ptp(P,0)))
v=[('x1',35,22,2.0),('x2',215,28,2.0),('x3',-20,8,2.0)]
sh=[dict(yaw=y,pitch=p,dist=R*d,target=c,out=f'out/{n}_{k}.png',res=[700,700]) for k,y,p,d in v]
json.dump(dict(samples=48,exposure=.55,glow=2.,ground=[.36,.33,.29],models=[dict(s3o=b+'.s3o',tex1=b+'_1rgb.png',tex1a=b+'_1a.png',tex2=b+'_2.png',normal=b+'_n.png',team=[.1,.35,.9])],shots=sh),open(f'j_my_{n}.json','w'))
subprocess.run(['./rend.sh',f'j_my_{n}.json'],stdout=subprocess.DEVNULL)
s=Image.new('RGB',(2100,700))
for i,(k,*_) in enumerate(v): s.paste(Image.open(f'out/{n}_{k}.png').convert('RGB'),(i*700,0))
s.save(f'out/{n}_x.png'); print(f'out/{n}_x.png')
