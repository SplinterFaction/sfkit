"""Immolator, Fed medium cannon tower: six feathers wrap a tall stalk like a closed tulip; on top a beaked head with two
long plasma cannons on recoiling mantlets."""
from fed_def_kit import *
SC=.42
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    for p in nest(6,29.,5.,30,20,.8,1.): base.add(p)
    base.add(neck([(5.8,13.),(10.,12.),(11.,10.6),(30.,8.6),(31.,9.6),(33.4,9.6),(34.4,8.4),(46.,7.),(47.,9.2),(50.4,10.4),(51.6,9.4)],
                  ['armor2','armor2','armor','armor2','amber','armor2','armor','armor2','armor2','armor2']))
    for p in petals(6,9.4,25.5,5.,40.,9.,3.4,30,2.6,.8): base.add(p)
    for a in range(0,360,60):                                                         # cable ducts in the gaps
        for p in pipe([(0,5.6,24.),(0,5.6,20.5),(0,9.,15.5),(0,18.,12.4)],1.3,'metal',8,(False,True),'amber'): base.add(p.xf(Y(a)))
        base.add(block(-2.6,2.6,4.6,7.2,23.4,27.2,'armor2',.5).xf(Y(a))); base.add(block(-1.8,1.8,5.4,6.8,27.,27.5,'glowO',.15).xf(Y(a)))
    base.add(ring(9.,.8).xf(t=(0,51.6,0)))
    T=base.child('turret1',(0,53.2,0))
    T.add(beakhouse(8.4,9.,11.,-1.,7.6,sl=1.4,c=.9))
    T.both(block(6.4,8.6,.8,12.4,-5.,5.,lambda n,p:'armor2' if n[1]<.5 else 'armor',.7))
    T.add(block(-5.,5.,.5,6.,-13.,-8.,'armor2',.8)); T.add(block(-3.6,3.6,1.8,4.8,-13.3,-12.8,'heat',.2))
    T.add(block(-1.2,1.2,7.,9.6,-2.,7.,'armor',.5))
    B=T.child('barrel1',(0,9.,0))
    B.add(lathe([(-9.,1.8),(9.,1.8)],['metal'],'x',12))
    man=stack([(-9.,-4.),(3.,-4.),(6.,-1.5),(6.,2.5),(3.5,5.),(-7.,5.),(-9.,2.5)],[(9.,.4),(9.6,0),(17.,0),(17.6,.5)],lambda n,p:'team' if n[1]>.5 else('armor2' if n[2]<-.3 else 'armor'),'x')
    B.add(man); B.add(man.mirror())
    G=plasma(-2.,46.,1.55,'glowO',3)
    for k,x in((1,13.3),(2,-13.3)):
        S=B.child('slide1_%d'%k,(x,.5,4.)); S.add(G); S.child('flare1_%d'%k,(0,0,44.4))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedimmolator',radius=64.1,height=99.,mid=(0,50.,0),scale=SC,dirt_top=24,palette=FED)
