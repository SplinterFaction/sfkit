"""Crane, Loz tier 2 gunship transport. An H-frame: two long segmented rails (stag-beetle mandibles at the bow, spurs at the
stern) joined by one broad wing. Two lift fans sit in each wing panel, two more flank each rail fore and aft. Four violet
railgun balls hang under the rails round the open cargo bay; hooked clamps on the inner faces of the rails.
Modelled in elmos (lozairkit.scaled). Pieces: base > link, turretball1..4, engine1..8, wingtipl, wingtipr"""
from lozairkit import *
K=.5
def build():
    base=Piece('base',(0,0,0)); D=[]; d=deco(D)
    def hm(n,c):
        if n[1]<-.3: return 'armor2'
        if abs(n[0])>.7 or abs(n[2])>.8: return 'armor2'
        return 'armor'
    def wm(n,c):
        if n[1]<-.3: return 'armor2'
        if n[1]>.8: return 'team'
        return 'armor2'
    RX=6.8
    # ---------------- rails: segmented boxes along z, mandible at the bow, spur at the stern
    def seg(z0,z1,w,y0,y1,top='armor'):
        return stack(ccw([(-w*.7,y0),(w*.7,y0),(w,y0+(y1-y0)*.3),(w,y1-(y1-y0)*.25),(w*.6,y1),(-w*.6,y1),(-w,y1-(y1-y0)*.25),(-w,y0+(y1-y0)*.3)]),
                     [(z0,.25),(z0+.4,0),(z1-.4,0),(z1,.25)],lambda n,c:'armor2' if n[1]<-.5 else(top if n[1]>.8 else 'armor' if n[1]>.3 else 'armor2'),'z')
    R=[seg(-9.5,9.5,2.3,6.4,10.0,'team')]
    for z0,z1,w,y1 in((9.9,13.9,2.1,9.5),(14.3,17.9,1.9,9.3),(-13.9,-9.9,2.1,9.5),(-17.9,-14.3,1.9,9.3),(-21.4,-18.3,1.6,9.0)):
        R.append(seg(z0,z1,w,6.6+(9.6-y1),y1))
    R.append(lathe([(-21.2,.9),(-9.0,.9)],['metal'],'z',8,(False,False)).xf(t=(0,7.9,0)))
    R.append(lathe([(9.0,.9),(18.4,.9)],['metal'],'z',8,(False,False)).xf(t=(0,7.9,0)))
    # mandible: a curved blade from the bow of the rail, hooking inwards
    MD=ccw([(-1.6,18.0),(1.7,18.0),(1.9,21.0),(.6,24.0),(-1.8,25.2),(-3.6,24.9),(-1.6,23.0),(-.9,21.0)])
    R.append(stack(MD,[(6.9,.2),(7.2,0),(8.6,0),(9.0,[.3]*8)],lambda n,c:'armor2' if n[1]<-.3 else('team' if n[1]>.8 else 'armor2'),'y'))
    R.append(stack(ccw([(-1.2,-21.2),(1.2,-21.2),(.9,-24.0),(0,-25.0),(-.9,-24.0)]),[(7.2,.2),(7.5,0),(8.4,0),(8.7,[.25]*5)],hm,'y'))
    for p in R: base.add(p,[(RX,0,0)]); base.add(p.mirror(),[(-RX,0,0)])
    # ---------------- the wing: inner panels over the bay, fan bays, raked outer panels
    lv=[(8.5,.3),(8.8,0),(9.3,0),(9.6,.35)]
    base.both(stack(ccw([(4.6,6.2),(13.4,5.6),(13.4,-5.6),(4.6,-6.2)]),lv,wm,'y'))
    base.add(stack(ccw([(-4.6,5.2),(4.6,5.2),(4.6,-5.2),(-4.6,-5.2)]),[(8.4,.3),(8.7,0),(9.6,0),(10.1,.6)],wm,'y'))   # bridge over the bay
    OW=ccw([(19.3,5.8),(23.5,4.4),(27.9,1.6),(27.9,-.6),(24.5,-3.2),(19.3,-5.8)])
    base.both(stack(OW,[(8.6,.25),(8.85,0),(9.2,0),(9.45,[.3]*6)],wm,'y'))
    base.both(stack(ccw([(13.0,.75),(19.8,.75),(19.8,-.75),(13.0,-.75)]),[(8.3,.1),(8.5,0),(9.6,0),(9.9,.3)],'armor2','y'))     # spar between the fans
    base.both(slabon([(20,9.45,4.6),(26.4,9.45,1.4),(26.4,9.45,.6),(20,9.45,3.2)],.2,.1,'armor2'))
    base.both(block(27.0,28.0,8.7,9.3,-.4,1.2,'glow',.1,'x'))
    # ---------------- lift fans
    fW=fan(2.6,3.3,6,n=11)
    for z in(3.8,-3.8):
        for s in(1,-1): addall(base,fW,[(s*16.4,6.6,z)])
    fR=fan(2.1,2.8,5,n=10)
    for z in(13.4,-13.4):
        for s in(1,-1): addall(base,fR,[(s*10.2,6.8,z)])
    # ---------------- clamps on the inner faces of the rails
    for z in(11.5,-11.5):
        cl=[beam((RX-2.0,7.0,z),(RX-3.3,4.2,z),.9,.8,'armor2',up=(0,0,1)),beam((RX-3.3,4.2,z),(RX-2.3,1.0,z),.7,.6,'dark',up=(0,0,1),taper=.6)]
        for p in cl: base.both(p)
        base.both(lathe([(-.5,.55),(.5,.55)],['amber'],'z',8).xf(t=(RX-3.3,4.2,z)))
    # ---------------- ball turrets: a yoke under the rail, the ball with a short railgun
    yk=lathe([(6.7,2.0),(7.1,2.5),(7.5,2.5),(7.6,1.8)],['dark','amber','armor2'],'y',10,(False,False))
    br=2.4; BP=ball(br,n=10)+railbarrel(br,2.4)
    for i,(x,z) in enumerate(((RX,4.2),(-RX,4.2),(RX,-4.2),(-RX,-4.2))):
        base.add(yk,[(x,0,z)])
        t=base.child('turretball%d'%(i+1),(x,5.0,z))
        for p in BP: t.add(p)
    base.child('link',(0,4.2,0))
    E=[(16.4,3.8),(16.4,-3.8),(-16.4,3.8),(-16.4,-3.8),(10.2,13.4),(-10.2,13.4),(10.2,-13.4),(-10.2,-13.4)]
    for i,(x,z) in enumerate(E): base.child('engine%d'%(i+1),(x,6.5 if abs(x)>12 else 6.7,z))
    base.child('wingtipl',(28.0,9.0,.5)); base.child('wingtipr',(-28.0,9.0,.5))
    d('text','base',(0,10.1,0),(0,1,0),(0,0,1),5,3.6,False,text='C2')
    root,D=scaled(base,D,1/K)
    return dict(root=root,decals=D,name='lozcrane',radius=27.,height=10.1,mid=(0,8.7,0),scale=K,dirt_top=0)
