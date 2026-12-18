"""The Celestial Maiden's flight recorder: an armoured data core that survived re-entry, half-buried at a crash site for years.
Front half still wrapped in its charred ablative shell (part of it burnt away), heat-shield end driven into the ground;
the rear half shows the ship's white armour and dark red livery, a recovery band, a faintly glowing status window and the brass data port.
Single piece 'base', map feature: no team colour. Built in a local frame (z = capsule axis) and then tilted and sunk."""
from kit import *
from maiden import PAINT as MP
from scipy.spatial import ConvexHull
S=.72
PAINT=dict(MP,armor2=((.125,.118,.112),.3,0,0),char=((.055,.05,.047),.08,0,0),glowA=((.35,.85,1.),.2,0,.5),rubber=((.25,.225,.19),.05,0,0))   # 'rubber' = the earth berm: the one material ground dirt leaves alone
TILT,ROLL,YAW,LIFT=-22,-8,0,6.
R=rot('y',YAW)@rot('x',TILT)@rot('z',ROLL); T=np.array([0,LIFT,0.])
RC=17.                 # core radius (vertices), 12 sides, flat on top
def P(r,a,z): a=np.radians(a); return np.array([np.cos(a)*r,np.sin(a)*r,z])
def Fc(p,mat,d):
    p=np.array(p,float)
    if pnormal(p)@np.asarray(d,float)<0: p=p[::-1]
    return Face(p,mat)
def tang(a): a=np.radians(a); return np.array([-np.sin(a),np.cos(a),0])
def shell(ang,z0,z1,ri,ro,mat,side,start=True):
    """curved plates round the axis: facet i spans ang[i]..ang[i+1], from z0 to z1[i] (stepped, torn ends)"""
    F=[]; m=len(ang)-1
    for i in range(m):
        a,b,e=ang[i],ang[i+1],z1[i]; mid=P(1,(a+b)/2,0)
        F.append(Fc([P(ro,a,z0),P(ro,b,z0),P(ro,b,e),P(ro,a,e)],mat,mid))
        F.append(Fc([P(ro,a,e),P(ro,b,e),P(ri,b,e),P(ri,a,e)],side,(0,0,1)))
        if start: F.append(Fc([P(ro,a,z0),P(ro,b,z0),P(ri,b,z0),P(ri,a,z0)],side,(0,0,-1)))
    for k in range(m+1):
        if k==0: lo,hi,d=z0,z1[0],-tang(ang[0])
        elif k==m: lo,hi,d=z0,z1[-1],tang(ang[-1])
        else:
            if abs(z1[k-1]-z1[k])<1e-6: continue
            lo,hi=min(z1[k-1],z1[k]),max(z1[k-1],z1[k]); d=tang(ang[k]) if z1[k-1]>z1[k] else -tang(ang[k])
        F.append(Fc([P(ri,ang[k],lo),P(ro,ang[k],lo),P(ro,ang[k],hi),P(ri,ang[k],hi)],side,d))
    return Part(F)
def tube(prof,mats,n=12,caps=(False,False)): return lathe(prof,mats,'z',n,caps,smooth=False)

