"""python3 group.py <out> <sea|land> <gap> row1a,row1b/row2a,... [team2 from row k]: many builds in one scene, front view + top. Rows behind each other, each row centred."""
import sys,json,subprocess,numpy as np,s3o
out,kind,gap,rows=sys.argv[1:5]; gap=float(gap); M=[]; z=0; W=0
def bb(n):
    P=np.concatenate([p['verts'][:,:3]+np.array(q) for p,q,_ in s3o.walk(s3o.load(f'build/{n}/{n}.s3o')['root']) if len(p['verts'])]); return P.min(0),P.max(0)
for r in rows.split('/'):
    B=[(n,*bb(n)) for n in r.split(',')]; w=sum(h[0]-l[0] for _,l,h in B)+gap*(len(B)-1); d=max(h[2]-l[2] for _,l,h in B); x=w/2; W=max(W,w)
    for n,l,h in B:
        b=f'build/{n}/{n}'; M.append(dict(s3o=b+'.s3o',at=[float(x-h[0]),-1. if kind=='sea' else 0.,float(z-d/2-(l[2]+h[2])/2)],team=[.1,.35,.9] if n[:3]!='loz' and n not in('f2landfac','smallshieldgenerator','largeshieldgenerator') else [.75,.06,.05],tex1=b+'_1rgb.png',tex1a=b+'_1a.png',tex2=b+'_2.png',normal=b+'_n.png')); x-=h[0]-l[0]+gap
    z-=d+gap
c=[0.,10.,float(z/2)]; D=max(W,-z*1.5)
sh=[dict(yaw=12,pitch=38,dist=D*1.5,target=c,out=f'out/{out}.png',res=[2400,1500]),dict(yaw=0,pitch=90,dist=D*3,target=c,out=f'out/{out}_top.png',res=[2400,1500],ortho=float(max(W,-z*1.6)*1.06))]
json.dump(dict(samples=64,exposure=.55,glow=2.,ground=[.075,.15,.19] if kind=='sea' else [.36,.33,.29],models=M,shots=sh),open(f'j_grp_{out}.json','w')); subprocess.run(['./rend.sh',f'j_grp_{out}.json'],stdout=subprocess.DEVNULL)
