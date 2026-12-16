"""Loz shipyard: two centipede docks on piles with open water between. Domed thoraxes at the back, a mandible at
the front of each dock frames the sea gate; four nano arms reach over the water. Water surface at y 5."""
from loz_fac_kit import *
SC=.9
W=5.
def seg(z0,z1): return [(97,z0+5),(97,z1-5),(103,z1),(121,z1),(129,z1-7),(129,z0+7),(121,z0),(103,z0)]
def build():
    base=Piece('base',(0,0,0)); D=[]
    segs=[(-62,-28),(-24,8),(12,44),(48,80)]
    for z0,z1 in segs:
        P=seg(z0,z1); zc=(z0+z1)/2
        base.both(belly(P,-6,W,4))
        base.both(carapace(P,11,sl=5,y0=W,foot=0))
        base.both(plate([(113,zc+6),(121,zc-2),(121,zc-6),(113,zc+2),(105,zc-6),(105,zc-2)],W+10.6,W+11.3,'glow',.15))
        for x in(104,122): base.both(lathe([(-56,3.2),(-6,3.2)],['armor2'],n=6,caps=(True,False)).xf(t=(x,0,zc)))
        base.both(block(127,131,W+1,W+7,zc-5,zc+5,'armor2',.8))
    for z in(-26,10,46):                                                       # ribs over the gaps, outside the channel
        base.both(rib([(131,3),(131,18),(124,27),(111,29),(101,24)],[3.2,3.6,3.2,2.6,1.8],[4.4,4,3.4,3,2.4],'team').xf(t=(0,0,z)))
    # thorax at the back of each dock
    th=[(97,-70),(97,-98),(106,-108),(124,-106),(131,-94),(131,-74),(122,-66),(104,-66)]
    base.both(belly(th,-8,W,5))
    base.both(carapace(th,17,sl=7,y0=W,foot=0))
    base.both(dome(10,9,6,W+16.6,('team','team','armor'),3,'amber',0).xf(t=(114,0,-86)))
    base.both(stack(hexa(3.6,False),[(W+25,0),(W+26.4,0),(W+27,.6)],'glowB',caps=(False,True)).xf(t=(114,0,-86)))
    base.both(block(96.6,99,W+3,W+13,-96,-74,'glow',.6))
    for x,z in((104,-100),(124,-100),(104,-72),(124,-72)): base.both(lathe([(-56,3.4),(-7,3.4)],['armor2'],n=6,caps=(True,False)).xf(t=(x,0,z)))
    # mandible gate at the front
    man=[(98,84),(129,84),(132,98),(126,112),(112,122),(97,124),(99,117),(108,110),(113,100),(104,90)]
    base.both(belly(man,-6,W,3))
    base.both(stack(ccw(man),[(W,0),(W+15,0),(W+19,2.2)],lambda n,c:'team' if n[1]>.5 else('dark' if n[1]<-.3 else 'armor'),'y',(False,True)))
    for x,z in((104,100),(110,110)): base.both(stack(ccw([(x+6,z-4),(x+6,z+4),(x-4.5,z)]),[(W+2,0),(W+12,0),(W+13.5,.8)],lambda n,c:'armor' if n[1]>.5 else 'armor2','y',(False,True)))
    base.both(lathe([(-56,3.4),(-6,3.4)],['armor2'],n=6,caps=(True,False)).xf(t=(118,0,96)))
    # nano arms
    arm,tip=nanoarm(20,10,2.6)
    k=0
    for z in(-45,64):
        for s in(1,-1):
            k+=1; A=base.child('arm%d'%k,(116*s,W+11,z))
            for p in arm: A.add(p if s>0 else p.mirror())
            A.child('nanopoint%d'%k,(tip[0]*s,tip[1],tip[2]))
    base.child('pad',(0,4,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozseaplant',radius=166.5,height=37.,mid=(0,4.,0),scale=SC,dirt_top=0)
