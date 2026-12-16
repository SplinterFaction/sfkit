"""Loz Jericho, light gamma ray turret: a squat insect head on a short ribbed abdomen, four claw feet,
two long mandibles reaching forward with green emitter fangs."""
from loz_def_kit import *
SC=.42
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(hexa(7.6,False),2.0,top='armor2',c=.5,foot=.7))
    for a in(45,135,225,315):
        for p in claw(4.6,9.3,6.4,2.5,'armor','team'): base.add(p.xf(Y(a)))
    for p in column((5.6,5.0,4.5),(1.8,7.8,13.4,18.2),('armor','armor','armor')): base.add(p)
    base.add(stack(hexa(4.9,False),[(18.0,.9),(18.6,0),(20.4,0),(21.0,.5)],lambda n,p:'dark' if n[1]<-.3 else('amber' if n[1]>.5 else 'armor2'),'y',(False,True)))
    for a in(90,270):                                                                   # gamma cells on the flanks
        base.add(block(-1.1,1.1,4.,12.,4.3,6.2,lambda n,p:'glowG' if n[2]>.9 else 'armor2',.35,'y').xf(Y(a)))
        for y in(6.6,9.4): base.add(block(-1.3,1.3,y-.35,y+.35,4.6,6.5,'dark',.15,'x').xf(Y(a)))
    T=base.child('turret1',(0,21.7,0))
    T.add(lathe([(-.7,4.4),(0,4.4),(.4,4.0)],['dark','armor2'],n=12,caps=(False,True)))
    head=[(-3.0,-5.6),(3.0,-5.6),(4.6,-2.2),(4.2,2.6),(2.4,4.6),(-2.4,4.6),(-4.2,2.6),(-4.6,-2.2)]
    T.add(stack(head,[(0,.4),(1.2,0),(3.6,.2),(5.0,1.2),(5.6,2.0)],lambda n,p:'dark' if n[1]<-.3 else('team' if n[1]>.5 else 'armor'),'y'))
    T.add(blade([(-5.4,4.9),(-4.2,6.0),(-1.6,6.8),(1.,6.4)],[1.,1.2,1.1,.6],1.2,'team','armor2','armor2',.3))      # dorsal crest
    T.both(block(3.6,4.9,1.2,3.8,-4.4,.8,'armor2',.4))                                              # cheek plates
    B=T.child('barrel1',(0,5.9,0))
    B.add(lathe([(-2.9,1.3),(2.9,1.3)],['metal'],'x',8))
    B.add(stack([(-2.6,-1.4),(2.6,-1.4),(3.2,.2),(2.4,1.6),(-2.4,1.6),(-3.2,.2)],[(-2.6,.5),(-1.9,0),(2.2,0),(3.,.7)],lambda n,p:'team' if n[1]>.5 else 'armor2','z'))
    # mandible: arm out from the yoke, then along z, fang bent in at the tip; muzzle at (4.6,3.3,9.4) from the pivot
    sec=[(-1.,-1.2),(1.,-1.2),(1.25,.3),(.7,1.3),(-.7,1.3),(-1.25,.3)]
    arm=[beam((2.0,0,-1.4),(5.4,2.9,.6),1.7,2.1,'armor2'),
         stack(sec,[(-1.2,.3),(-.5,0),(5.6,0)],lambda n,p:'team' if n[1]>.5 else 'armor','z',(True,False)).xf(t=(5.5,3.1,0)),
         stack([(x*.85,y*.85) for x,y in sec],[(0,0),(4.2,0),(4.6,.25)],lambda n,p:'team' if n[1]>.5 else 'armor','z',(False,True)).xf(Y(-17),(5.5,3.2,5.4)),
         block(4.3,6.7,1.7,4.6,-1.,2.4,'armor2',.4)]
    arm+=[lens(-.6,.95,1.6,'glowG').xf(Y(-17),(4.25,3.3,9.9))]
    arm+=[lathe([(z,1.4),(z+.5,1.4)],['glowG'],'z',8,(True,True)).xf(t=(5.5,3.15,0)) for z in(3.0,4.3)]
    for p in arm: B.both(p)
    B.child('flare1_1',(4.6,3.3,10.2)); B.child('flare1_2',(-4.6,3.3,10.2))
    widen(base,(2, 1, 2)); widen(T,(1.75, 1.2, 1.5),True)                         # footprint cells are 16 elmos
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozjericho',radius=26.3,height=39.7,mid=(0,18.,0),scale=SC,dirt_top=22,palette=GREEN)
