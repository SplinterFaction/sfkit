"""Flashpoint, Loz Alliance tier 1 heat-ray tank. Piece names and tree match ref/lozflashpoint.s3o.
An X-frame: a compact round core, four team arms reaching out to four big exposed wheels with real gaps between them,
and one big round heat-ray emitter dish on a yoke on top of the core."""
from kit import *
K=.28                                     # design units -> elmos
E=lambda *a: tuple(x/K for x in a)        # original elmo offsets -> design units
def build():
    base=Piece('base',(0,0,0)); D=[]
    R,WX,WW=11.39,33.,6.2                 # wheel radius, wheel centre x, half width
    ZF,ZR=E(0,0,9.62)[2],E(0,0,-9.9)[2]
    # ---------------- core: faceted round drum
    def cm(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.9: return 'armor'
        if n[1]>.3: return 'armor'
        return 'armor2'
    base.add(lathe([(6.5,10),(9.5,15.5),(12,18),(20,18),(23,15.5),(24.2,14)],['dark','armor2','armor2','armor','armor'],n=12,caps=(True,True),smooth=False))
    # turret ring
    base.add(lathe([(23.6,12.6),(25.3,12.6),(25.5,11.8)],['dark','amber'],n=24,caps=(False,True)))
    # ---------------- arms: four beams from the core to the wheel knuckles
    KX=24.4                               # knuckle centre x
    def arm(zc):
        sz=np.sign(zc); a=np.array([5.,sz*6.]); b=np.array([KX,zc-sz*1.])
        d=nrm(np.r_[b-a]); s=np.array([d[1],-d[0]])
        def sec(p,w,y0,yt):
            pr=[(-w,y0+1.6),(-w+1.6,y0),(w-1.6,y0),(w,y0+1.6),(w,yt-2.2),(w-2.4,yt),(-w+2.4,yt),(-w,yt-2.2)]
            return [(p[0]+s[0]*u,y,p[1]+s[1]*u) for u,y in pr]
        def am(n,c):
            if n[1]<-.3: return 'dark'
            if n[1]>.8: return 'team'
            if n[1]>.3: return 'armor'
            return 'armor2'
        return loft([sec(a,6,8,20.5),sec(a+(b-a)*.55,5,8.5,19.5),sec(b,4.4,9,17.5)],am)
    for zc in(ZF,ZR): base.both(arm(zc))
    # knuckles holding the wheels, fenders over the inboard top quarter of each wheel
    def fender(zc):
        sz=np.sign(zc); th=np.radians(np.linspace(78,204,9)) if sz>0 else np.radians(np.linspace(-24,102,9))
        o=[(zc+15.2*np.cos(t),R+15.2*np.sin(t)) for t in th]; i=[(zc+12.8*np.cos(t),R+12.8*np.sin(t)) for t in th[::-1]]
        def fm(n,c):
            if n[1]<-.3: return 'dark'
            if abs(n[0])>.8: return 'armor2'
            if n[1]>.75: return 'armor'
            return 'team' if n[2]*sz<0 else 'armor'
        return stack(o+i,[(KX-3.2,.6),(KX-2.6,0),(WX+WW+.4,0),(WX+WW+1.2,.7)],fm,'x')
    for zc in(ZF,ZR):
        base.both(block(KX-3.6,KX+2.2,3.5,19,zc-6,zc+6,lambda n,c:'dark' if n[1]<-.3 else 'armor2',1.4,'x'))
        base.both(fender(zc))
        base.both(lathe([(KX+2,3.6),(KX+2.6,3.6),(KX+2.6,2.6),(WX-WW,2.6)],['metal','amber','metal'],'x',10,(False,False)).xf(t=(0,R,zc)))
    # lamps in the front fenders, heat lamps in the rear ones
    # ---------------- nose: low glacis wedge between the front arms
    def sec(z,*h): r=[(x,y) for x,y in h]; return [(x,y,z) for x,y in r]+[(-x,y,z) for x,y in r[::-1]]
    def nm(n,c):
        if n[1]<-.3: return 'dark'
        if n[2]>.6: return 'armor2'
        if n[1]>.5 and n[2]>.2: return 'team'
        return 'armor'
    base.add(loft([sec(12,(7,7),(10,9),(10,18),(6,20.5)),sec(22,(6,8),(9,9.5),(9,13.5),(5,15.5)),sec(25.5,(4.5,9),(7,10),(7,12.5),(4,13.5))],nm))
    base.both(block(3.2,6.6,10.6,12.2,25,26.2,'glow',.3,'x'))
    # ---------------- tail: engine block between the rear arms
    def tm(n,c):
        if n[1]<-.3: return 'dark'
        if n[2]<-.8: return 'armor2'
        return 'armor'
    base.add(loft([sec(-12,(9,7),(11.5,9),(11.5,20),(8,22)),sec(-27,(8,7),(10.5,9),(10.5,19),(7.5,21))],tm,(False,True)))
    base.add(slabon([(-8.5,8.6,-27),(8.5,8.6,-27),(7,18,-27),(-7,18,-27)],1.,.5,'heatgrille','armor2'))
    base.both(slabon([(5.2,21.6,-15),(9.6,21.6,-15),(9.6,20.9,-25.5),(5.2,20.9,-25.5)],.9,.45,'grille','armor2'))
    base.both(block(8.5,11.2,12,13.4,-28.2,-26.8,'heat',.3,'x'))
    # flank light bars on the core, seen in the side gaps
    for a in(80,100): pass
    base.both(slabon([(17.7,13,-4),(17.7,13,4),(17.7,18.5,4),(17.7,18.5,-4)],.9,.45,'armor2'))
    base.both(box(18.5,19.1,14.6,16.9,-3,3,'glow',('-x',)))
    # ---------------- running gear: big lugged drums
    def drum(r,w,n,X):
        c=lathe([(-w,r*.45),(-w,r*.72),(-w+.8,r*.9),(w-.8,r*.9),(w,r*.72),(w,r*.45)],['metal','dark','rubber','dark','metal'],'x',16,(False,False))
        hub=lathe([(w-1.4,r*.45),(w-1.4,r*.22),(w+.6,r*.17)],['dark','metal'],'x',10,(False,True))
        c=c+hub+hub.xf(rot('y',180)); c.ao=False
        l=[]
        for s in(0,1):
            for k in range(n):
                a=(k+.5*s)/n*360; h=np.pi*r*.38/n; sk=1.6*r/11
                x0,x1=(.3,w-.3) if s else(-w+.3,-.3); z0,z1=(sk,-sk) if s else(-sk,sk)
                A=[(x0,r*.86,z0-h),(x1,r*.86,z1-h),(x1,r*.86,z1+h),(x0,r*.86,z0+h)]; B=[(x0+.4,r,z0-h*.7),(x1-.4,r,z1-h*.7),(x1-.4,r,z1+h*.7),(x0+.4,r,z0+h*.7)]
                p=loft([A,B],'lug',(False,True)).xf(rot('x',a)); p.ao=False; l.append(p)
        return [c]+l,[(-X,0,0),(X,0,0)]
    dr=drum(R,WW,9,WX)
    for nm_,off in(('frontwheels',(0,3.19,9.62)),('rearwheels',(0,3.19,-9.9))):
        w=base.child(nm_,E(*off))
        for p in dr[0]: w.add(p,dr[1])
    base.child('dirt',E(0,0,-12.96))
    # ================= turret: low drum, crossbar and two yoke cheeks holding the dish
    T=base.child('turret',E(.0,7.13,0)); BY=17.5      # barrel pivot height above the turret
    T.add(lathe([(0,11.4),(2.2,11.4),(3,10)],['dark','armor'],n=16,caps=(False,True),smooth=False))
    T.add(block(-17.4,17.4,.4,3.,-6.5,5.5,lambda n,c:'dark' if n[1]<-.3 else ('team' if n[1]>.5 else 'armor2'),.8,'x'))
    cheek=stack([(-6.5,.4),(5.5,.4),(5.5,BY+1),(2.4,BY+4.4),(-2.4,BY+4.4),(-6.5,BY-1)],[(14.3,.4),(14.9,0),(16.8,0),(17.4,.6)],
                lambda n,c:'team' if n[1]>.5 else ('armor' if abs(n[0])>.5 else 'armor2'),'x')
    T.both(cheek)
    T.both(lathe([(17.2,3.),(18.2,3.),(18.6,2.)],['amber','metal'],'x',12,(False,True)).xf(t=(0,BY,0)))
    # ================= barrel: the emitter dish, deep reflector, glowing core, focus spike on three vanes
    B=T.child('barrel1',(0,BY,0))
    def dm(n,c): return 'armor2'
    B.add(lathe([(-8,4.6),(-6.6,8.6),(-3,12.2),(1.6,13.2),(3.4,13.2),(3.4,11.6),(1.4,10.6),(-1.2,8),(-3.4,5)],
                ['armor2','armor','armor','team','armor2','glowO','dark','dark'],'z',20,(True,True),smooth=False))
    B.add(lathe([(-3.6,4.6),(-1,4.4),(1.6,3.2),(2.8,0)],'glowO','z',12,(False,False)))
    # trunnion pins
    B.both(lathe([(11.8,2.2),(14.4,2.2)],['metal'],'x',10,(False,True)))
    # power box behind the dish
    B.add(block(-4.5,4.5,-4.4,4.4,-11.6,-6.5,lambda n,c:'heatgrille' if n[2]<-.8 else 'armor2',1.,'z'))
    # focus spike and vanes
    B.add(lathe([(1.5,1.4),(10,1.1),(11.5,2.),(15,2.),(17.4,.9),(18.2,0)],['metal','metal','glowO','metal','glowO'],'z',8,(False,False)))
    for a in(90,210,330):
        R_=rot('z',a); B.add(beam((0,12.4,2.6),(0,1.6,12.2),1.4,1.1,'armor2').xf(R_))
    B.child('firepoint1',(0,0,20.5))
    # ================= decals
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    F,U=(0,0,1),(0,1,0)
    d('text','base',(0,21.8,-20.5),U,F,7,6,False,text='58')
    return dict(root=base,decals=D,name='lozflashpoint',radius=19.352861404418945,height=15.8,mid=(0,5.94774866104126,0),scale=K,dirt_top=14)
