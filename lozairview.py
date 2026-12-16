"""python3 lozairview.py <name> [yaw pitch ...]: extra views of a flying unit lifted 200 elmos off the ground -> out/<name>_v<i>.png (default: from below)"""
import sys,json,subprocess,numpy as np,s3o
n=sys.argv[1]; a=[float(x) for x in sys.argv[2:]] or [30,-35,200,-60]; b=f'build/{n}/{n}'
m=s3o.load(b+'.s3o'); P=np.concatenate([p['verts'][:,:3]+np.array(q) for p,q,_ in s3o.walk(m['root']) if len(p['verts'])]); lo,hi=P.min(0),P.max(0); c=[float(x) for x in(lo+hi)/2]; R=float(max(np.ptp(P,0)))
H=200; c[1]+=H
sh=[dict(yaw=a[i],pitch=a[i+1],dist=R*1.7,target=c,out=f'out/{n}_v{i//2}.png',res=[1000,700]) for i in range(0,len(a),2)]
json.dump(dict(samples=48,exposure=.7,glow=2.,sky=.5,ground=[.36,.33,.29],models=[dict(s3o=b+'.s3o',tex1=b+'_1rgb.png',tex1a=b+'_1a.png',tex2=b+'_2.png',normal=b+'_n.png',team=[.1,.35,.9],at=[0,H,0])],shots=sh),open(f'j_lav_{n}.json','w'))
subprocess.run(['./rend.sh',f'j_lav_{n}.json'],stdout=subprocess.DEVNULL)
print(' '.join(s['out'] for s in sh))
