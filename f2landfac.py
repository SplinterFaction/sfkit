"""Loz tank factory: a hive beetle lying open. Heavy thorax at the back, three carapace segments down each side
with ribs arching over the yard, two giant mandibles as the gate; four nano arms on the segments sway while it builds."""
from loz_fac_kit import *
SC=.9
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    # yard floor: dark plate with a hex build ring and chevrons that point out of the gate
    base.add(plate([(-46,-50),(46,-50),(46,95),(-46,95)],-.4,.7,'armor2',.3))
    base.add(collar(24,28,.5,1.1,'amber',6,.2,phase=0))
    for z in(40,58,76): base.add(plate([(0,z+7),(17,z-5),(17,z-10),(0,z+1.5),(-17,z-10),(-17,z-5)],.5,1.15,'team',.2))
    base.both(plate([(40,-44),(44,-44),(44,94),(40,94)],.5,1.15,'amber',.2))
    # thorax at the back with the glowing hive mouth facing the yard
    th=[(-84,-50),(84,-50),(93,-66),(82,-95),(-82,-95),(-93,-66)]
    base.add(carapace(th,34,sl=10))
    base.add(dome(26,16,6,33.5,('team','team','armor'),3,'amber',0).xf(t=(0,0,-73)))
    base.add(stack(hexa(8,False),[(48,0),(50,0),(51,1)],'glowB',caps=(False,True)).xf(t=(0,0,-73)))
    base.add(block(-30,30,2,30,-52,-48,'armor2',1.5)); base.add(block(-24,24,4,26,-50,-47.4,'dark',1.))
    for x in(-14,0,14): base.add(block(x-5,x+5,6,22,-48.4,-47,'glow',1.))
    for k,(x,z) in enumerate([(62,-60),(-62,-60)]): base.add(block(x-10,x+10,25,30,z-7,z+7,'armor2',1.2))
    # side segments: three per side, ribs over the gaps, claws gripping the ground outside
    seg=lambda z,l:[(46,z-l+3),(46,z+l-3),(62,z+l),(84,z+l-4),(91,z),(84,z-l+4),(62,z-l)]
    for z in(-26,10,46):
        base.both(carapace(seg(z,15.5),27,sl=7))
        base.both(block(80,86,6,20,z-6,z+6,'armor2',1.).xf(t=(4,0,0)))
        for p in claw(0,9,13,7): base.both(p.xf(Y(90),(87,0,z)))
    for z in(-44,-8,28):
        base.both(rib([(88,6),(88,30),(77,45),(60,51),(48,45)],[3,3.4,3.2,2.6,1.6],[4,3.6,3,2.6,2],'team'))
    # mandibles: the gate
    man=[(90,52),(95,68),(90,84),(74,94),(54,98),(46,96),(54,90),(66,82),(72,70),(70,58)]
    base.both(stack(ccw(man),[(0,-1),(3,0),(17,0),(21,2.2)],lambda n,c:'team' if n[1]>.5 else('dark' if n[1]<-.3 else 'armor'),'y',(False,True)))
    for z in(78,86):
        base.both(block(47,53,4,15,z-2.5,z+2.5,'armor2',.8).xf(t=(0,0,0)))
    base.both(block(56,60,20,22.5,66,84,'glow',.5))
    # nano arms on the first two segments of each side
    arm,tip=nanoarm()
    k=0
    for z in(-26,10):
        for s in(1,-1):
            k+=1; A=base.child('arm%d'%k,(64*s,27,z))
            for p in arm: A.add(p if s>0 else p.mirror())
            A.child('nanopoint%d'%k,(tip[0]*s,tip[1],tip[2]))
    base.child('pad',(0,0,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='f2landfac',radius=130.,height=30.,mid=(0,-80.,0),scale=SC,dirt_top=10/SC)
