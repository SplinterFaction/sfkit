"""Silverback: all guns turn to the same heading together (as in lozsilverback_lus.lua); flamebarrel1 turns about its own pivot.
Reports the worst cut between each moving group and everything else, and between groups, plus each barrel vs its own turret."""
import sys; sys.path[:0]=['/home/scarylepoo/sfkit','/home/scarylepoo/sfkit/lib']
import s3o,numpy as np
m=s3o.load(sys.argv[1]); PI=[float(x) for x in sys.argv[2:]] or [0.]
W={p['name']:(p,np.array(q,float)) for p,q,_ in s3o.walk(m['root'])}
R=max(np.ptp(np.concatenate([p['verts'][:,:3]+np.array(q) for p,q,_ in s3o.walk(m['root']) if len(p['verts'])]),0)); cell=R/170
def pts(p):
    v=p['verts'][:,:3]; t=np.asarray(p['tris']).reshape(-1,3)
    if not len(t): return np.zeros((0,3))
    A,B,C=v[t[:,0]],v[t[:,1]],v[t[:,2]]; k=int(np.clip(max(np.linalg.norm(B-A,axis=1).max(),np.linalg.norm(C-A,axis=1).max())/(cell*.7),6,60))
    return np.unique(np.round(np.concatenate([A+(B-A)*a+(C-A)*b for a in np.linspace(0,1,k+1) for b in np.linspace(0,1-a,max(1,int((1-a)*k)+1))]),2),axis=0)
P={k:pts(p)+q for k,(p,q) in W.items()}          # world points at rest
def key(a): g=np.floor(a[:,[0,2]]/cell).astype(int)+4096; return g[:,0]*8192+g[:,1]
def hmap(r):
    k=key(r); u,inv=np.unique(k,return_inverse=True); hi=np.full(len(u),-1e9); lo=np.full(len(u),1e9); np.maximum.at(hi,inv,r[:,1]); np.minimum.at(lo,inv,r[:,1]); return u,lo,hi
def depth(q,hm):
    u,lo,hi=hm; kk=key(q); j=np.clip(np.searchsorted(u,kk),0,len(u)-1); ok=u[j]==kk
    d=np.where(ok,np.minimum(hi[j]-q[:,1],q[:,1]-lo[j]),-1); i=d.argmax(); return d[i],q[i]
def roty(q,piv,a): q=q-piv; return np.stack([q[:,0]*np.cos(a)+q[:,2]*np.sin(a),q[:,1],-q[:,0]*np.sin(a)+q[:,2]*np.cos(a)],1)+piv
def rotx(q,piv,a):
    a=-a; q=q-piv; return np.stack([q[:,0],q[:,1]*np.cos(a)-q[:,2]*np.sin(a),q[:,1]*np.sin(a)+q[:,2]*np.cos(a)],1)+piv
G={'main':('heavyrailturret1','heavyrailbarrel1','heavyrailfirepoint1'),'rail1':('railturret1','railbarrel1','railfirepoint1'),
   'rail2':('railturret2','railbarrel2','railfirepoint2'),'flame':(None,'flamebarrel1','flamefirepoint1')}
static=[k for k in W if not any(k in g for g in G.values())]
SH=hmap(np.concatenate([P[k] for k in static if len(P[k])]))
for pitch in PI:
    worst={}
    def note(k,d,at,h):
        if d>max(.05,worst.get(k,(0,))[0]): worst[k]=(round(float(d),2),'heading',h,'at',at.round(1).tolist())
    # barrel vs own turret
    for g,(t,b,f) in G.items():
        if t is None: continue
        q=rotx(P[b],W[b][1],np.radians(pitch)); d,at=depth(q,hmap(P[t])); note(g+' barrel vs own turret',d,at,0)
    for h in range(0,360,5):
        a=np.radians(h); M={}
        for g,(t,b,f) in G.items():
            qb=rotx(P[b],W[b][1],np.radians(pitch))
            if t: piv=W[t][1]; M[g]=np.concatenate([roty(P[t],piv,a),roty(qb,piv,a)])
            else: M[g]=roty(qb,W[b][1],a)
        for g in M:
            d,at=depth(M[g],SH); note(g+' vs hull',d,at,h)
        HM={g:hmap(M[g]) for g in M}
        for g in M:
            for o in M:
                if o<=g: continue
                d,at=depth(M[g],HM[o]); d2,at2=depth(M[o],HM[g])
                if d2>d: d,at=d2,at2
                note(g+' vs '+o,d,at,h)
    print('pitch',pitch,worst or 'clear')
