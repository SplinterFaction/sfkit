"""python3 clear.py <name> [pitch degrees, up is positive, default 0]...: turn every turret through 360 deg and report how deep it cuts into anything else (elmos).
Barrel pieces (name contains 'barrel') are pitched about their own origin first. Run it on ref/x.s3o too (give the path) to see what the original did."""
import sys,s3o,numpy as np
n=sys.argv[1]; m=s3o.load(n if n.endswith('.s3o') else f'build/{n}/{n}.s3o'); PI=[float(x) for x in sys.argv[2:]] or [0.]
def pts(p):
    v=p['verts'][:,:3]; t=np.asarray(p['tris']).reshape(-1,3)
    if not len(t): return np.zeros((0,3))
    A,B,C=v[t[:,0]],v[t[:,1]],v[t[:,2]]; k=int(np.clip(max(np.linalg.norm(B-A,axis=1).max(),np.linalg.norm(C-A,axis=1).max())/(cell*.7),6,60))
    return np.unique(np.round(np.concatenate([A+(B-A)*a+(C-A)*b for a in np.linspace(0,1,k+1) for b in np.linspace(0,1-a,max(1,int((1-a)*k)+1))]),2),axis=0)
R=max(np.ptp(np.concatenate([p['verts'][:,:3]+np.array(q) for p,q,_ in s3o.walk(m['root']) if len(p['verts'])]),0)); cell=R/170
W={p['name']:(p,np.array(q,float)) for p,q,_ in s3o.walk(m['root'])}; P={k:pts(p) for k,(p,q) in W.items()}
def sub(p): return [p['name']]+[x for c in p['children'] for x in sub(c)]
def key(a): g=np.floor(a[:,[0,2]]/cell).astype(int)+4096; return g[:,0]*8192+g[:,1]
for T in [k for k in W if 'turret' in k.lower()]:
    names=sub(W[T][0]); piv=W[T][1]
    for pitch in PI:
        M=[]; bar=[b for b in names if 'barrel' in b.lower()]
        for x in names:
            q=P[x]+W[x][1]; b=[b for b in bar if x in sub(W[b][0])]
            if b and len(q): o=W[b[0]][1]; q=q-o; a=-np.radians(pitch); q=np.stack([q[:,0],q[:,1]*np.cos(a)-q[:,2]*np.sin(a),q[:,1]*np.sin(a)+q[:,2]*np.cos(a)],1)+o
            M.append(q)
        M=np.concatenate(M)-piv; worst={}
        for o in W:
            if o in names or not len(P[o]): continue
            r=P[o]+W[o][1]; k=key(r); u,inv=np.unique(k,return_inverse=True); hi=np.full(len(u),-1e9); lo=np.full(len(u),1e9); np.maximum.at(hi,inv,r[:,1]); np.minimum.at(lo,inv,r[:,1])
            for d in range(0,360,5):
                a=np.radians(d); q=np.stack([M[:,0]*np.cos(a)+M[:,2]*np.sin(a),M[:,1],-M[:,0]*np.sin(a)+M[:,2]*np.cos(a)],1)+piv
                kk=key(q); j=np.clip(np.searchsorted(u,kk),0,len(u)-1); ok=u[j]==kk; dep=np.where(ok,np.minimum(hi[j]-q[:,1],q[:,1]-lo[j]),-1); i=dep.argmax()
                if dep[i]>max(.05,worst.get(o,(0,))[0]): worst[o]=(round(float(dep[i]),2),'heading',d,'at',q[i].round(1).tolist())
        print(T,'pitch',pitch,worst or 'clear')
