"""Loz small shield: a hex pod on three claws, three curved prongs hold a floating, turning cyan orb."""
from loz_fac_kit import *
SC=.42
def build():
    base=Piece('base',(0,0,0)); D=[]
    base.add(plinth(hexa(11.5,False),2.4,top='armor2',c=.5,foot=.6))
    base.add(carapace(hexa(7.6,False),11,sl=2.4,y0=2.2))
    base.add(stack(hexa(4.6,False),[(12.8,0),(15.6,0),(16.6,1.2)],lambda n,c:'armor' if n[1]>.5 else 'armor2','y',(False,True)))
    base.add(lathe([(16.4,3.6),(17.4,3.4),(17.6,2.2)],['amber','glowC'],n=6,caps=(False,True),phase=0))
    for a in(0,120,240):
        base.add(blade([(7.4,6),(10,14),(10.4,23),(9.2,31),(7.6,36.5)],[2.4,2.2,1.8,1.3,.6],[2.2,1.9,1.6,1.3,1],'team','armor2','armor',.3).xf(Y(a)))
        base.add(block(-1.6,1.6,4,10.5,7,9.8,'armor2',.4).xf(Y(a)))
        for p in claw(6.5,14.6,6.4,3.4,'armor','armor2'): base.add(p.xf(Y(a+60)))
    B=base.child('ball',(0,32.5,0))
    for p in orb(5.4): B.add(p)
    finish(base,D,SC)
    return dict(root=base,decals=D,name='smallshieldgenerator',radius=21.9,height=41.,mid=(0,18.,0),scale=SC,dirt_top=10/SC)
