"""Scorpion, Loz Alliance tier 1 artillery / flak tank. Piece names and tree match ref/lozscorpion.s3o (script Scripts/lozscorpion.bos).
From above: two curved pincers reaching forward either side, an oval segmented body, and the gun as a raised tail
that curls up behind the turret and points forward over the back. One gun, orange shells."""
from kit import *
K=.27                                     # design units -> elmos
E=lambda *a: tuple(x/K for x in a)        # original elmo offsets -> design units
def ccw(p):
    p=[tuple(map(float,x)) for x in p]
    return p if area2(np.array(p))>0 else p[::-1]
def oval(cx,cz,a,b,n=12,ph=0.):
    return [(cx+a*np.sin(2*np.pi*(k+ph)/n),cz+b*np.cos(2*np.pi*(k+ph)/n)) for k in range(n)]
def seg(a,b,w,h,mat,up=(0,1,0),c=.25,taper=1.):
    """chamfered eight-sided bar from a to b, w wide, h high"""
    a,b=np.array(a,float),np.array(b,float); d=nrm(b-a); s=nrm(np.cross(up,d)); u=np.cross(d,s)
    o=[(-1+c,-1),(1-c,-1),(1,-1+c),(1,1-c),(1-c,1),(-1+c,1),(-1,1-c),(-1,-1+c)]
    r=lambda p,k:np.array([p+s*x*w/2*k+u*y*h/2*k for x,y in o])
    return loft([r(a,1),r(b,taper)],mat)
def drum(r,w,n,X):
    c=lathe([(-w,r*.45),(-w,r*.72),(-w+.8,r*.9),(w-.8,r*.9),(w,r*.72),(w,r*.45)],['metal','dark','rubber','dark','metal'],'x',14,(False,False))
    hub=lathe([(w-1.4,r*.45),(w-1.4,r*.22),(w+.6,r*.17)],['dark','metal'],'x',8,(False,True))
    c=c+hub+hub.xf(rot('y',180)); c.ao=False
    l=[]
    for s in(0,1):
        for k in range(n):
            a=(k+.5*s)/n*360; h=np.pi*r*.38/n; sk=1.6*r/11
            x0,x1=(.3,w-.3) if s else(-w+.3,-.3); z0,z1=(sk,-sk) if s else(-sk,sk)
            A=[(x0,r*.86,z0-h),(x1,r*.86,z1-h),(x1,r*.86,z1+h),(x0,r*.86,z0+h)]; B=[(x0+.4,r,z0-h*.7),(x1-.4,r,z1-h*.7),(x1-.4,r,z1+h*.7),(x0+.4,r,z0+h*.7)]
            p=loft([A,B],'lug',(False,True)).xf(rot('x',a)); p.ao=False; l.append(p)
    return [c]+l,([(-X,0,0),(X,0,0)] if X else None)
