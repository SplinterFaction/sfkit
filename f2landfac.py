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
    ctr=[(-30,-50),(30,-50),(40,-70),(28,-94),(-28,-94),(-40,-70)]
    base.add(carapace(ctr,38,sl=11))
    base.add(dome(19,14,6,37.5,('team','team','armor'),3,'amber',0).xf(t=(0,0,-72)))
    base.add(stack(hexa(6,False),[(50,0),(52,0),(53,1)],'glowB',caps=(False,True)).xf(t=(0,0,-72)))
    lobe=[(35,-50),(82,-52),(92,-68),(84,-92),(37,-94),(45,-70)]
    base.both(carapace(lobe,25,sl=8))
    base.both(block(58,72,23,27,-80,-62,'armor2',1.2)); base.both(block(61,69,26,27.6,-77,-65,'glowB',.5))
    base.add(block(-22,22,2,30,-52,-47.5,'armor2',1.5)); base.add(block(-17,17,4,26,-50,-46.8,'dark',1.))
    for x in(-10,0,10): base.add(block(x-3.6,x+3.6,6,22,-47.6,-46.4,'glow',.8))
    # side segments: three per side, ribs over the gaps, claws gripping the ground outside
    seg=lambda z,l:[(46,z-l+3),(46,z+l-3),(62,z+l),(84,z+l-4),(91,z),(84,z-l+4),(62,z-l)]
    for z in(-26,10,46):
        base.both(carapace(seg(z,15.5),27,sl=7))
        base.both(block(80,86,6,20,z-6,z+6,'armor2',1.).xf(t=(4,0,0)))
        for p in claw(0,9,13,7): base.both(p.xf(Y(90),(87,0,z)))
    for z in(-44,-8,28):
        base.both(rib([(89,4),(90,30),(80,48),(62,56),(48,50)],[4.5,5,4.6,4,2.6],[6,5.4,4.6,4,3],'team').xf(t=(0,0,z)))
    # mandibles: the gate
    man=[(90,52),(95,68),(90,83),(74,92),(54,96),(45,94),(54,88),(66,80),(72,70),(70,58)]
    base.both(stack(ccw(man),[(0,-1),(3,0),(22,0),(28,3.)],lambda n,c:'team' if n[1]>.5 else('dark' if n[1]<-.3 else 'armor'),'y',(False,True)))
    for z,x in((84,52),(74,62)):
        base.both(stack(ccw([(x+6,z-4),(x+6,z+4),(x-5,z)]),[(3,0),(18,0),(20,1)],lambda n,c:'armor' if n[1]>.5 else 'armor2','y',(False,True)))
    base.both(block(78,84,27.5,29,60,76,'glow',.5))
    # nano arms on the first two segments of each side
    arm,tip=nanoarm(22,15,3)
    k=0
    for z in(-26,10):
        for s in(1,-1):
            k+=1; A=base.child('arm%d'%k,(67*s,27,z))
            for p in arm: A.add(p if s>0 else p.mirror())
            A.child('nanopoint%d'%k,(tip[0]*s,tip[1],tip[2]))
    base.child('pad',(0,0,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='f2landfac',radius=130.,height=30.,mid=(0,-80.,0),scale=SC,dirt_top=10/SC)
