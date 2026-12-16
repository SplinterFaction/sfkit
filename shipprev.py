"""python3 shipprev.py <name> <waterline elmos> [ref]: ship preview, floating at its waterline -> out/<name>_sheet.png
views a 3/4 front, b 3/4 rear, c side, top (ortho), d close front, e close rear; 64 and 40 px icons. 'ref' renders ref/<name>.s3o (old model) to out/o_<name>_a/_t.png"""
import sys,json,subprocess,numpy as np,s3o
from PIL import Image
n=sys.argv[1]; wl=float(sys.argv[2]); ref='ref' in sys.argv; b=f'build/{n}/{n}'
src=f'ref/{n}.s3o' if ref else b+'.s3o'
m=s3o.load(src); P=np.concatenate([p['verts'][:,:3]+np.array(q) for p,q,_ in s3o.walk(m['root']) if len(p['verts'])]); lo,hi=P.min(0),P.max(0)
R=float(max(np.ptp(P,0))); c=[float(x) for x in(lo+hi)/2]; c[1]=float(hi[1]-wl)*.4
v=[('a',35,26,2.4),('b',212,32,2.4),('c',90,7,2.4),('top',0,90,3),('d',28,22,1.4),('e',150,36,1.4)]
if ref: v=[('a',35,26,2.4),('top',0,90,3)]
o=(lambda k:f'out/o_{n}_{"t" if k=="top" else k}.png') if ref else (lambda k:f'out/{n}_{k}.png')
sh=[dict(yaw=y,pitch=p,dist=R*d,target=c,out=o(k),res=[1000,700],**({'ortho':R*1.75} if k=='top' else {})) for k,y,p,d in v]
mod=dict(s3o=src,at=[0,-wl,0],team=[.1,.35,.9]); mod.update(dict(tex1='ref/lego2skin_explorer.png',tex1a='ref/lego2skin_explorer_a.png',tex2='ref/lego2skin_explorerglowy.png') if ref else dict(tex1=b+'_1rgb.png',tex1a=b+'_1a.png',tex2=b+'_2.png',normal=b+'_n.png'))
json.dump(dict(samples=64,exposure=.55,glow=2.,ground=[.075,.15,.19],models=[mod],shots=sh),open(f"j_shp_{n}.json",'w'))
subprocess.run(['./rend.sh',f"j_shp_{n}.json"],stdout=subprocess.DEVNULL)
if not ref:
    s=Image.new('RGB',(2000,2100))
    for i,(k,*_) in enumerate(v): s.paste(Image.open(f'out/{n}_{k}.png').convert('RGB'),(i%2*1000,i//2*700))
    t=Image.open(f'out/{n}_top.png').convert('RGB').crop((150,0,850,700))
    for j,px in enumerate((64,40)): s.paste(t.resize((px,px),Image.LANCZOS).resize((190,190),Image.NEAREST),(1800,700+10+j*200))
    s.save(f'out/{n}_sheet.png'); print(f'out/{n}_sheet.png')