def build():
    base=Piece('base',(0,0,0)); D=[]
    TP=E(0,6.96,-.48)                     # turret pivot
    # ---------------- head: narrow chin keel between the front wheels, a carapace plate over them
    base.add(stack([(-6,44),(6,44),(7,40),(7,18),(-7,18),(-7,40)],[(3,.8),(4.2,0),(12.5,0),(13.5,.6)],
                   lambda n,c:'dark' if n[1]<-.3 else 'armor2','y',(True,False)))
    HD=ccw([(0,45.5),(6,44.5),(11.5,40),(14.5,32),(15.5,22),(13,17),(-13,17),(-15.5,22),(-14.5,32),(-11.5,40),(-6,44.5)])
    def hdm(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.3 and n[2]>.35: return 'team'
        if n[1]>.3: return 'armor'
        return 'armor2'
    base.add(stack(HD,[(12.6,.8),(13.6,0),(16,0),(19,[3,2.6,2,1.6,1.2,0,1.2,1.6,2,2.6,3])],hdm,'y'))
    base.both(block(3,7.6,14.6,15.8,44.6,45.6,'glow',.3,'x'))                    # nose lamps
    base.add(slabon([(-1.5,19,40),(1.5,19,40),(1.5,19,21),(-1.5,19,21)],.8,.4,'dark'))
    base.both(slabon([(2.6,19,38.5),(6.5,19,38.5),(10.5,19,25),(10.5,19,21.5),(2.6,19,21.5)],.9,.45,'team','armor2'))
    # ---------------- thorax under the turret: wide oval, ribbed rim round the turret ring
    TH=oval(0,1.5,21.5,17.5,16)
    def thm(n,c):
        if n[1]<-.3: return 'dark'
        if abs(n[1])<.3: return 'armor2'
        return 'armor'
    base.add(stack(TH,[(6.5,2.5),(8.5,0),(18.5,0),(23,3.5)],thm,'y'))
    base.add(lathe([(22.4,15.2),(24,15.2),(24.4,14.4)],['dark','amber'],n=24,caps=(False,True)).xf(t=(0,0,TP[2])))
    # ---------------- abdomen: three overlapping arched segments over the big rear wheel, rising to the tail
    WR,WZ=13.6,E(0,0,-8.25)[2]
    wtop=lambda z0,z1:max(WR+np.sqrt(max(0,WR*WR-(z-WZ)**2)) for z in np.linspace(z1,z0,40))
    AB=((-15.5,-23.5,17),(-22.5,-31,15.5),(-30,-37.5,14),(-36.5,-43.5,12))
    for i,(z0,z1,w) in enumerate(AB):
        inn=wtop(z0,z1)+.9; yt=inn+3.4
        def ring(w,yt,inn):
            return ccw([(-10.4,inn),(10.4,inn),(w,inn-1.8),(w+.4,yt-3.6),(w-3,yt-.6),(w-6.5,yt),(-(w-6.5),yt),(-(w-3),yt-.6),(-(w+.4),yt-3.6),(-w,inn-1.8)])
        def am(n,c):
            if n[1]<-.3: return 'dark'
            if n[1]>.6: return 'team' if i%2==0 else 'armor'
            if n[1]>.3: return 'armor'
            return 'armor2'
        R0=ring(w,yt,inn); R1=ring(w-2.2,yt-1.2,inn)
        sc=lambda R,z,yo=0:[(x,y+yo,z) for x,y in R]
        base.add(loft([sc(R0,z0,-.9),sc(R0,z0-1.2),sc(R1,z1+.6),sc(R1,z1,-.7)],am))
        if i==2: AT=yt
    base.both(block(3.5,7.5,yt-4.4,yt-3.2,-44.1,-43.1,'heat',.3,'z'))                    # tail lamps
    base.add(slabon([(-5,8,-42.5),(5,8,-42.5),(5,13,-42.5),(-5,13,-42.5)],.6,.3,'heatgrille','armor2'))  if False else None
    # ---------------- pincers: arm out of the thorax side, curving forward into an open claw
    # (convex segments: the painter only plates convex faces cleanly)
    SEGS=[([(15,4),(17,-7),(24.5,-4.5),(28.5,1.5),(22,9),(16.5,10)],7,14.2,'armor'),                       # upper arm
          ([(30,3.5),(34,13),(34.5,25),(30.5,30.5),(23,29.5),(19.5,22),(19.5,15),(23.5,10.5)],6.5,15.6,'team'),   # hand
          ([(34,27),(32.8,34.6),(26.6,34.6),(26.6,31.3)],7,14.6,'team'),                                      # fixed finger
          ([(26.5,36),(32.3,36),(28.5,42.5),(23,46.5),(24.5,41)],7.4,14,'team'),                              # its tip
          ([(21.5,31),(25.6,31.6),(25.2,34),(20.5,38.5),(17,40.5),(18.5,34.5)],7.4,13.6,'team')]              # moving finger
    def pm(top):
        def f(n,c):
            if n[1]<-.3: return 'dark'
            if n[1]>.3: return top
            return 'armor2'
        return f
    for poly,y0,y1,top in SEGS:
        p=np.array(ccw(poly)); cr=[(lambda u,v:u[0]*v[1]-u[1]*v[0])(p[i]-p[i-1],p[(i+1)%len(p)]-p[i]) for i in range(len(p))]
        assert min(cr)>-1e-6, (poly,cr)
        base.both(stack(p,[(y0,1.),(y0+1.3,0),(y1-2.8,0),(y1,1.3)],pm(top),'y'))
    # layered armour on the hand and the arm
    base.both(slabon([(27,15.6,14),(31.2,15.6,14),(31.4,15.6,23.5),(27,15.6,23.5)][::-1],1.,.5,'armor2'))
    q=inset(np.array(ccw(SEGS[0][0])),2.6); base.both(slabon([(x,14.2,z) for x,z in q],.9,.45,'armor2'))
    base.both(box(18.9,19.6,9.4,11.2,15,22,'glow',('+x','-y','-z','+z')))           # light on the inner jaw
    base.both(lathe([(15,4),(19,4),(19,3),(21,3)],['metal','amber','metal'],'x',10,(False,False)).xf(t=(0,11,2)))   # shoulder joint
    # ---------------- running gear
    small=drum(6.26,3.2,7,11.2); big=drum(13.6,9.2,12,0)
    for nm,off,dr in(('frontwheels',(0,1.69,10.27),small),('middlewheels',(0,1.69,6.83),small),('rearwheels',(0,3.67,-8.25),big)):
        w=base.child(nm,E(*off))
        for p in dr[0]: w.add(p,dr[1])
    base.child('dirt',E(0,0,-12))
    base.child('hjkhgjk',(0,0,0))
    # axles from the keel to the small wheels
    for z in(E(0,0,10.27)[2],E(0,0,6.83)[2]):
        base.add(lathe([(-8.2,2.2),(8.2,2.2)],'metal','x',8,(False,False)).xf(t=(0,6.26,z)))
    # ================= turret: low oval dome, a segmented tail curls up behind and holds the gun
    T=base.child('turret',TP)
    half=[(5,12.5),(10,8),(12.4,0),(11,-7.5),(6,-11.5)]; plan=half+[(-x,z) for x,z in half[::-1]]
    def tm(n,c):
        if n[1]<-.1: return 'dark'
        if .25<n[1]<.95 and abs(n[0])>.45: return 'team'
        return 'armor'
    T.add(stack(plan,[(-1.2,2),(.6,0),(3.6,0),(6.6,[3.2,3,2.6,2.2,2.6,3,3.2,3,2.6,2.6])],tm,caps=(False,True)))
    # cheeks of the yoke that carries the gun trunnion
    BP=E(0,3.7,-3)                        # barrel pivot relative to the turret
    cheek=stack([(-5.5,6),(-14.5,6),(-16.5,12),(-17.5,24.5),(-15,28),(-11.5,24.5),(-7.5,17),(-5.5,11)],[(3.7,.4),(4.3,0),(6.4,0),(7,.4)],
                lambda n,c:'team' if n[1]>.5 else ('armor' if n[0]>.5 else 'armor2'),'x')
    T.both(cheek)
    T.both(lathe([(6.4,2.4),(7.6,2.4),(8,1.8)],['amber','metal'],'x',10,(False,True)).xf(t=(0,BP[1],BP[2])))
    # tail: segments climbing from the dome's back, over the cheeks
    pts=[(0,5,-7),(0,9,-15.5),(0,15.5,-22),(0,22.5,-24),(0,28.5,-21),(0,30.5,-15.5)]
    ws=[10,9.4,8.8,8.2,7.6]
    for k,(a,b) in enumerate(zip(pts,pts[1:])):
        a=np.array(a); b=np.array(b); dd=b-a; a2=a+dd*.02; b2=b-dd*.02
        upv=np.cross(nrm(dd),(1,0,0))
        if k: T.add(lathe([(-ws[k]/2-.6,2.4),(ws[k]/2+.6,2.4)],'metal','x',8).xf(t=tuple(a)))
        T.add(seg(a2,b2,ws[k],6.6-k*.4,lambda n,c:'team' if (n@upv)<-.6 else ('armor2' if abs(n[0])>.6 else 'armor'),up=-upv,taper=.92))
    T.add(lathe([(12,1.4),(13.8,1.4),(14.2,1)],['metal','glow'],n=8,caps=(False,True)).xf(t=(7,0,-3)))     # sight
    # ---- gun: breech bulb (the venom gland), long barrel, finned muzzle
    B=T.child('barrel1',BP)
    B.add(lathe([(-5,1.5),(-4.4,3),(-1.5,3.6),(2.5,3.6),(3.5,3),(4,2.4)],['dark','armor2','glowO','armor2','metal'],'z',12,(True,False)))
    B.add(lathe([(4,2.4),(4,1.9),(24,1.7),(24,2.5),(26.5,2.5),(26.5,1.7),(28,1.7),(28,2.6),(31.5,2.3),(31.5,1.2),(30.4,1.0)],
                ['metal','metal','metal','armor2','metal','metal','metal','armor2','dark','glowO'],'z',10,(False,True)))
    sh=stack([(-2.9,-2.2),(2.9,-2.2),(3.4,0),(2.9,2.6),(-2.9,2.6),(-3.4,0)],[(3,.5),(4.4,0),(15,0),(17.5,.9)],lambda n,c:'team' if n[1]>.5 else 'armor','z')
    B.add(sh)
    B.child('firepoint1',(0,.2,32))
    # ================= decals
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    F,U=(0,0,1),(0,1,0)
    d('text','base',(0,AT-.6,-33.6),U,F,10,6,False,text='81')
    d('vent','turret',(0,6.6,3.5),U,F,7,4.5,False)
    yt=sum(TP)*0+1
    return dict(root=base,decals=D,name='lozscorpion',radius=15.043062210083008,height=12.,mid=(-0.0,3.764287233352661,0.0),scale=K,dirt_top=8)
