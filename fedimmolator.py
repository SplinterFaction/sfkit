"""Immolator, Fed medium cannon tower: six feathers wrap a tall stalk like a closed tulip; on top a beaked head with two
long plasma cannons on recoiling mantlets."""
from fed_def_kit import *
SC=.42
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    for p in nest(6,29.,5.,30,20,.8,1.): base.add(p)
    base.add(neck([(5.8,13.),(10.,12.),(11.,10.6),(30.,8.6),(31.,9.6),(33.4,9.6),(34.4,8.4),(46.,7.),(47.,9.2),(50.4,10.4),(51.6,9.4)],
                  ['armor2','armor2','armor','armor2','amber','armor2','armor','armor2','armor2','armor2']))
    for p in petals(3,9.4,25.5,5.,40.,9.,3.4,30,2.6,lean=.8): base.add(p)
    for p in petals(3,9.4,25.5,5.,40.,9.,3.4,90,2.6,'armor',lean=.8): base.add(p)
    for a in range(0,360,60):                                                         # cable ducts in the gaps
        for p in pipe([(0,5.6,24.),(0,5.6,20.5),(0,9.,15.5),(0,18.,12.4)],1.3,'metal',8,(False,True),'amber'): base.add(p.xf(Y(a)))
        base.add(block(-2.6,2.6,4.6,7.2,23.4,27.2,'armor2',.5).xf(Y(a))); base.add(block(-1.8,1.8,5.4,6.8,27.,27.5,'glowO',.15).xf(Y(a)))
    base.add(ring(9.,.8).xf(t=(0,51.6,0)))
    T=base.child('turret1',(0,53.2,0))
    T.add(beakhouse(10.,11.,14.,.1,8.,sl=1.6,c=1.))
    T.both(block(7.6,10.,.8,13.6,-6.,6.,lambda n,p:'armor2' if n[1]<.5 else 'armor',.8))
    T.add(block(-6.,6.,.5,7.,-16.,-10.,'armor2',.9)); T.add(block(-4.4,4.4,2.,5.6,-16.3,-15.8,'heat',.2))
    T.add(stack([(-8.,8.),(10.,8.),(13.,8.6),(13.,9.6),(-8.,16.),(-10.,14.)],[(-1.2,.2),(-.9,0),(.9,0),(1.2,.2)],lambda n,p:'team' if n[1]>.3 else 'armor','x'))
    B=T.child('barrel1',(0,9.,0))
    B.add(lathe([(-10.5,2.2),(10.5,2.2)],['metal'],'x',12))
    man=stack([(-11.,-5.),(4.,-5.),(9.,-2.),(9.,3.),(5.,6.6),(-8.,6.6),(-11.,3.)],[(10.4,.4),(11.,0),(20.,0),(20.6,.5)],lambda n,p:'team' if n[1]>.5 else('armor2' if n[2]<-.3 else 'armor'),'x')
    B.add(man); B.add(man.mirror())
    G=plasma(-2.,44.,2.1,'glowO',3)
    for k,x in((1,15.5),(2,-15.5)):
        S=B.child('slide1_%d'%k,(x,1.,8.)); S.add(G); S.child('flare1_%d'%k,(0,0,42.4))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedimmolator',radius=64.1,height=99.,mid=(0,50.,0),scale=SC,dirt_top=24,palette=FED)
