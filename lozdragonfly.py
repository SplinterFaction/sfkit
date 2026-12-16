"""Dragonfly, Loz tier 1 air transport. A dragonfly in plan: big compound-eye head, short thick thorax over the cargo, a long
segmented tail, and four slim wings (a forward and a swept-back pair). The eyes are the front lift fans, the wings carry the side fans,
a pair of fans flank the tail. Six hooked legs under the thorax are the cargo clamps.
Modelled in elmos (lozairkit.scaled). Pieces: base > link, engine1..8, wingtipl, wingtipr"""
from lozairkit import *
K=.35
def build():
    base=Piece('base',(0,0,0)); D=[]; d=deco(D)
    def sec(z,*h): return [(x,y,z) for x,y in h]+[(-x,y,z) for x,y in h[::-1]]
    def hm(n,c):
        if n[1]<-.3: return 'armor2'
        if abs(n[0])>.7 or abs(n[2])>.8: return 'armor2'
        return 'armor'
    # ---------------- thorax: a deep short block over the cargo
    base.add(loft([sec(-4.6,(1.1,3.7),(1.9,4.3),(1.9,5.7),(1.1,6.2)),sec(-2.8,(1.9,3.0),(2.9,3.9),(2.9,6.0),(1.5,6.9)),
                   sec(5.2,(1.9,3.0),(2.9,3.9),(2.9,6.0),(1.5,6.9)),sec(7.6,(1.3,3.5),(2.2,4.1),(2.2,5.7),(1.2,6.4))],hm))
    t=lambda x,z:np.array([x,6.9 if -2.8<=z<=5.2 else 6.9-(z-5.2)/2.4*.5,z])
    base.both(slabon([t(.35,5.0),t(1.45,5.0),t(1.45,-2.4),t(.35,-2.4)],.3,.15,'team','armor2'))
    base.add(box(-.25,.25,6.85,7.05,-2.6,5.6,'line',('-y',)))
    # wing roots: a dark ridge each side where the wings sit
    base.both(block(2.6,3.4,3.7,5.0,-2.6,7.0,'armor2',.25))
    # ---------------- head: narrow neck, two big compound-eye domes over the front fans, mandibles
    base.add(loft([sec(7.4,(1.1,3.9),(1.6,4.4),(1.6,5.6),(1.0,6.1)),sec(12,(1.2,3.6),(1.7,4.2),(1.7,5.6),(1.0,6.2)),
                   sec(15.4,(.8,3.8),(1.1,4.3),(1.1,5.2),(.6,5.6))],hm))
    base.both(beam((.6,4.0,15.0),(1.0,3.7,17.0),.6,.5,'armor2',taper=.4))
    base.both(block(.25,1.0,4.6,5.0,14.6,15.5,'glow',.12,'z'))
    FR,FH=1.65,1.9                                       # front/rear fan: radius, height
    fF=fan(FR,FH,7,team=True,grille=False); eye=lathe([(0,2.05),(.7,2.0),(1.35,1.6),(1.85,.9),(2.05,0)],['glowB','glowB','glowB','glowB'],'y',14,(False,False))
    cuff=lathe([(-.15,2.1),(.25,2.2),(.25,1.9)],['armor2','amber'],'y',16,(False,True))
    for x in(2.6,-2.6):
        addall(base,fF,[(x,2.6,9.6)]); base.add(eye,[(x,FH+2.7,9.6)]); base.add(cuff,[(x,FH+2.55,9.6)])
    # ---------------- tail: six tapering segments with gaps, a fork at the end
    for i in range(6):
        z1=-4.4-i*2.2; z0=z1-1.95; w=1.45-i*.12; y=4.95+i*.06
        seg=stack(ccw([(-w*.65,y-w*.9),(w*.65,y-w*.9),(w,y-w*.3),(w,y+w*.25),(w*.55,y+w*.8),(-w*.55,y+w*.8),(-w,y+w*.25),(-w,y-w*.3)]),[(z0,.16),(z0+.25,0),(z1-.3,0),(z1,.18)],
                  lambda n,c:'armor2' if n[1]<-.5 else('team' if n[1]>.8 else 'armor' if n[1]>.3 else 'armor2'),'z')
        base.add(seg)
    base.add(lathe([(-17.0,.25),(-4,.6)],['metal'],'z',6,(True,False)).xf(t=(0,5.1,0)))
    base.both(beam((.3,5.4,-17.2),(1.3,5.9,-19.0),.45,.4,'armor2',taper=.4))
    # rear fans on a short stabiliser through the tail
    RS=ccw([(1.0,-7.2),(4.2,-7.6),(5.6,-8.4),(5.8,-9.8),(4.6,-10.6),(1.0,-10.8)])
    base.both(stack(RS,[(3.2,.15),(3.4,0),(3.65,0),(3.85,.18)],lambda n,c:'armor2' if n[1]<-.3 else('team' if n[1]>.8 else 'armor2'),'y'))
    fR=fan(1.5,1.8,6)
    for x in(2.9,-2.9): addall(base,fR,[(x,2.4,-9.1)])
    # ---------------- wings: slim, chamfered, a dark leading spar and an intake ring over each fan
    def wm(n,c):
        if n[1]<-.3: return 'armor2'
        if n[1]>.8: return 'team'
        return 'armor2'
    FW=ccw([(2.8,7.0),(7,7.9),(12,8.3),(15.8,7.9),(17.4,6.9),(17.2,5.7),(14,4.9),(8,4.6),(2.8,4.2)])
    AW=ccw([(2.8,.4),(7,-.2),(11.5,-1.6),(15.4,-3.6),(16.4,-5.1),(15.4,-6.0),(11.5,-5.9),(7,-4.7),(2.8,-2.4)])
    lv=[(4.0,.25),(4.2,0),(4.4,0),(4.6,[.25]*9)]
    base.both(stack(FW,lv,wm,'y')); base.both(stack(AW,lv,wm,'y'))
    base.both(slabon([(3.4,4.6,6.4),(12,4.6,7.7),(15.6,4.6,7.3),(15.6,4.6,6.9),(12,4.6,7.1),(3.4,4.6,5.6)],.18,.08,'armor2'))
    base.both(slabon([(3.4,4.6,-.1),(11.4,4.6,-2.1),(15.2,4.6,-4.0),(15.2,4.6,-4.5),(11.4,4.6,-2.6),(3.4,4.6,-.8)],.18,.08,'armor2'))
    SR,SH=1.9,2.1
    fS=fan(SR,SH,6,grille=False)
    ring=lathe([(4.55,2.15),(4.85,2.15),(4.95,1.95),(4.95,1.7)],['armor2','amber','amber'],'y',12,(False,False))
    grl=lathe([(4.66,1.95),(4.66,0)],['grille'],'y',12,(False,False),smooth=False)
    spk=[grl]+[box(-.1,.1,4.55,4.8,-1.75,1.75,'armor2').xf(rot('y',a)) for a in(45,135)]
    side=[(9.3,5.9),(9.3,-3.4)]
    for x,z in side:
        for s in(1,-1):
            addall(base,fS,[(s*x,4.0-SH,z)]); base.add(ring,[(s*x,0,z)]); addall(base,spk,[(s*x,0,z)])
    # ---------------- legs: three pairs of hooked clamps round the open belly
    for z in(4.2,1.0,-2.2):
        L=[beam((1.6,3.2,z),(3.0,2.0,z),.55,.55,'armor2'),beam((3.0,2.0,z),(2.1,.55,z),.45,.45,'dark',taper=.6)]
        for p in L: base.both(p)
        base.both(lathe([(-.35,.42),(.35,.42)],['amber'],'z',8).xf(t=(3.0,2.0,z)))
    base.add(lathe([(3.0,1.1),(3.3,.9)],['glow'],'y',8,(False,True)).xf(t=(0,0,1)))     # cargo beam emitter under the thorax
    # ---------------- pieces
    base.child('link',(0,.7,0))
    E=[(9.3,5.9),(9.3,-3.4),(2.6,9.6),(-2.6,9.6),(-9.3,5.9),(-9.3,-3.4),(2.9,-9.1),(-2.9,-9.1)]
    for i,(x,z) in enumerate(E): base.child('engine%d'%(i+1),(x,1.8 if abs(x)>5 else 2.45 if z>0 else 2.3,z))
    base.child('wingtipl',(17.4,4.3,6.4)); base.child('wingtipr',(-17.4,4.3,6.4))
    root,D=scaled(base,D,1/K)
    return dict(root=root,decals=D,name='lozdragonfly',radius=17.4,height=7.2,mid=(0,5.9,0),scale=K,dirt_top=0)
