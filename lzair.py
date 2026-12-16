"""Loz aircraft helpers (lozgnat, lozwasp, lozbumblebee, lozhornet, lozlocust).
All arguments are in ELMOS; geometry comes out in design units (elmos / K), placed in the craft's absolute frame.
Air(K,tree): tree = [(name,parent,(x,y,z) absolute elmos)], as listed in air_trees.txt."""
from kit import *
def ccw(p):
    p=[tuple(map(float,x)) for x in p]
    return p if area2(np.array(p))>0 else p[::-1]
TOP=lambda n,c:'armor2' if n[1]<-.35 else('team' if n[1]>.6 else 'armor')
SIDE=lambda n,c:'armor2' if n[1]<-.35 else('armor' if n[1]>.6 else 'armor2')
class Air:
    def __init__(s,K,tree):
        s.K=K; s.P={}; s.A={}; s.D=[]
        for n,par,p in tree:
            a=np.array(p,float)
            pc=Piece(n,tuple(a/K)) if par is None else s.P[par].child(n,tuple((a-s.A[par])/K))
            s.P[n]=pc; s.A[n]=a
    def e(s,*v): return np.array(v,float)/s.K
    def add(s,piece,part,both=False,at=None):
        """part in absolute design coords; at = list of elmo offsets for shared instances"""
        q=part.xf(t=-s.A[piece]/s.K)
        if both: s.P[piece].both(q)
        else: s.P[piece].add(q,None if at is None else [tuple(np.array(a,float)/s.K) for a in at])
        return q
    # ---------------- shapes (elmo inputs)
    def lathe(s,prof,mat,axis='z',n=12,caps=(True,True),at=(0,0,0),R=None,smooth=True,phase=.5):
        p=lathe([(a/s.K,r/s.K) for a,r in prof],mat,axis,n,caps,phase,smooth)
        return p.xf(R,s.e(*at))
    def body(s,secs,mat,caps=(True,True),skip=()):
        """secs: (z, half width, y bottom, y top[, belly flat 0..1]) -> octagonal loft"""
        R=[]
        for q in secs:
            z,w,yb,yt=q[:4]; f=q[4] if len(q)>4 else .5; h=yt-yb
            half=[(w*f,yb),(w,yb+h*.35),(w,yb+h*.62),(w*.62,yt)]
            R.append([(x/s.K,y/s.K,z/s.K) for x,y in half]+[(-x/s.K,y/s.K,z/s.K) for x,y in half[::-1]])
        return loft(R,mat,caps,skip)
    def wing(s,secs,mat,caps=(True,True)):
        """secs along the span: (x, z leading, z trailing, y, thickness) -> chamfered blade"""
        R=[]
        for x,zf,zb,y,t in secs:
            c=min(t*1.3,(zf-zb)*.3)
            ring=[(zf,y),(zf-c,y+t/2),(zb+c*.6,y+t/2),(zb,y),(zb+c*.6,y-t/2),(zf-c,y-t/2)]
            R.append([(x/s.K,yy/s.K,zz/s.K) for zz,yy in ring])
        return loft(R,mat,caps)
    def plate(s,poly,y0,y1,mat,c=.25,axis='y',caps=(True,True)):
        """extruded chamfered plate: poly 2d in elmos ((x,z) for axis y)"""
        P=np.array(ccw(poly))/s.K; c=c/s.K; y0/=s.K; y1/=s.K
        return stack(P,[(y0,c*.7),(y0+c,0),(y1-c,0),(y1,c*.7)],mat,axis,caps)
    def slab(s,quad,t,c,mat,side=None):
        return slabon(np.array(quad,float)/s.K,t/s.K,c/s.K,mat,side)
    def beam(s,a,b,w,h,mat,up=(0,1,0),taper=1.):
        return beam(s.e(*a),s.e(*b),w/s.K,h/s.K,mat,up,taper)
    def blk(s,x0,x1,y0,y1,z0,z1,mat,c=.2,axis='z'):
        k=s.K; return block(x0/k,x1/k,y0/k,y1/k,z0/k,z1/k,mat,c/k,axis)
    def nozzle(s,p,r,L,mat='armor2',ring='metal'):
        """jet pod whose mouth faces -z at p (piece sits a hair behind it); body runs L forward"""
        x,y,z=p
        a=s.lathe([(z,r*.78),(z+.25*r,r),(z+L*.55,r*1.02),(z+L*.85,r*.85),(z+L,r*.35)],[ring,mat,mat,'armor'],'z',12,(False,True),at=(x,y,0))
        b=s.lathe([(z+.55*r,0),(z+.55*r,r*.8)],['heat'],'z',12,(False,False),at=(x,y,0))
        c=s.lathe([(z+.55*r,r*.8),(z,r*.78)],['dark'],'z',12,(False,False),at=(x,y,0))
        return a+b+c
    def eye(s,p,r,axis='x',mat='glow',n=8,sq=1.,yaw=0.,pitch=0.):
        """faceted compound-eye dome, bulging along +x turned yaw degrees towards +z and pitch up"""
        prof=[(-r*.3,r*.9),(0,r),(r*.45,r*.9),(r*.8,r*.6),(r*.98,r*.25),(r,0)]
        if isinstance(mat,str): mat=['armor2',mat,mat,mat,mat]
        e=s.lathe([(a*sq,b) for a,b in prof],mat,'x',n,(False,False),smooth=False)
        return e.xf(rot('y',-yaw)@rot('z',pitch),s.e(*p))
    def ball(s,p,r,mat='armor2',ring='amber'):
        x,y,z=p; k=r
        return s.lathe([(-k,0),(-k*.8,k*.6),(-k*.25,k),(k*.25,k),(k*.8,k*.6),(k,0)],['dark',mat,ring,mat,'dark'],'y',14,(False,False),at=p)
    def decal(s,kind,piece,c,n,up,w,h,mir=True,**k):
        s.D.append(dict(kind=kind,piece=piece,c=s.e(*c)-s.A[piece]/s.K,n=nrm(n),up=nrm(up),w=w/s.K,h=h/s.K,mir=mir,**k))
    def out(s,name,radius,height,mid):
        return dict(root=s.P[next(iter(s.P))],decals=s.D,name=name,radius=radius,height=height,mid=mid,scale=s.K,dirt_top=0)
