"""SF hard-surface kit: geometry primitives. Units: elmos. Axes as in game: x = side, y = up, z = forward.
A Part is a list of polygons; every polygon becomes its own planar texture island.
Instances of a Part (Piece.add with at=...) share texture space."""
import numpy as np
V=lambda *a: np.array(a,float)
def nrm(v): v=np.asarray(v,float); return v/max(np.linalg.norm(v),1e-9)
def pnormal(p):
    p=np.asarray(p); q=np.roll(p,-1,0)
    return nrm(np.cross(p-p.mean(0),q-p.mean(0)).sum(0))

class Face:
    __slots__=('p','mat','n','cn','uvc','grp','sw')      # cn: per-corner normals (smooth), uvc: unrolled 2d coords
    def __init__(s,p,mat,cn=None,uvc=None,grp=None): s.sw=None; s.grp=grp; s.p=np.asarray(p,float); s.mat=mat; s.n=pnormal(s.p); s.cn=cn; s.uvc=uvc
class Part:
    def __init__(s,faces,ao=True,density=1.): s.faces=faces; s.ao=ao; s.density=density
    def xf(s,R=None,t=(0,0,0)):
        R=np.eye(3) if R is None else R
        return Part([Face(f.p@R.T+np.array(t),f.mat,None if f.cn is None else f.cn@R.T,f.uvc,f.grp) for f in s.faces],s.ao,s.density)
    def mirror(s):
        M=np.array([-1,1,1.])
        return Part([Face(f.p[::-1]*M,f.mat,None if f.cn is None else f.cn[::-1]*M,None if f.uvc is None else f.uvc[::-1]*[-1,1],f.grp) for f in s.faces],s.ao,s.density)
    def __add__(s,o): return Part(s.faces+o.faces,s.ao and o.ao,s.density)
def rot(ax,deg):
    a=np.radians(deg); c,s=np.cos(a),np.sin(a)
    return {'x':np.array([[1,0,0],[0,c,-s],[0,s,c]]),'y':np.array([[c,0,s],[0,1,0],[-s,0,c]]),'z':np.array([[c,-s,0],[s,c,0],[0,0,1.]])}[ax]
class Piece:
    def __init__(s,name,off): s.name=name; s.off=off; s.items=[]; s.children=[]
    def add(s,part,at=None):
        """at: list of offsets -> instances sharing texture space"""
        s.items.append((part,[(0,0,0)] if at is None else at)); return part
    def both(s,part): s.add(part); s.add(part.mirror())
    def child(s,name,off): c=Piece(name,off); s.children.append(c); return c

def m_(mat,n,c): return mat(n,c) if callable(mat) else mat

def inset(poly,d):
    """move every edge of a ccw 2d polygon inwards by d (scalar or per edge)"""
    p=np.asarray(poly,float); k=len(p); d=np.broadcast_to(d,(k,)).astype(float)
    e=np.roll(p,-1,0)-p; e/=np.linalg.norm(e,axis=1,keepdims=True); n=np.stack([-e[:,1],e[:,0]],1)
    out=[]
    for i in range(k):
        a,b=i-1,i; A=np.array([n[a],n[b]]); r=np.array([n[a]@p[i]+d[a],n[b]@p[i]+d[b]])
        out.append(np.linalg.solve(A,r) if abs(np.linalg.det(A))>.05 else p[i]+n[b]*d[b])
    return np.array(out)
def area2(p): x,y=np.asarray(p).T; return .5*np.sum(x*np.roll(y,-1)-y*np.roll(x,-1))

def loft(secs,mat,caps=(True,True),skip=()):
    """secs: list of equally long 3d rings. Outward orientation is fixed automatically. skip: ring edge indexes to leave out"""
    secs=[np.asarray(s,float) for s in secs]; k=len(secs[0]); F=[]
    assert all(len(x)==k for x in secs),'loft: all sections need the same number of points, got %s'%[len(x) for x in secs]
    ctr=np.mean([s.mean(0) for s in secs],0); polys=[]
    for a,b in zip(secs,secs[1:]):
        for i in range(k):
            if i in skip: continue
            j=(i+1)%k; q=np.array([a[i],a[j],b[j],b[i]])
            keep=[x for x in range(4) if np.linalg.norm(q[x]-q[x-1])>1e-4]
            if len(keep)>2: polys.append(q[keep])
    vol=sum(np.dot(p.mean(0)-ctr,np.cross(p[1]-p[0],p[2]-p[0])) for p in polys)
    if caps[0]: polys.append(secs[0][::-1])
    if caps[1]: polys.append(secs[-1])
    if vol<0: polys=[p[::-1] for p in polys]
    for p in polys:
        n=pnormal(p); F.append(Face(p,m_(mat,n,p.mean(0))))
    return Part(F)
def _ax(axis,uv,w):
    uv=np.asarray(uv,float); o=np.zeros((len(uv),3))
    i={'x':(2,1,0),'y':(0,2,1),'z':(0,1,2)}[axis]; o[:,i[0]]=uv[:,0]; o[:,i[1]]=uv[:,1]; o[:,i[2]]=w; return o
def stack(poly,levels,mat,axis='y',caps=(True,True),skip=()):
    """poly 2d ((z,y) for axis x, (x,z) for axis y, (x,y) for axis z); levels: (position along axis, inset)"""
    p=np.asarray(poly,float)
    if area2(p)<0: p=p[::-1]
    return loft([_ax(axis,inset(p,i) if np.any(i) else p,w) for w,i in levels],mat,caps,skip)
