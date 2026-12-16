"""Stinger, Fed light anti-air: four-feathered nest, a beaked head with a big search radar dish at its back and two
ammo cradles that each carry a staggered pair of long flak cannons."""
from fed_def_kit import *
SC=.42
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    for p in nest(4,14.6,3.2,45,24): base.add(p)
    base.add(neck([(3.9,6.6),(7.,6.),(7.8,5.),(17.,3.8),(17.6,4.6),(19.,4.6)],['armor2','armor2','armor','armor2','armor2']))
    for p in petals(4,4.4,12.6,3.2,15.,4.6,2.2,45,1.7): base.add(p)
    for a in(0,90,180,270): base.add(block(-1.4,1.4,3.,4.6,10.6,12.8,'armor2',.35).xf(Y(a))); base.add(block(-.9,.9,3.9,4.85,12.2,12.9,'glowO',.12).xf(Y(a)))
    base.add(ring(4.6,.6).xf(t=(0,19.,0)))
    T=base.child('turret1',(0,20.1,0))
    T.add(beakhouse(4.2,5.,5.6,-.4,4.2))
    T.both(block(2.6,4.4,.4,8.,-2.8,2.8,lambda n,p:'armor2' if n[1]<.5 else 'armor',.5))
    # search radar on a post at the back
    T.add(block(-1.6,1.6,1.,4.,-9.4,-4.,'armor2',.4)); T.add(lathe([(3.,1.1),(11.,.8)],['dark'],n=8,caps=(False,True)).xf(t=(0,0,-8.4)))
    q=(0,12.6,-9.2); R=rot('x',-68)
    dsh=lathe([(-.8,.9),(0,1.8),(1.6,5.),(1.9,5.),(.5,1.5)],['armor2','armor','armor2','team'],'z',16,(True,True),smooth=False)
    T.add(dsh.xf(R,q)); T.add(lathe([(0,.3),(3.4,.2)],['dark'],'z',6,(False,True)).xf(R,q))
    T.add(lathe([(3.2,.55),(4.,.55)],['glowO'],'z',6).xf(R,q))
    B=T.child('barrel1',(0,6.9,0))
    B.add(lathe([(-5.8,1.),(5.8,1.)],['metal'],'x',10))
    cr=stack([(-6.4,-1.6),(1.8,-1.6),(3.6,1.4),(3.6,7.4),(1.,8.4),(-5.6,8.4),(-6.4,6.)],[(5.4,.3),(5.8,0),(10.6,0),(11.,.4)],lambda n,p:'team' if n[1]>.5 else('armor2' if n[2]<-.3 else 'armor'),'x')
    B.add(cr); B.add(cr.mirror())
    G=barrel(-1.,16.5,.62,'glowO',True,8)
    for k,(x,y) in enumerate(((7.2,6.2),(-7.2,6.2),(9.6,2.6),(-9.6,2.6)),1):
        S=B.child('slide1_%d'%k,(x,y,3.)); S.add(G); S.child('flare1_%d'%k,(0,0,15.8))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedstinger',radius=27.,height=43.,mid=(0,18.,0),scale=SC,dirt_top=24,palette=FED)
