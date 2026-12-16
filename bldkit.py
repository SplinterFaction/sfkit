"""Buildings: shared helpers. Geometry in ELMOS, finish(base,D,SC) scales at the end (see shipkit).
Fed = nests: round plinths, feathered wing plates rising like petals. Loz = hives: hexagons, carapace domes, ribs, claw feet."""
from shipkit import *
Y=lambda a:rot('y',a)
def around(n,part,a0=0.):
    """the part, modelled towards +z, repeated n times round the y axis"""
    return [part.xf(Y(a0+360*k/n)) for k in range(n)]
def ngon(n,r,a0=0.,sx=1.,sz=1.): return [(np.sin(np.radians(a0+360*k/n))*r*sx,np.cos(np.radians(a0+360*k/n))*r*sz) for k in range(n)]
def hexa(r,flat=True): return ngon(6,r,0 if not flat else 30)
def plinth(poly,h,top='armor',side='armor2',c=.8,foot=1.2,y0=0.):
    """foundation slab: skirt widening to the ground, chamfered deck"""
    return stack(ccw(poly),[(y0,-foot),(y0+h*.35,-foot*.3),(y0+h*.4,0),(y0+h-c,0),(y0+h,c)],lambda n,p:m_(top,n,p) if n[1]>.8 else(m_(side,n,p) if p[1]>y0+h*.37 else 'dark'),'y',(False,True))
def notched(n,r,r2,w,a0=0.):
    """round plinth plan with n notches: n lobes of half angle w degrees at radius r, gaps at r2"""
    P=[]
    for k in range(n):
        a=a0+360*k/n
        for d,q in((-w-6,r2),(-w,r),(0,r*1.03),(w,r),(w+6,r2)): t=np.radians(a+d); P.append((np.sin(t)*q,np.cos(t)*q))
    return P
def blade(path,widths,t,out='team',inn='armor2',edge='armor',c=.3,caps=(True,True)):
    """curved plate that stands in the z-y plane: path [(z,y)], half widths along x, thickness t (number or list). 'out' is the side that looks up or away from the axis"""
    p=np.array(path,float); n=len(p); T=np.broadcast_to(t,(n,)).astype(float); R=[]
    for i in range(n):
        d=nrm(p[min(i+1,n-1)]-p[max(i-1,0)]); q=np.array([-d[1],d[0]]); w=widths[i]; h=T[i]/2; k=min(c,w*.5)
        s=[(-w,-h*.4),(-w+k,-h),(w-k,-h),(w,-h*.4),(w,h*.4),(w-k,h),(-w+k,h),(-w,h*.4)]
        R.append([(a,p[i][1]+q[1]*b,p[i][0]+q[0]*b) for a,b in s])
    L=loft(R,'armor',caps)
    mid=[np.mean(r,0) for r in R]
    q0=sum(nrm(b-c)@np.array([.8,-1.]) for b,c in zip(p[1:],p)); g=-1 if q0<0 else 1                # which side looks outwards/upwards
    for f in L.faces:                                                                 # outside / inside / edges by the side of the path they lie on
        ce=f.p.mean(0); i=int(np.argmin([np.linalg.norm(ce-m*[0,1,1]) for m in mid])); d=nrm(p[min(i+1,n-1)]-p[max(i-1,0)]); q=np.array([0,d[0],-d[1]]); k=f.n@q*g
        f.mat=m_(out,f.n,ce) if k>.75 else(m_(inn,f.n,ce) if k<-.75 else edge)
    return L
def pipe(pts,r,mat='metal',n=8,caps=(False,False),rings=None):
    """tube through 3d points, mitred; rings=material puts a collar at every bend"""
    P=[np.array(x,float) for x in pts]; D=[nrm(b-a) for a,b in zip(P,P[1:])]; out=[]
    u=nrm(np.cross(D[0],[0,1,0] if abs(D[0][1])<.9 else [1,0,0])); R=[]
    for i,x in enumerate(P):
        d=D[0] if i==0 else D[-1] if i==len(D) else nrm(D[i-1]+D[i]); dd=D[min(i,len(D)-1)] if i==0 else D[i-1]
        u=nrm(u-dd*(u@dd)); v=np.cross(dd,u)
        ring=[]
        for k in range(n):
            a=2*np.pi*(k+.5)/n; q=u*np.cos(a)*r+v*np.sin(a)*r; q=q-dd*((q@d)/(dd@d)); ring.append(x+q)
        R.append(ring)
        if rings and 0<i<len(P)-1: out.append(lathe([(-r*.5,r*1.3),(r*.5,r*1.3)],[rings],'z',n).xf(_look(d),x))
    out.insert(0,loft(R,mat,caps)); return out
