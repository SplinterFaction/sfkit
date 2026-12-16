"""python3 check.py <name> <original.s3o>: same piece tree? sizes, counts, muzzle and turret positions in elmos"""
import sys,s3o,numpy as np
n,o=sys.argv[1:3]; a,b=s3o.load(o),s3o.load(f'build/{n}/{n}.s3o')
t=lambda p:(p['name'],tuple(sorted(t(c) for c in p['children'])))
print('PIECE TREE',"identical" if t(a['root'])==t(b['root']) else 'DIFFERENT'); print('verts,tris  original',s3o.stats(a),' new',s3o.stats(b))
for l,m in(('original',a),('new',b)):
    P=[p['verts'][:,:3]+np.array(q) for p,q,_ in s3o.walk(m['root']) if len(p['verts'])]; P=np.concatenate(P); print(l,'bounds min',P.min(0).round(1),'max',P.max(0).round(1),'header',m['radius'],m['height'],m['mid'])
A={p['name']:q for p,q,_ in s3o.walk(a['root'])}
for p,q,_ in s3o.walk(b['root']): print('%-20s'%p['name'],'orig',np.round(A.get(p['name'],(0,0,0)),1),'new',np.round(q,1))
