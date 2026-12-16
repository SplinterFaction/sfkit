"""Menlo, Fed light laser tower: a small three-feathered nest with a beaked head carrying two particle gatlings on its cheeks."""
from fed_def_kit import *
SC=.42
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    for p in nest(3,14.6,3.2,60,34): base.add(p)
    base.add(neck([(3.9,7.4),(7.5,6.6),(8.2,5.6),(16.5,4.3),(17.2,5.),(19.4,5.)],['armor2','armor2','armor','armor2','armor2']))
    for p in petals(3,4.7,12.8,3.2,16.6,6.2,2.6,60,1.8): base.add(p)
    for a in(0,120,240):                                                               # small light boxes in the notches
        base.add(block(-2.,2.,3.,5.,10.4,13.2,'armor2',.4).xf(Y(a))); base.add(block(-1.4,1.4,4.4,5.25,12.6,13.3,'glowO',.15).xf(Y(a)))
    base.add(ring(5.,.6).xf(t=(0,19.4,0)))
    T=base.child('turret1',(0,20.5,0))
    T.add(beakhouse(4.4,4.6,6.,-.5,4.6))
    T.both(block(3.4,5.,.5,8.2,-3.4,3.,lambda n,p:'armor2' if n[1]<.5 else 'armor',.6))
    T.add(block(-2.6,2.6,.4,3.6,-7.,-3.8,'armor2',.6)); T.add(block(-1.9,1.9,1.2,2.8,-7.2,-6.9,'heat',.15))
    B=T.child('barrel1',(0,6.,0))
    B.add(lathe([(-5.6,1.1),(5.6,1.1)],['metal'],'x',10))
    pod=block(-2.4,2.4,-2.5,2.5,-6.,2.4,lambda n,p:'team' if n[1]>.5 else('armor2' if n[2]<-.5 else 'armor'),.8)
    B.add(pod,[(7.8,0,0),(-7.8,0,0)])
    col=lathe([(2.2,2.2),(2.6,2.3),(2.6,1.6)],['amber','dark'],'z',12,(False,False)); B.add(col,[(7.8,0,0),(-7.8,0,0)])
    L=18.; G=gatling(L,1.9)
    for k,x in((1,7.8),(2,-7.8)):
        S=B.child('spin1_%d'%k,(x,0,2.6))
        for part,at in G: S.add(part,at)
    for k,x in((1,7.8),(2,-7.8)): B.child('flare1_%d'%k,(x,0,2.6+L+.3))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedmenlo',radius=25.,height=33.,mid=(0,16.,0),scale=SC,dirt_top=24,palette=FED)