def parts():
    L=[]
    # heat shield: blunt charred dish at the front (it is the end that hit the ground)
    L.append(tube([(-47,0),(-46.6,6),(-45.2,13),(-43,18.6),(-40.5,20.6),(-38.5,20.6),(-37.6,19.4),(-37.6,16.6)],['char','char','char','dark','dark','dark','guts']))
    # core: slate under the shell, white armour behind, raised livery belt, cradle seat, recovery band, end cap with the data port
    prof=[(-37.6,RC),(-12,RC),(-12,RC),(8,RC),(8.4,RC+.9),(14.6,RC+.9),(15,RC),(34,RC),(34.3,RC+.8),(36.9,RC+.8),(37.2,RC),(38.4,RC),(40.2,15.4),(40.2,10.6),(41.8,10.6),(41.8,7.4),(40.8,7.4),(40.8,0)]
    mats=['armor2','armor2','armor','livery','livery','livery','armor','HZ','HZ','HZ','armor2','armor2','armor2','brass','brass','brass','dark']
    core=tube(prof,mats)
    for f in core.faces:
        if f.mat=='HZ':
            a=np.degrees(np.arctan2(f.p[:,1].mean(),f.p[:,0].mean()))%360
            f.mat='amber' if int(a//30)%2==0 else 'dark'
    L.append(core)
    # data port: brass pins in the dark socket
    pin=tube([(40.8,1.),(42.2,1.),(42.2,0)],['brass','brass'],6)
    for a in (90,210,330): L.append(pin.xf(None,P(4.4,a,0)))
    # ablative shell, 24 facets: torn back raggedly, burnt right away on the upper left flank
    rng=np.random.RandomState(7); ang=list(np.arange(0,361,15.))
    z1=[]
    for i in range(24):
        a=ang[i]+7.5; e=-6+rng.uniform(-4,5)
        if 95<a<175: e=-26+rng.uniform(-3,4)          # burnt through
        if 20<a<60: e=4+rng.uniform(0,5)              # tongue that held on
        z1.append(e)
    L.append(shell(ang,-37.6,z1,16.45,19.9,'armor2','guts',start=False))
    # a loose patch of shell still stuck on the white armour, behind the burn
    L.append(shell([255,270,285,300],-4,[5,9,4],16.45,19.4,'armor2','guts'))
    # cradle saddle wrapped over the top, and its mount block
    L.append(shell([-15,15,45,75,105,135,165,195],16.8,[22.2]*7,16.45,20.2,'armor2','armor2'))
    for a in (-15,195): L.append(block(-1.6,1.6,14,21,16.4,22.6,'armor2',.6).xf(rot('z',a-90)))
    mb=block(-3.6,3.6,19.6,24,16,23,'armor2',.8).xf(rot('z',-40))      # mount on the upper right
    L.append(mb)
    # torn strut: what is left of the arm that held the recorder in the ship
    o=P(22.6,50,19.5); d=nrm(P(1,50,0)*1.+np.array([0,0,-.35])); e=o+d*13
    L.append(beam(o,e,4.2,3.4,'armor2',up=(0,0,1),taper=.82))
    s_=nrm(np.cross((0,0,1),d)); u_=np.cross(d,s_)
    for sx,sy,l,bend in ((.9,.7,3.8,.5),(-1.,.5,1.8,-.3),(.2,-.9,2.7,.2)):      # ragged torn end: uneven, bent shards
        b0=e+s_*sx+u_*sy; L.append(beam(b0-d*.6,b0+d*l+s_*bend*l+u_*.25*l,1.6,1.0,'metal',up=(0,0,1),taper=.35))
    # second arm sheared off flush: a short stub with bright metal at the cut
    o2=P(19.6,155,19.5); d2=P(1,155,0)
    L.append(beam(o2,o2+d2*3.2,3.6,3.4,'armor2',up=(0,0,1)))
    L.append(beam(o2+d2*3.2,o2+d2*3.7,3.,2.8,'metal',up=(0,0,1)))
    # status window on the top facet, just behind the livery belt: frame bars round a recessed, faintly lit pane
    y=RC*np.cos(np.radians(15))
    for x0,x1,z0,z1_ in ((-5,-3.4,24.4,31.6),(3.4,5,24.4,31.6),(-3.4,3.4,24.4,26),(-3.4,3.4,30,31.6)):
        L.append(block(x0,x1,y-.4,y+1.5,z0,z1_,'armor2',.35))
    L.append(box(-3.4,3.4,y-.4,y+.7,26,30,'glowA',skip=('-y',)))
    # rivet heads round the data port end
    return L

def soil(L):
    """low berm of earth round where the capsule goes into the ground, heaped up on the impact side"""
    pts=[]
    for f in [f for p in L for f in p.faces]:
        q=f.p@R.T+T; n=len(q)
        for i in range(n):
            a,b=q[i],q[(i+1)%n]
            if (a[1]>0)!=(b[1]>0): t=a[1]/(a[1]-b[1]); pts.append((a+(b-a)*t)[[0,2]])
    pts=np.array(pts); h=pts[ConvexHull(pts).vertices]; c=h.mean(0)
    # resample the hull outline evenly by angle
    ang=np.linspace(0,2*np.pi,28,endpoint=False); ring=[]
    for t in ang:
        d=np.array([np.cos(t),np.sin(t)]); best=0
        for i in range(len(h)):
            a,b=h[i]-c,h[(i+1)%len(h)]-c; M=np.array([d,a-b]).T
            if abs(np.linalg.det(M))<1e-9: continue
            s,u=np.linalg.solve(M,a)
            if s>0 and 0<=u<=1: best=max(best,s)
        ring.append((t,best))
    rng=np.random.RandomState(3); j=rng.uniform(-1,1,len(ring))
    def R2(k,top):
        o=[]
        for (t,r),jj in zip(ring,j):
            d=np.array([np.cos(t),np.sin(t)]); imp=max(0,-d[1])        # -z side: plough heap
            rr=r+k*(1+.9*imp)+jj*.8*(k>0); y=top*(1+.8*imp)+jj*.35*(top>0)
            o.append((c[0]+d[0]*rr,y,c[1]+d[1]*rr))
        return np.array(o)
    return loft([R2(5.5,-.8),R2(2.8,1.1),R2(.8,2.3),R2(-2.5,.6)],'rubber',caps=(False,False))

def build():
    b=Piece('base',(0,0,0)); L=parts()
    for p in L: b.add(p.xf(R,T))
    # b.add(soil(L))   # earth berm: left out, it shows as a halo on ground of another colour
    D=[]
    def d(kind,c,n,up,w,h,**k): D.append(dict(kind=kind,piece='base',c=R@np.array(c,float)+T,n=nrm(R@np.array(n,float)),up=nrm(R@np.array(up,float)),w=w,h=h,mir=False,**k))
    y=RC*np.cos(np.radians(15)); F=(0,0,1)
    d('text',(0,y,1.5),(0,1,0),F,11,5.5,text='FDR')
    n60=P(1,60,0); n120=P(1,120,0)
    d('hazard',P(y,120,0),n120,F,5,9); d('hazard',P(y,60,28),n60,F,5,6)
    d('text',P(y,30,27),P(1,30,0),F,8,4.2,text='07')
    d('vent',P(y,0,28),(1,0,0),F,4,6)
    return dict(root=b,decals=D,name='maiden_recorder',radius=38.,height=27.5,mid=(0,13.75,0),scale=S,dirt_top=20,palette=PAINT)

# Scorch: make.py paints without char. When make.py imports this module, wrap its paint() so the capsule is burnt like the wreck pieces,
# the livery, brass and recovery band a little less, and the status window not at all (char kills every light).
CHAR={'glowA':0.,'brass':.65,'amber':.6,'livery':.4,'armor':.5,'rubber':0.}; CHAR0=.95
def _wrap():
    import __main__,paint as _p
    if getattr(__main__,'paint',None) is not _p.paint: return
    orig=_p.paint
    def wpaint(L,S,decals,ao,**k):
        k.pop('char',None); out=[np.array(x) for x in orig(L,S,decals,ao,char=CHAR0,**k)]
        for ch in sorted(set(CHAR.values())):
            sub=[i for i in L if CHAR.get(i.mat)==ch]
            if not sub: continue
            o2=orig(sub,S,decals,ao,char=ch,**k)
            for i in sub:
                r=np.s_[i.y:i.y+i.h,i.x:i.x+i.w]
                for a,b in zip(out,o2): a[r]=b[r]
        return tuple(out)
    __main__.paint=wpaint
_wrap()

if __name__=='__main__':
    u=build(); V_=np.concatenate([f.p for p,at in u['root'].items for f in p.faces]); print('design bounds',V_.min(0).round(1),V_.max(0).round(1)); print('elmos',(V_.min(0)*S).round(1),(V_.max(0)*S).round(1))
