"""Loz Medium Supply Depot: a hive barracks yard. Three clusters of hex barracks cells and three open cargo bays of stacked crates
alternate round a central hub tower; a long crane on the tower turns slowly over the whole yard with a crate in its claws."""
from loz_eco_kit import *
SC=.6
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(hexa(63.,False),3.6,top='armor2',c=.9,foot=1.6))
    B=barracks(10.,19.,3.4)
    C=crate(9.,7.,9.)
    for k in range(3):
        a=k*120
        for x,z in((0,47.),(-9.,31.5),(9.,31.5)):                                       # barracks cluster: three cells in a triangle
            for p in B: base.add(p.xf(t=(x,0,z)).xf(Y(a)))
        base.add(block(-2.4,2.4,3.4,9.,20.5,26.,'armor2',.5).xf(Y(a)))                    # walkway to the hub
        b=a+60                                                                          # cargo bay: sunken floor, kerbs, crates
        base.add(stack(ccw([(-14.,22.),(14.,22.),(19.,50.),(-19.,50.)]),[(3.5,0),(3.9,0)],'dark',caps=(False,True)).xf(Y(b)))
        for s in(-1,1): base.add(beam((s*14.6,5.2,21.),(s*19.8,5.2,51.),1.6,3.4,'armor2',up=(0,1,0)).xf(Y(b)))
        base.add(box(-15,15,3.9,4.05,35.5,36.3,'amber',('-y',)).xf(Y(b)))
        for x,z,y in((-6.,29.,0),(4.,29.,0),(-1.,29.,7.),(-9.,43.,0),(1.,43.,0),(11.,43.,0),(-4.,43.,7.),(6.,43.,7.),(1.,43.,14.)):
            for p in C: base.add(p.xf(t=(x,3.9+y,z)).xf(Y(b)))
    # hub tower: hex body, team roof, landing deck, mast
    base.add(stack(hexa(19.,False),[(3.4,-.5),(4.6,0),(15.,0),(16.,1.),(18.6,1.),(22.,5.)],lambda n,p:'team' if .3<n[1]<.95 else('armor' if n[1]>=.95 else('glow' if 15.<p[1]<16.2 else 'armor2')),caps=(False,True)))
    for k in range(6): base.add(box(-.7,.7,22.,22.3,7.,9.6,'glow',('-y',)).xf(Y(k*60+30)))
    base.add(lathe([(21.9,10.4),(22.5,10.4),(22.5,9.2),(21.9,9.2)],['amber']*3,n=6,phase=0,caps=(False,False),smooth=False))
    base.add(lathe([(22.,5.),(46.,3.6),(47.,4.6),(49.,4.6)],['armor','armor2','armor2'],n=6,phase=0,caps=(False,True),smooth=False))
    for k in range(3): base.add(beam((0,22.,7.4),(0,40.,2.4),1.6,1.6,'dark',up=(0,0,1)).xf(Y(k*120+60)))
    c=base.child('crane',(0,49.,0))                                                      # turns all the way round
    c.add(lathe([(0,6.),(2.,6.),(2.8,5.)],['amber','armor2'],n=6,phase=0,caps=(False,True),smooth=False))
    c.add(blade([(-11.,6.),(0.,9.6),(20.,11.4),(40.,8.6)],[3.,3.4,2.6,1.8],[4.,3.6,3.,2.4],'team','armor2','armor',.6))
    c.add(blade([(-1.,2.),(-9.,6.)],[2.6,2.2],3.,'armor','dark','armor2',.4)); c.add(block(-3.6,3.6,4.,10.,-15.,-9.,'armor2',.7))
    c.add(beam((0,8.,40.),(0,-6.,40.),.6,.6,'dark',up=(0,0,1)))
    for s in(-1,1): c.add(blade([(40.,-5.),(40+s*4.,-8.6),(40+s*3.6,-13.6)],[1.1,1.1,.8],1.2,'armor','dark','armor2',.3))
    for p in crate(7.6,6.,7.6): c.add(p.xf(t=(0,-17.6,40.)))
    for k in range(6):                                                                 # claws gripping the ground on the six edges
        for p in claw(50.,67.,12.,7.,'armor','armor'): base.add(p.xf(Y(k*60+30)))
    base.child('sfxpoint1',(0,64.,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozmediumsupplydepot',radius=43.,height=61.,mid=(0,16.7,0),scale=SC,dirt_top=12)
