"""Loz large shield: a hive tower on six claws, three tall prongs, a carapace orb inside two tumbling rings."""
from loz_fac_kit import *
SC=.42
CY=106.9
def build():
    base=Piece('base',(0,0,0)); D=[]
    base.add(plinth(hexa(36,False),4,top='armor2',c=.8))
    base.add(carapace(hexa(28,False),24,sl=7,y0=3.6))
    base.add(carapace(hexa(15,False),24,sl=3.5,y0=27.,top='team',side='armor2'))
    base.add(lathe([(50.5,10.5),(53,10.),(54.5,7.5),(56.5,6.5),(58,4.5)],['amber','armor2','armor','glowC'],n=6,caps=(False,True),phase=0,smooth=False))
    for a in(0,120,240):
        R=lambda p:base.add(p.xf(Y(a)))
        R(blade([(25,14),(29.5,26),(30,40),(27,54),(23,62),(20.5,66.5)],[6,5.6,5,4,2.8,1.2],[4.4,4,3.6,3,2.4,1.6],'team','armor2','armor',.5))
        R(block(-3.2,3.2,26,38,21,25,'armor2',.8)); R(block(-2.2,2.2,28,36,24.6,25.6,'glowC',.4))
        R(pipe([(0,40,9),(0,44,16),(0,46,26.8)],1.6,'metal',8,(False,False),'amber')[0])
    for a in(60,180,300):
        for p in claw(24,37.2,12,7,'armor','armor2'): base.add(p.xf(Y(a)))
        base.add(block(-5,5,24,29,16,25,'armor2',1.).xf(Y(a))); base.add(block(-3.4,3.4,28.6,29.6,17.4,23,'glowB',.4).xf(Y(a)))
    B=base.child('ball',(0,CY,0))
    for p in orb(18): B.add(p)
    T=base.child('topring',(0,CY,0)); M=Y(0)@rot('z',25)
    T.add(hexring(25.2,29.4,4.,12).xf(M))
    for k in range(4): T.add(block(-2.6,2.6,-2.8,2.8,27.6,31.4,'team',.6).xf(M@Y(k*90+45)))
    Mi=base.child('middlering',(0,CY,0)); M=rot('x',62)
    Mi.add(hexring(36,39.6,3.4,16).xf(M))
    for k in range(3): Mi.add(block(-3.,3.,-2.6,2.6,38.2,41.2,'armor2',.6).xf(M@Y(k*120+60)))
    for k in range(3): Mi.add(block(-1.8,1.8,-1.9,1.9,40.6,41.8,'glowB',.3).xf(M@Y(k*120+60)))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='largeshieldgenerator',radius=83.9,height=157.,mid=(0,70.,0),scale=SC,dirt_top=10/SC)
