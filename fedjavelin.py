"""Javelin, Fed heavy anti-air missile tower: three feathered legs carry a nest bowl high up; in it a beaked head lifts two
open missile trays, three missiles each, purple warheads."""
from fed_def_kit import *
SC=.42
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    for p in nest(3,29.,5.,60,34,.72,1.): base.add(p)
    base.add(neck([(5.8,8.),(9.,7.4),(10.,6.),(40.,5.),(41.,6.4),(43.,6.4),(44.,5.4)],['armor2','armor2','armor','armor2','amber','armor2']))
    for z in(16.,26.): base.add(lathe([(z,6.1),(z+1.6,6.)],['amber'],n=12,caps=(False,False)))
    # three tall feathered legs from the lobes to the bowl
    for a in(60,180,300):
        R=lambda p:base.add(p.xf(Y(a)))
        R(blade([(25.,5.),(24.,16.),(19.,30.),(14.,42.),(12.6,47.)],[6.2,5.6,4.6,4.,4.4],[2.8,2.6,2.2,2,2],'team','armor2','armor',.5))
        R(block(-4.2,4.2,5.,8.6,21.,26.,'armor2',.6)); R(block(-3.,3.,6.,7.8,25.8,26.3,'glowP',.2))
        for p in pipe([(0,5.,21.),(0,8.,20.),(0,22.,15.4),(0,38.,7.4),(0,41.5,5.6)],1.2,'metal',8,(False,False),'amber'): R(p.xf(Y(60)))
    # the bowl
    base.add(lathe([(42.,6.),(44.,11.),(47.,15.),(49.,15.6),(49.6,14.6),(48.4,13.2),(48.4,8.)],['armor2','armor','armor','armor2','armor2','dark'],n=18,caps=(False,True),smooth=False))
    for p in around(6,blade([(10.,48.6),(16.2,50.2)],[3.,1.6],1.,'team','dark','armor',.3),30): base.add(p)
    base.add(ring(6.6,.7).xf(t=(0,48.4,0)))
    T=base.child('turret1',(0,50.5,0))
    T.add(beakhouse(5.,7.,8.,-1.,6.,sl=1.,c=.8))
    T.both(block(2.8,4.8,1.,16.6,-6.5,2.,lambda n,p:'armor2' if n[1]<.5 else('team' if n[1]>.6 else 'armor'),.6))
    T.add(block(-3.,3.,.5,4.6,-10.4,-6.,'armor2',.6)); T.add(block(-2.2,2.2,1.4,3.6,-10.7,-10.2,'glowP',.15))
    B=T.child('barrel1',(0,14.4,-2.6))
    B.add(lathe([(-5.4,1.5),(5.4,1.5)],['metal'],'x',10))
    tray=block(5.6,15.8,-3.6,-1.4,-7.,8.,lambda n,p:'armor2' if n[1]<.5 else 'dark',.5)
    wall=stack([(-7.,-3.6),(6.,-3.6),(9.,-1.),(9.,1.8),(5.,3.),(-5.,3.),(-7.,1.)],[(14.4,.3),(14.9,0),(16.2,0),(16.7,.4)],lambda n,p:'team' if n[1]>.5 or n[0]>.5 else('armor2' if n[2]<-.3 else 'armor'),'x')
    inner=stack([(-7.,-3.6),(4.,-3.6),(6.,-1.6),(5.,1.6),(-5.,1.6),(-7.,0.)],[(4.9,.3),(5.3,0),(6.3,0),(6.7,.3)],lambda n,p:'team' if n[1]>.5 else 'armor2','x')
    back=block(5.4,16.6,-3.6,2.8,-9.,-6.6,lambda n,p:'team' if n[1]>.5 else 'armor2',.6)
    for q in(tray,wall,inner,back): B.add(q); B.add(q.mirror())
    ms=missile(17.,1.1,'glowP')
    B.add(ms,[(x,0,-6.) for x in(8.2,10.7,13.2,-8.2,-10.7,-13.2)])
    for k,x in((1,10.7),(2,-10.7)): B.child('flare1_%d'%k,(x,0,11.4))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedjavelin',radius=48.4,height=83.,mid=(0,37.,0),scale=SC,dirt_top=24,palette=FED)
