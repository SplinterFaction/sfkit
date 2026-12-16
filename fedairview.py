"""python3 fedairview.py <name> [pose json]: aircraft sheet -> out/<name>_sheet.png (own helper for fedcondor/fedeagle/fedairengineer).
The craft is lifted off the ground so it reads as flying and casts a shadow; views: 3/4 front, 3/4 rear, side, top (ortho), from below, close 3/4, plus 64/40 px top."""
import sys,json,subprocess,numpy as np,s3o
from PIL import Image
n=sys.argv[1]; pose=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}; b=f'build/{n}/{n}'
m=s3o.load(b+'.s3o'); P=np.concatenate([p['verts'][:,:3]+np.array(q) for p,q,_ in s3o.walk(m['root']) if len(p['verts'])]); lo,hi=P.min(0),P.max(0)
R=float(max(np.ptp(P,0))); lift=R*.9-lo[1]; c=[float(x) for x in(lo+hi)/2]; c[1]+=lift
v=[('a',35,26,1.7),('b',212,30,1.7),('c',90,4,1.9),('top',0,90,3),('u',30,-32,1.5),('d',25,30,.95)]
sh=[dict(yaw=y,pitch=p,dist=R*d,target=c,out=f'out/{n}_{k}.png',res=[1000,700],**({'ortho':R*1.35} if k=='top' else {})) for k,y,p,d in v]
md=dict(s3o=b+'.s3o',tex1=b+'_1rgb.png',tex1a=b+'_1a.png',tex2=b+'_2.png',normal=b+'_n.png',team=[.1,.35,.9],at=[0,lift,0],pose=pose)
json.dump(dict(samples=64,exposure=.55,glow=2.,ground=[.36,.33,.29],models=[md],shots=sh),open(f'j_air_{n}.json','w'))
subprocess.run(['./rend.sh',f'j_air_{n}.json'],stdout=subprocess.DEVNULL)
s=Image.new('RGB',(2000,2100))
for i,(k,*_) in enumerate(v): s.paste(Image.open(f'out/{n}_{k}.png').convert('RGB'),(i%2*1000,i//2*700))
t=Image.open(f'out/{n}_top.png').convert('RGB').crop((150,0,850,700))
for j,px in enumerate((64,40)): s.paste(t.resize((px,px),Image.LANCZOS).resize((190,190),Image.NEAREST),(1800,700+10+j*200))
s.save(f'out/{n}_sheet.png'); print(f'out/{n}_sheet.png')
