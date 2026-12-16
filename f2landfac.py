"""Loz tank factory: a hive beetle lying open. Heavy thorax at the back, four carapace segments down each side
with ribs arching over the yard, two giant mandibles as the gate; six nano arms on the segments sway while it builds.
The yard |x|<86, z -78..128 is free: room for the Silverback (156 wide, 184 long). Footprint 18 x 16."""
from loz_fac_kit import *
SC=1.15
PZ=24.   # build pad, forward of the middle
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    # yard floor: dark plate with two hex build rings and chevrons that point out of the gate
    base.add(plate([(-88,-84),(88,-84),(88,127),(-88,127)],-.4,.7,'armor2',.3))
    base.add(collar(58,64,.5,1.2,'amber',6,.2,phase=0).xf(t=(0,0,PZ))); base.add(collar(24,28,.5,1.2,'amber',6,.2,phase=0).xf(t=(0,0,PZ)))
    for k in range(6): base.add(plate([(-3,33),(3,33),(5,48),(-5,48)],.5,1.2,'team',.3).xf(Y(60*k+30),(0,0,PZ)))
    for z in(92,106,120): base.add(plate([(0,z+6),(48,z-9),(48,z-16),(0,z-2),(-48,z-16),(-48,z-9)],.5,1.2,'team',.25))
    base.both(plate([(79,-78),(85,-78),(85,126),(79,126)],.5,1.2,'amber',.3))
    for z in(-60,-40): base.both(plate([(50,z),(72,z),(72,z+6),(50,z+6)],.5,1.2,'team',.25))
    # thorax at the back, three domes, with the glowing hive mouth facing the yard
    ctr=[(-56,-82),(56,-82),(72,-104),(56,-127),(-56,-127),(-72,-104)]
    base.add(carapace(ctr,48,sl=11))
    base.add(dome(21,18,6,47.5,('team','team','armor'),3,'amber',0).xf(t=(0,0,-104.5)))
    base.add(stack(hexa(7,False),[(64,0),(66.5,0),(67.5,1)],'glowB',caps=(False,True)).xf(t=(0,0,-104.5)))
    base.both(dome(12,9,6,47.5,('team','team','armor'),3,'amber',0).xf(t=(38,0,-104.5)))
    lobe=[(68,-82),(128,-84),(142,-100),(132,-125),(70,-127),(80,-104)]
    base.both(carapace(lobe,34,sl=10))
    base.both(block(96,118,31,36.5,-116,-92,'armor2',1.4)); base.both(block(100,114,35,37.4,-112,-96,'glowB',.6))
    base.add(block(-42,42,2,38,-85,-79.5,'armor2',1.8)); base.add(block(-36,36,5,33,-82.5,-78.6,'dark',1.2))
    for x in(-27,-13.5,0,13.5,27): base.add(block(x-4.6,x+4.6,8,29,-79.6,-78.1,'glow',1.))
    # side segments: four per side, ribs over the gaps, claws gripping the ground outside
    seg=lambda z,l:[(89,z-l+3),(89,z+l-3),(107,z+l),(128,z+l-5),(135,z),(128,z-l+5),(107,z-l)]
    ZS=(-56,-16,24,64)
    for z in ZS:
        base.both(carapace(seg(z,17),34,sl=8))
        base.both(block(128,135,7,25,z-7,z+7,'armor2',1.2))
        for p in claw(0,10,16,8): base.both(p.xf(Y(90),(133,0,z)))
    for z in(-76,-36,4,44):
        base.both(rib([(134,4),(135,38),(124,62),(106,72),(91,65)],[5.4,6,5.6,4.8,3],[7.4,6.6,5.6,4.8,3.6],'team').xf(t=(0,0,z)))
    # mandibles: the gate
    man=[(137,83),(142,99),(136,114),(119,123),(99,127),(89,125),(99,119),(111,110),(117,101),(114,87)]
    base.both(stack(ccw(man),[(0,-1),(4,0),(30,0),(38,3.5)],lambda n,c:'team' if n[1]>.5 else('dark' if n[1]<-.3 else 'armor'),'y',(False,True)))
    for z,x in((114,98),(102,108)):
        base.both(stack(ccw([(x+8,z-5),(x+8,z+5),(x-6,z)]),[(4,0),(25,0),(28,1)],lambda n,c:'armor' if n[1]>.5 else 'armor2','y',(False,True)))
    base.both(block(124,131,37,39.4,92,110,'glow',.6))
    # nano arms on the first three segments of each side
    arm,tip=nanoarm(27,17,3.6)
    k=0
    for z in ZS[:3]:
        for s in(1,-1):
            k+=1; A=base.child('arm%d'%k,(113*s,34,z))
            for p in arm: A.add(p if s>0 else p.mirror())
            A.child('nanopoint%d'%k,(tip[0]*s,tip[1],tip[2]))
    base.child('pad',(0,0,PZ))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='f2landfac',radius=215.,height=60.,mid=(0,-155.,0),scale=SC,dirt_top=10/SC)
