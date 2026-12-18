"""wrecksheet.py out.png name... : per wreck a 3/4 view and a top view with a Roach-sized block for scale left out; 4 wrecks per row"""
import sys,json,subprocess,os,numpy as np,s3o
from PIL import Image,ImageDraw
out,*N=sys.argv[1:]; W,H=760,520; k=2; S=Image.new('RGB',(k*W*2,(len(N)+k-1)//k*H))
from concurrent.futures import ThreadPoolExecutor
def one(n):
    b=f'build/{n}/{n}'; m=s3o.load(b+'.s3o'); P=m['root']['verts'][:,:3]; lo,hi=P.min(0),P.max(0); c=((lo+hi)/2).tolist(); R=float(max(np.ptp(P,0))); y0=-min(0,float(lo[1])) if hi[1]>25 and 'ship' in sys.argv[0] else 0
    sh=[dict(yaw=30,pitch=38,dist=R*1.75,target=c,res=[W,H],out=f'out/ws_{n}_a.png'),dict(yaw=0,pitch=90,dist=R*4,target=c,ortho=R*1.45,res=[W,H],out=f'out/ws_{n}_t.png')]
    json.dump(dict(samples=40,exposure=.55,glow=2.,ground=[.36,.33,.29],models=[dict(s3o=b+'.s3o',tex1=b+'_1rgb.png',tex1a=b+'_1a.png',tex2=b+'_2.png',normal=b+'_n.png',team=[.1,.35,.9])],shots=sh),open(f'build/{n}/j.json','w'))
    subprocess.run(['./rend.sh',f'build/{n}/j.json'],stdout=subprocess.DEVNULL)
with ThreadPoolExecutor(3) as ex: list(ex.map(one,N))
for i,n in enumerate(N):
    x,y=i%k*2*W,i//k*H
    for j,v in enumerate('at'): S.paste(Image.open(f'out/ws_{n}_{v}.png').convert('RGB'),(x+j*W,y)); os.remove(f'out/ws_{n}_{v}.png')
    ImageDraw.Draw(S).text((x+8,y+6),n,(255,240,80))
S.save(out); print(out)
