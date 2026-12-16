"""python3 fedlineup.py: the five Fed commanders side by side at true size, 3/4 and top, composed into out/fedcom_lineup.png."""
import json,subprocess,numpy as np,s3o
from PIL import Image
N=['fedcommander']+['fedcommander_up%d'%i for i in range(1,5)]
M=[];x=0;B=[]
for n in N:
    m=s3o.load(f'build/{n}/{n}.s3o'); P=np.concatenate([p['verts'][:,:3]+np.array(q) for p,q,_ in s3o.walk(m['root']) if len(p['verts'])]); B.append((P.min(0),P.max(0)))
for i,(n,(lo,hi)) in enumerate(zip(N,B)):
    x+=(-lo[0]) if i else 0; b=f'build/{n}/{n}'
    M.append(dict(s3o=b+'.s3o',tex1=b+'_1rgb.png',tex1a=b+'_1a.png',tex2=b+'_2.png',normal=b+'_n.png',team=[.1,.35,.9],at=[x,0,0])); x+=hi[0]+18
x-=18; c=(x+B[0][0][0])/2
for m in M: m['at'][0]-=c
W=x
sh=[dict(yaw=20,pitch=24,dist=W*1.75,target=[0,45,0],lens=50,out='out/fedcom_lineup_a.png',res=[2400,900])]
json.dump(dict(samples=128,exposure=.55,glow=2.,ground=[.36,.33,.29],models=M,shots=sh),open('j_fedcom_lineup.json','w'))
subprocess.run(['./rend.sh','j_fedcom_lineup.json'],stdout=subprocess.DEVNULL)
# top view: the camera looks the other way along x, so mirror the row to keep small-to-large left to right
for m in M: m['at'][0]=-m['at'][0]
sh=[dict(yaw=0,pitch=90,dist=700,ortho=W*1.05,target=[0,10,10],out='out/fedcom_lineup_t.png',res=[2400,760])]
json.dump(dict(samples=128,exposure=.55,glow=2.,ground=[.36,.33,.29],models=M,shots=sh),open('j_fedcom_lineup_t.json','w'))
subprocess.run(['./rend.sh','j_fedcom_lineup_t.json'],stdout=subprocess.DEVNULL)
a=Image.open('out/fedcom_lineup_a.png').convert('RGB'); t=Image.open('out/fedcom_lineup_t.png').convert('RGB')
o=Image.new('RGB',(2400,a.height+t.height)); o.paste(a,(0,0)); o.paste(t,(0,a.height)); o.save('out/fedcom_lineup.png'); print('out/fedcom_lineup.png')