def block(x0,x1,y0,y1,z0,z1,mat,c=.8,axis='z',caps=(True,True)):
    """box with all long edges and both ends chamfered by c"""
    r={'x':((z0,z1,y0,y1),x0,x1),'y':((x0,x1,z0,z1),y0,y1),'z':((x0,x1,y0,y1),z0,z1)}[axis]
    (a,b,d,e),l,h=r
    o=[(a+c,d),(b-c,d),(b,d+c),(b,e-c),(b-c,e),(a+c,e),(a,e-c),(a,d+c)] if c else [(a,d),(b,d),(b,e),(a,e)]
    lv=[(l,c*.7),(l+c,0),(h-c,0),(h,c*.7)] if c else [(l,0),(h,0)]
    return stack(o,lv,mat,axis,caps)
def box(x0,x1,y0,y1,z0,z1,mat,skip=()):
    p=block(x0,x1,y0,y1,z0,z1,mat,0)
    d={'-x':(0,-1),'+x':(0,1),'-y':(1,-1),'+y':(1,1),'-z':(2,-1),'+z':(2,1)}
    for s in skip: a,g=d[s]; p.faces=[f for f in p.faces if f.n[a]*g<.9]
    return p
def slabon(quad,t,c,mat,side=None,sink=.3):
    """raised armour plate on a surface: polygon (3d, outward winding), thickness t, bevel c"""
    q=np.asarray(quad,float); n=pnormal(q); m=q.mean(0)
    if (n[1] if abs(n[1])>.3 else n@(m*[1,0,1]))<0: q=q[::-1]; n=-n      # always face outwards
    o=q.mean(0); u=nrm(q[1]-q[0]); v=np.cross(n,u)
    p2=np.stack([(q-o)@u,(q-o)@v],1); ring=lambda i,h:o+inset(p2,i)@np.stack([u,v])+n*h
    a,b,d=ring(0,-sink),ring(0,t*.45),ring(c,t)
    F=[Face(d,mat)]
    for lo,hi in((a,b),(b,d)):
        for i in range(len(q)):
            j=(i+1)%len(q); F.append(Face([lo[i],lo[j],hi[j],hi[i]],side or mat))
    return Part(F)
def lathe(prof,mat,axis='y',n=16,caps=(True,True),phase=.5,smooth=True):
    """prof: (position along axis, radius) list; mat may be a list, one per segment"""
    prof=[tuple(map(float,x)) for x in prof]; F=[]
    ang=(np.arange(n)+phase)/n*2*np.pi
    P=lambda a,r,t:_ax(axis,[(np.cos(t)*r,np.sin(t)*r)],a)[0]
    for k,((a0,r0),(a1,r1)) in enumerate(zip(prof,prof[1:])):
        mt=mat[k] if isinstance(mat,(list,tuple)) else mat
        sl=np.hypot(a1-a0,r1-r0)
        if sl<1e-6: continue
        R=max(r0,r1)
        for i in range(n):
            t0,t1=ang[i],ang[i]+2*np.pi/n
            q=[P(a0,r0,t0),P(a0,r0,t1),P(a1,r1,t1),P(a1,r1,t0)]
            w=2*np.pi/n*R; s0=i*w
            uv=[(s0,0),(s0+w,0),(s0+w,sl),(s0,sl)]
            N=[nrm(P(-(r1-r0)/sl,(a1-a0)/sl,t) if True else 0) for t in(t0,t1,t1,t0)]
            if a1<a0 and abs(r1-r0)<1e-9: N=[-x for x in N]
            mid=np.mean(q,0); 
            if r0<1e-6: q,uv,N=[q[0],q[2],q[3]],[uv[0],uv[2],uv[3]],[N[0],N[2],N[3]]
            elif r1<1e-6: q,uv,N=q[:3],uv[:3],N[:3]
            nn=pnormal(q)
            if nn@np.mean(N,0)<0: q,uv,N=q[::-1],uv[::-1],N[::-1]
            if pnormal(q)@np.mean(N,0)<0: N=[-x for x in N]
            f=Face(q,mt,np.array(N) if smooth else None,np.array(uv) if smooth else None,(id(prof),k) if smooth else None); F.append(f)
    for c,(a,r),o in((caps[0],prof[0],-1),(caps[1],prof[-1],1)):
        if c and r>1e-6:
            q=np.array([P(a,r,t) for t in ang]); d=_ax(axis,[(0,0)],o)[0]
            if pnormal(q)@d<0: q=q[::-1]
            F.append(Face(q,(mat[0] if o<0 else mat[-1]) if isinstance(mat,(list,tuple)) else mat))
    return Part(F)
def beam(a,b,w,h,mat,up=(0,1,0),taper=1.,caps=(True,True)):
    a,b=np.array(a,float),np.array(b,float); d=nrm(b-a); s=nrm(np.cross(up,d)); u=np.cross(d,s)
    r=lambda p,k:np.array([p+s*x*w/2*k+u*y*h/2*k for x,y in((-1,-1),(1,-1),(1,1),(-1,1))])
    return loft([r(a,1),r(b,taper)],mat,caps)
def earclip(p):
    """triangulate a planar polygon (2d, ccw)"""
    idx=list(range(len(p))); T=[]
    cr=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    g=0
    while len(idx)>3 and g<500:
        g+=1; best=None
        for k in range(len(idx)):
            a,b,c=idx[k-1],idx[k],idx[(k+1)%len(idx)]
            if cr(p[a],p[b],p[c])<=1e-9: continue
            if any(cr(p[a],p[b],p[q])>1e-9 and cr(p[b],p[c],p[q])>1e-9 and cr(p[c],p[a],p[q])>1e-9 for q in idx if q not in(a,b,c)): continue
            L=np.linalg.norm(p[a]-p[c])
            if best is None or L<best[0]: best=(L,k,(a,b,c))
        if best is None: break
        T.append(best[2]); idx.pop(best[1])
    if len(idx)==3: T.append(tuple(idx))
    return T
