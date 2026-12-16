"""Loz Supply Depot: a hive barracks. Six hexagonal barracks cells flank an open cargo bay of team crates;
at the back an insect crane swings a crate over the bay, at the front a small hex landing pad."""
from loz_eco_kit import *
SC=.42
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    P=[(0,44),(31,25),(31,-25),(0,-44),(-31,-25),(-31,25)]
    base.add(plinth(P,3.,top='armor2',c=.7))
    base.add(stack(ccw([(-12.5,-27),(12.5,-27),(12.5,27),(-12.5,27)]),[(2.98,0),(3.3,0)],'dark',caps=(False,True)))   # bay floor
    for z in(-18,0,18):                                                                 # floor guide lines
        base.add(box(-12,12,3.3,3.45,z-.35,z+.35,'amber',('-y',)))
    # barracks cells along both long sides, three each
    B=barracks(9.6,15.,2.9)
    for s in(-1,1):
        for z in(-19,0,19):
            for p in B: base.add(p.xf(t=(s*21.5,0,z)))
        base.add(block(s*12.6-.9,s*12.6+.9,3,9,-27,27,'armor2',.4))                     # bay kerbs
    # crates in the bay
    C=crate(8.6,6.4,8.6)
    for x,z,y in((-5.,-12,0),(5.,-12,0),(5.,-12,6.4),(-5.,8,0),(5.,8,0),(-5.,8,6.4),(5.,19,0)):
        for p in C: base.add(p.xf(t=(x,3.3+y,z)))
    # landing pad at the front
    base.add(stack(hexa(9.,False),[(2.9,0),(6.,0),(6.6,.6)],lambda n,p:'armor' if n[1]>.5 else 'armor2',caps=(False,True)).xf(t=(0,0,33)))
    base.add(lathe([(6.5,6.4),(6.9,6.4),(6.9,5.4),(6.5,5.4)],['amber','amber','amber'],n=6,phase=0,caps=(False,False),smooth=False).xf(t=(0,0,33)))
    for k in range(3): base.add(box(-.6,.6,6.5,6.9,30.4+k*2.,31.6+k*2.,'glow',('-y',)))
    # crane at the back: mast on a hex socket, boom piece turns
    base.add(stack(hexa(7.,False),[(2.9,0),(9.,0),(10.,1.)],lambda n,p:'team' if n[1]>.5 else 'armor2',caps=(False,True)).xf(t=(0,0,-33)))
    base.add(lathe([(9.8,3.6),(43.,2.6),(44.,3.4),(46.,3.4)],['armor','armor2','armor2'],n=6,phase=0,caps=(False,True),smooth=False).xf(t=(0,0,-33)))
    for k in range(3): base.add(beam((0,9.8,4.6),(0,36.,1.8),1.4,1.4,'dark',up=(0,0,1)).xf(Y(k*120),(0,0,-33)))
    c=base.child('crane',(0,46.,-33))
    c.add(lathe([(0,4.6),(1.6,4.6),(2.2,4.)],['amber','armor2'],n=6,phase=0,caps=(False,True),smooth=False))
    c.add(blade([(-6.,6.),(2.,8.4),(16.,10.4),(30.,8.)],[2.4,2.6,2.,1.4],[3.2,3.,2.6,2.],'team','armor2','armor',.5))     # boom, rising forward
    c.add(blade([(0.,2.),(-5.,5.6)],[2.,1.8],2.4,'armor','dark','armor2',.4)); c.add(block(-2.6,2.6,4.,8.6,-10.4,-6.,'armor2',.6))   # counterweight
    c.add(beam((0,7.6,30.),(0,-12.6,30.),.5,.5,'dark',up=(0,0,1)))                                       # cable
    for s in(-1,1): c.add(blade([(30.,-12.),(30+s*3.4,-15.),(30+s*3.,-19.6)],[.9,.9,.7],1.,'armor','dark','armor2',.25))   # grab claws
    for p in crate(6.,4.8,6.,top='team'): c.add(p.xf(t=(0,-22.2,30.)))
    for sx in(-1,1):                                                                   # claw feet gripping the ground off the corner cells
        for sz in(-1,1):
            for p in claw(27.,40.5,11.,5.6,'armor','armor'): base.add(p.xf(Y(sx*90),(0,0,sz*19.)))
    base.child('sfxpoint1',(0,36.,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozsupplydepot',radius=27.9,height=38.,mid=(0,17.,0),scale=SC,dirt_top=12)
