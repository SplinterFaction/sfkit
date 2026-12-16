"""Loz Fission Energy Generator: a hive. Three capped cells and three open heat cells round a blue hexagonal core."""
from bldkit import *
SC=.42
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(hexa(27.5,False),3.6,top='armor2',c=.8))
    for k in range(6):
        a=k*60+30; M=lambda p:base.add(p.xf(Y(a))); z=19.2
        if k%2==0:                                                                     # capped cell: carapace dome
            M(stack(hexa(10.4,False),[(3.5,0),(11.5,0),(12.5,.9)],lambda n,p:'armor',caps=(False,True)).xf(t=(0,0,z)))
            M(dome(8.6,8.4,6,12.3,('armor','team','team'),3,'amber',0).xf(t=(0,0,z)))
            M(block(-2.6,2.6,5.5,9.5,z+8.8,z+10.4,'armor2',.5)); M(block(-1.9,1.9,6.6,8.4,z+10.2,z+10.7,'glowB',.2))
        else:                                                                          # open cell: heat exchanger
            M(stack(hexa(9.2,False),[(3.5,0),(8.4,0),(9.2,.8)],lambda n,p:'armor2' if n[1]<.5 else 'dark',caps=(False,True)).xf(t=(0,0,z)))
            for x in(-4.2,0,4.2): M(block(x-1.05,x+1.05,9,13.6,z-5.6,z+5.6,lambda n,p:'team' if n[1]>.5 else 'metal',.4))
            M(box(-6,6,9.1,9.8,z-5,z+5,'glowB',('-y',)))
        for p in claw(24.5,31.5,9.5,5.2) if k%2==0 else []: pass
    for k in range(6):                                                                 # gripping claws at the corners
        for p in claw(21.5,30.5,9.4,4.6,'armor','armor2'): base.add(p.xf(Y(k*60)))
    for p in core(5.8,17,3.5,'glowB',6,'armor2',6,.9): base.add(p)
    base.add(stack(hexa(7.2,False),[(20.2,.9),(21.2,0),(23.6,0),(26.2,2.6)],lambda n,p:'team' if n[1]>.5 and n[1]<.99 else('dark' if n[1]<-.3 else 'armor'),'y')); base.add(stack(hexa(3.2,False),[(26.,0),(27.4,0),(28,.6)],'glowB',caps=(False,True)))
    r=base.child('ring1',(0,17,0)); r.add(collar(7.6,10.2,-1.1,1.1,'armor2',6,.4,phase=0,top='amber'))
    for p in around(6,block(-1.1,1.1,-.8,.8,10.,12.2,'armor',.3)): r.add(p)
    base.child('sfxpoint1',(0,28,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozfissionpowerplant',radius=34.3,height=33.,mid=(0,13.,0),scale=SC,dirt_top=14)
