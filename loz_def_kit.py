"""Loz defense turrets: shared helpers (one family). Geometry in elmos.
Language: hex plinth with a dark skirt, insect claw feet, a ribbed abdomen column of overlapping hex carapace
segments, team-coloured carapace head, amber turret ring, weapon glow in the shot's colour."""
from bldkit import *
GREEN={'glowG':((.30,1,.18),.2,.12,1)}

def seg(r,y0,y1,mat='armor',lip='armor2',n=6,a0=0.,flare=.7):
    """one abdomen segment: hex prism that flares out at its upper lip like an overlapping carapace plate"""
    h=y1-y0
    return stack(ngon(n,r,a0),[(y0,flare),(y0+h*.15,flare*.85),(y1-h*.25,0),(y1-h*.08,0),(y1,flare*.9)],
                 lambda nn,p:'dark' if nn[1]<-.3 else(lip if nn[1]>.3 else(mat if p[1]<y1-h*.25 else lip)),'y',(False,True))

def column(rs,ys,mats=None,**k):
    """stacked abdomen: radii rs and break heights ys (len(ys)=len(rs)+1)"""
    return [seg(r,a,b,(mats[i] if mats else 'armor'),**k) for i,(r,a,b) in enumerate(zip(rs,ys,ys[1:]))]

def lens(z0,r,L,glow,mat='armor2',n=8):
    """emitter mouth along +z: collar, recessed glowing lens"""
    return lathe([(z0,r*.8),(z0+L*.2,r),(z0+L,r),(z0+L,r*.78),(z0+L-r*.5,r*.55)],[mat,mat,'metal',glow],'z',n,(False,True))

def coil(z0,z1,r,glow,n=8,k=3,mat='metal'):
    """tube with k glowing rings, along z"""
    out=[lathe([(z0,r),(z1,r)],[mat],'z',n,(False,False))]
    for i in range(k):
        z=z0+(z1-z0)*(i+.5)/k; out.append(lathe([(z-.35*r,r*1.35),(z+.35*r,r*1.35)],[glow],'z',n,(False,False)))
    return out

def spiderleg(hip,knee,foot,w=1.4,mat='armor2',top='team'):
    """thin insect leg towards +z, points (y,z): hip -> knee -> foot, with a knee joint and a foot claw"""
    H,K,F=[np.array((0,a,b),float) for a,b in(hip,knee,foot)]
    T=lambda n,p:top if n[1]>.35 else mat
    return [beam(H,K,w,w*1.3,T,taper=.85),beam(K+(0,.2,-.2),F+(0,1.2,0),w*.9,w*1.1,lambda n,p:'armor' if n[1]>.35 else mat,taper=.7),
            lathe([(-w*.6,w*.75),(w*.6,w*.75)],['dark'],'x',8).xf(t=K),
            block(-w*.5,w*.5,0,1.6,F[2]-w*.7,F[2]+w*.7,lambda n,p:'dark' if n[1]<.5 else 'armor2',w*.2)]

def _sxf(part,k):
    """non-uniform scale of a Part: points by k, smooth normals by the inverse transpose"""
    k=np.asarray(k,float); g=float(np.prod(k))**(1/3)
    F=[]
    for f in part.faces:
        cn=None if f.cn is None else np.array([nrm(c/k) for c in f.cn])
        F.append(Face(f.p*k,f.mat,cn,None if f.uvc is None else f.uvc*g,f.grp))
    return Part(F,part.ao,part.density)
def widen(pc,k,offsets=False):
    """scale a piece's geometry by k=(kx,ky,kz); with offsets=True also its children's offsets, recursively (whole subtree)"""
    k=np.asarray(k,float); memo={}
    def one(p,deep):
        p.items=[(memo.setdefault(id(a),_sxf(a,k)),[tuple(np.array(o,float)*k) for o in at]) for a,at in p.items]
        if deep:
            for c in p.children: c.off=tuple(np.array(c.off,float)*k); one(c,True)
    one(pc,offsets)
