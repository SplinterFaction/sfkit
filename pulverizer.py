"""Pulverizer, Loz Alliance tier 2 anti-air support tank. Piece names and tree match ref/lozpulverizer.s3o.
A catamaran: two long pointed hulls over the side wheels, joined by a low bridge with a sensor array; open notch at the front centre.
Right hull: slim lightning cannon with red prongs. Left hull: fat drum-fed six-barrel flak gatling. Big centre wheel in a yoke at the back."""
from kit import *
SC=.6                                     # design units -> elmos
HX=31.5                                   # side wheel centre line
def ccw(p):
    p=[tuple(map(float,x)) for x in p]
    return p if area2(np.array(p))>0 else p[::-1]
def build():
    base=Piece('base',(0,0,0)); D=[]
    # ================= hulls: long, slim, pointed at the front
    def hs(z,*p): return [(x,y,z) for x,y in p]
    full=[(21,10),(36,10),(42,13.5),(42,17),(38.5,21),(22.5,21),(20,19),(20,11.5)]
    HS=[hs(-50,(22,11),(35,11),(40,14),(40,16.5),(36.5,19),(23.5,19),(21.5,17.5),(21.5,12)),hs(-45.5,*full),hs(26,*full),
        hs(44,(21,10),(34,10),(39,13.5),(39,17),(35.5,20.5),(22.5,20.5),(20,19),(20,11.5)),
        hs(54,(23,10),(29,10),(31.5,12.5),(31.5,14.5),(29.5,16),(24,16),(22.5,15),(22.5,11)),
        hs(59,(25.5,10.5),(27,10.5),(27.6,11.5),(27.6,12.5),(27,13),(25.7,13),(25.2,12.5),(25.2,11))]
    def hm(n,c):
        if n[1]<-.3: return 'dark'
        if .3<n[1]<.97 and n[2]>.25: return 'team'
        if n[1]>.3: return 'armor'
        return 'armor2'
    base.both(loft(HS,hm))
    # long team blade down the deck in front of each gun, dark spine strip on the inner edge
    base.both(slabon([(24,21,6),(36.5,21,6),(36.5,21,26),(33.5,21,36),(27.5,21,42),(24,21,38)][::-1],1.,.5,'team','armor2'))
    base.both(slabon([(24.5,21,-18),(37.5,21,-18),(37.5,21,-30),(24.5,21,-30)][::-1],1.1,.5,'grille','armor2'))
    base.both(box(21.8,23.2,21,22.4,-46,-18,'armor2',('-y',)))
    # inner faces of the notch: a light line along each hull, skirt plates on the outer flanks
    base.both(box(19.4,20.1,12.5,14,-2,40,'glow',('+x','-y','-z','+z')))
    for a,b in((-44,-30),(-27,-13),(6,22)):
        base.both(slabon([(42,13.7,b),(42,13.7,a),(42,16.8,a),(42,16.8,b)],1.1,.5,'armor2'))
    base.both(box(42,42.8,14.6,15.8,-10,3,'glow',('-x',)))
    # bow lamps, stern heat vents
    base.both(block(24,28.5,12.2,13.4,54,55.4,'glow',.3,'x'))
    base.both(block(25,32,12,13.4,-50.6,-49.4,'heat',.3,'z')); base.both(block(25,32,14.6,16,-50.6,-49.4,'heat',.3,'z'))
    # ================= bridge between the hulls, sensor array on top
    BR=[(-27,9.5),(-4,9.5),(-1.5,13),(-3,18.5),(-25,19.2),(-27.5,15.5)]
    base.add(stack(BR,[(-20.5,0),(20.5,0)],lambda n,c:'dark' if n[1]<-.3 else ('armor2' if n[2]>.5 or n[2]<-.5 else 'armor'),'x',(False,False)))
    base.add(slabon([(-14,18.6,-5),(14,18.6,-5),(14,19.1,-23),(-14,19.1,-23)][::-1],.8,.5,'team','armor2'))
    base.add(block(-2.4,2.4,18.5,21.6,-24.5,-6,'armor2',.6))
    base.add(slabon([(-11,13.4,-1.62),(11,13.4,-1.62),(11,18,-2.87),(-11,18,-2.87)],.7,.4,'armor2'))
    base.both(block(6,15,11,12.6,-2.6,-1.6,'glow',.3,'x'))
    # radar: short mast, tilted phased array plate facing forward
    base.add(lathe([(19,2.6),(21.5,2.6),(21.5,1.6),(22.8,1.6)],['metal','amber','metal'],n=12,caps=(False,True)).xf(t=(0,0,-15.5)))
    R=rot('x',-62); RO=np.array([0,24.4,-15.5])
    plate=block(-10.5,10.5,-4,4,-1,1,'armor2',.5,'z')
    face=slabon([(-9.2,-3,1),(9.2,-3,1),(9.2,2.6,1),(-9.2,2.6,1)],.5,.3,'grille','armor2')
    bar=box(-8.5,8.5,3.1,3.9,.2,1.2,'glow',('-z','-y'))
    for p in(plate,face,bar): base.add(p.xf(R,RO))
    base.both(block(10.5,12,-2.6,2.6,-1.4,1.4,'metal',.3).xf(R,RO))
    # ================= yoke carrying the big rear wheel
    YK=[(-21,10.5),(-36,12.5),(-42,13),(-42,17.4),(-36,18.6),(-21,19)]
    base.both(stack(YK,[(12.4,.4),(13,0),(16.6,0),(17.2,.4)],lambda n,c:'dark' if n[1]<-.3 else ('team' if n[1]>.5 else 'armor2'),'x'))
    base.both(lathe([(12.2,3.2),(17.8,3.2),(18.4,2.4)],['metal','amber'],'x',12,(False,True)).xf(t=(0,15,-38.5)))
    base.both(box(16.6,20.2,12,17,-35,-24,'armor2',('-x','+x')))
    # turret mounts: low ring for the lightning gun, raised barbette for the flak gun
    base.add(lathe([(20.6,8.2),(22.6,8.2),(23.4,7.2),(23.4,4.8)],['metal','amber','amber'],n=24,caps=(False,False)).xf(t=(29,0,-6.1)))
    bb=stack([(-9.5,-6),(-6,-10),(6,-10),(9.5,-6),(9.5,6),(6,10),(-6,10),(-9.5,6)],[(20.6,1),(21.4,0),(24.8,0),(26,1.2)],lambda n,c:'armor2' if abs(n[1])<.3 else 'armor','y',(False,True))
    base.add(bb.xf(t=(-29,0,-6.3)))
    base.add(lathe([(25.9,8.2),(26.6,8.2),(26.9,7.4)],['amber','amber'],n=24,caps=(False,False)).xf(t=(-29,0,-6.3)))
    # ================= running gear
    def drum(r,w,n,X):
        c=lathe([(-w,r*.45),(-w,r*.72),(-w+.8,r*.9),(w-.8,r*.9),(w,r*.72),(w,r*.45)],['metal','dark','rubber','dark','metal'],'x',16,(False,False))
        hub=lathe([(w-1.4,r*.45),(w-1.4,r*.2),(w+.6,r*.16)],['dark','metal'],'x',10,(False,True))
        c=c+hub+hub.xf(rot('y',180)); c.ao=False; L=[]
        for s in(0,1):
            for k in range(n):
                a=(k+.5*s)/n*360; h=np.pi*r*.36/n; sk=2.1*r/11
                x0,x1=(.35,w-.3) if s else(-w+.3,-.35); z0,z1=(sk,-sk) if s else(-sk,sk)
                A=[(x0,r*.86,z0-h),(x1,r*.86,z1-h),(x1,r*.86,z1+h),(x0,r*.86,z0+h)]; B=[(x0+.4,r,z0-h*.7),(x1-.4,r,z1-h*.7),(x1-.4,r,z1+h*.7),(x0+.4,r,z0+h*.7)]
                l=loft([A,B],'lug',(False,True)).xf(rot('x',a)); l.ao=False; L.append(l)
        return [c]+L,X
    small=drum(7.63,5,8,[(-HX,0,0),(HX,0,0)]); big=drum(15,10.6,14,None)
    for i,z in enumerate((46.2,31.27,16.47,-28.72)):
        w=base.child('wheels%d'%(i+1),(0,7.63,z))
        for p in small[0]: w.add(p,small[1])
    w=base.child('wheels5',(0,15,-38.53))
    for p in big[0]: w.add(p)
    # ================= lightning cannon (right hull): slim yoke, thin coil barrel, three red prongs
    LT=base.child('laserturret',(29,24,-6.1))
    LT.add(lathe([(0,7),(1.4,7),(2.4,5.8)],['dark','armor2'],n=16,caps=(False,True)))
    LT.both(stack([(-4.5,1.5),(4,1.5),(3,8),(1,12.5),(-3,12.5),(-4.5,8)],[(3,.4),(3.5,0),(5.1,0),(5.6,.4)],lambda n,c:'team' if n[0]>.5 and c[1]>3 else 'armor2','x'))
    LT.add(block(-3,3,1.8,4.4,-6,-3,'armor2',.5))
    LT.add(lathe([(2,.5),(13,.3),(13.4,.15)],['metal','dark'],n=4).xf(t=(-2,0,-5)))
    LB=LT.child('laserbarrel1',(0,10,0))
    LB.add(stack([(-2.9,-2.6),(2.9,-2.6),(2.9,1.6),(1.7,3.1),(-1.7,3.1),(-2.9,1.6)],[(-8,1),(-6.6,0),(4,0),(6.6,1)],lambda n,c:'team' if n[1]>.5 else 'armor','z'))
    LB.add(lathe([(6,1.9),(9,1.9),(9,2.6),(10.4,2.6),(10.4,1.7),(12,1.7),(12,2.6),(13.4,2.6),(13.4,1.7),(15,1.7),(15,2.6),(16.4,2.6),(16.4,1.5),(26,1.3),(26,1.9),(31,1.6),(31,.9)],
                 ['metal','metal','glowR','metal','metal','glowR','metal','metal','glowR','metal','metal','metal','dark','dark','glowR','glowR'],'z',10,(False,True)))
    LB.add(lathe([(30,0),(31.5,1.5),(34,1.9),(36.5,1.2),(37.6,0)],'glowR','z',10,(False,False)))
    for a in(0,120,240):
        pr=loft([[(x*s1,y*s2+o,z) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))] for z,o,s1,s2 in((19,2.6,1.,.9),(25,3.9,1.,1.),(33,4.1,.8,.8),(40,2.4,.35,.4))],
                lambda n,c:'team' if c[2]<25 else ('armor' if c[2]<32 else 'metal'))
        LB.add(pr.xf(rot('z',a)))
    LB.child('laserfirepoint1',(0,0,40.5))
    # ================= flak gun (left hull): fat drum-fed six-barrel gatling
    FT=base.child('flakturret',(-29,26.8,-6.3))
    fp=[(-6,-9),(6,-9),(8.8,-5),(8.8,4),(5,8.4),(-5,8.4),(-8.8,4),(-8.8,-5)]
    def fm(n,c):
        if n[1]<-.1: return 'dark'
        if .2<n[1]<.95 and (abs(n[0])>.45 or n[2]>.45): return 'team'
        if abs(n[1])<.2: return 'armor2'
        return 'armor'
    FT.add(stack(fp,[(0,.8),(1,0),(6,0),(8.6,[1.5,1.5,2.5,2,2,2,2.5,1.5])],fm,caps=(False,True)))
    FT.both(stack([(-9,6),(1,6),(5,9),(5,14),(1,16),(-6,16),(-9,13)],[(5.6,.4),(6.2,0),(8.2,0),(8.8,.4)],lambda n,c:'armor' if n[1]>.5 else 'armor2','x'))
    # ammo drum on the outboard side, chute up to the breech
    FT.add(lathe([(-9,2.6),(-9.4,4.4),(-9.4,5.6),(-17.4,5.6),(-17.4,4.4),(-17.8,2.6)],['metal','armor2','team','armor2','metal'],'x',16,(True,True)).xf(t=(0,7,-3.5)))
    for x in(-11.4,-15.4): FT.add(lathe([(x,5.6),(x,6.1),(x+.9,6.1),(x+.9,5.6)],['amber','amber','amber'],'x',16,(False,False)).xf(t=(0,7,-3.5)))
    FT.add(beam((-10.5,9.5,-3.5),(-8,12.5,-3.5),2.6,4.6,'metal',(0,0,1)))
    FB=FT.child('flakbarrel1',(0,11,-1))
    FB.add(stack([(-4.6,-4.4),(4.6,-4.4),(5.6,-2.6),(5.6,2.6),(4.4,4.6),(-4.4,4.6),(-5.6,2.6),(-5.6,-2.6)],[(-10,1.4),(-8.4,0),(5,0),(7.4,1.2)],lambda n,c:'team' if n[1]>.6 else 'armor2','z'))
    FB.add(lathe([(7,3.6),(8.5,4.4),(12,4.4),(12.6,3.6)],['armor','armor','armor2'],'z',12,(False,False)))
    tube=lathe([(7,.85),(31.4,.85),(32.8,.85),(32.8,.5)],['metal','glowO','dark'],'z',6,(False,True),smooth=True)
    FB.add(tube,[(np.cos(t)*2.7,np.sin(t)*2.7,0) for t in np.radians(np.arange(6)*60+30)])
    FB.add(lathe([(7,1.6),(30,1.6)],['dark'],'z',8,(False,False)))
    for z0,mm in((17,'armor2'),(25,'glowO')): FB.add(lathe([(z0,4),(z0+.4,4.4),(z0+2.2,4.4),(z0+2.6,4)],['metal',mm,'metal'],'z',14,(True,True)))
    FB.add(lathe([(29.4,4.1),(29.8,4.6),(30.8,4.6),(31.4,4.2),(31.4,3.4)],['metal','armor2','metal','dark'],'z',14,(True,False)))
    FB.child('flakfirepoint1',(0,0,34))
    # ================= painted details
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    F,U=(0,0,1),(0,1,0)
    d('text','base',(31,21,-39.5),U,F,9,7,False,text='27'); d('text','base',(-31,21,-39.5),U,F,9,7,False,text='27')
    d('vent','flakturret',(0,8.6,-4),U,F,6,4,False)
    d('hazard','base',(14.8,19,-30),U,F,3.6,10,True)
    return dict(root=base,decals=D,name='lozpulverizer',radius=37.49516296386719,height=26.,mid=(0,8.9,0),scale=SC,dirt_top=11)