def _look(d):
    d=nrm(d); s=nrm(np.cross([0,1,0] if abs(d[1])<.95 else [1,0,0],d)); return np.stack([s,np.cross(d,s),d],1)
def dome(r,h,n=10,y=0.,mat=('armor','armor','team'),steps=3,rim='armor2',phase=.5):
    """carapace dome on a rim"""
    pr=[(y-.01,r*1.06),(y+h*.12,r*1.06),(y+h*.14,r)]; m=[rim,rim]
    for k in range(1,steps+1): a=np.pi/2*k/(steps+.35); pr.append((y+h*.14+h*.86*np.sin(a)/np.sin(np.pi/2*steps/(steps+.35)),r*np.cos(a))); m.append(mat[min(k-1,len(mat)-1)])
    return lathe(pr,m,n=n,caps=(False,True),phase=phase,smooth=False)
def tank(r,h,y=0.,mat='armor',band='amber',n=12,cap='armor2',glow=None):
    """upright pressure tank with rounded ends, a band and an optional light ring"""
    pr=[(y,r*.8),(y+h*.04,r),(y+h*.42,r),(y+h*.42,r*1.05),(y+h*.5,r*1.05),(y+h*.5,r),(y+h*.86,r),(y+h*.96,r*.78),(y+h,r*.42)]; m=['dark',mat,band,band,band,mat,cap,cap]
    if glow: m[2:5]=[glow]*3
    return lathe(pr,m,n=n,caps=(False,True))
def core(r,h,y,glow,n=10,cage='dark',bars=0,pinch=.8):
    """glowing energy column, pinched in the middle; bars = number of cage bars"""
    out=[lathe([(y,r),(y+h*.3,r*(pinch+1)/2),(y+h*.5,r*pinch),(y+h*.7,r*(pinch+1)/2),(y+h,r)],[glow]*4,n=n,caps=(False,False))]
    if bars: out+=around(bars,block(-r*.11,r*.11,y,y+h,r*1.03,r*1.2,cage,r*.04,'y'))
    return out
def collar(r0,r1,y0,y1,mat='armor2',n=12,c=.4,phase=.5,top=None):
    """flat ring (washer) with a hole, for spinning rings: origin on the axis"""
    return lathe([(y0,r0),(y0,r1-c),(y0+c,r1),(y1-c,r1),(y1,r1-c),(y1,r0),(y0,r0)],['dark',mat,mat,mat,top or mat,'dark'],n=n,caps=(False,False),phase=phase,smooth=False)
def claw(r0,r1,h,w,mat='armor',top='team',foot='dark'):
    """insect leg holding the ground, towards +z: from the body at (r0,h) over a knee down to r1"""
    k=(r0+(r1-r0)*.55,h*1.12)
    return [blade([(r0,h*.8),k],[w*.5,w*.46],h*.3,top,'dark','armor2',w*.12),blade([(k[0]-.1,k[1]+h*.02),(r1,h*.16)],[w*.44,w*.3],h*.26,mat,'dark','armor2',w*.12),block(-w*.42,w*.42,0,h*.24,r1-w*.42,r1+w*.42,lambda n,p:foot if n[1]<.5 else 'armor2',w*.12)]
def beacon(x,y,z,h,r=.25,lamp='glowR'): return mast(x,y,z,h,(),r,lamp)
def stairs(w,h,d,mat='metal',n=5): return [box(-w/2,w/2,0,h*(k+1)/n,d*(n-k-1)/n,d*(n-k)/n,mat,('-y','-z')) for k in range(n)]
