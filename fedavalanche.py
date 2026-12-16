"""Avalanche, Federation tier 2 scatter artillery: a four-legged gun platform. Broad hexagonal deck between splayed legs, two long plasma cannons side by side, each on its own turret."""
from kit import *
from legs import *
SC=.5
def build():
    H=46.; base=Piece('pelvis',(0,H,0)); D=[]
    def ring(k): return ccw([(-13*k,34),(13*k,34),(29*k,20),(34*k,0),(29*k,-21),(15*k,-33),(-15*k,-33),(-29*k,-21),(-34*k,0),(-29*k,20)])
    T=base.child('torso',(0,0,0)); base.child('dirt',(0,-12,-12))
    # ---- hull
    T.add(stack(ring(1),[(-9,9),(-3,1.5),(4,0),(11,[5,4,3,3,3,4,5,4,3,3])],lambda n,c:'dark' if n[1]<-.3 else('armor' if n[1]>.2 else 'armor2'),'y'))
    T.add(lathe([(-12,13),(-8,17)],['dark'],n=12,caps=(True,False),smooth=False))
    # shoulder armour over each hip
    T.both(slabon([(13.5,10.6,29),(22.5,10.6,20.5),(25.5,10.6,14.5),(13.5,10.6,14.5)][::-1],2.6,1.2,'team','armor2'))
    T.both(slabon([(15.5,10.6,-18),(25.8,10.6,-18),(23.5,10.6,-21.5),(15.5,10.6,-27.5)][::-1],2.6,1.2,'team','armor2'))
    # nose sensor block and rear power plant
    T.add(stack([(-9,23),(9,23),(6.5,36),(-6.5,36)],[(3,0),(9.5,0),(13,[1,1.5,3,1.5])],lambda n,c:'armor2' if n[1]<.3 else 'team','y'))
    T.add(block(-4.5,4.5,5,7.6,35.5,36.8,'glow',.5))
    T.add(block(-10,10,5,17,-33,-22,lambda n,c:'armor2' if n[1]<.5 else 'armor',2))
    T.both(lathe([(0,3.2),(7,3.2),(7,2.3),(4.5,2.0)],['metal','metal','heat'],n=10).xf(t=(5.4,15.5,-27.5)))
    for x in(-17.5,17.5): T.add(lathe([(10,13.2),(12.6,13.2),(13.2,12)],['metal','amber'],n=20,caps=(False,True)),[(x,0,-2)])
    crawler(base,H,[(22,-1,17,42),(22,-1,-18,138)],r1=17,up=13,reach=37,W=12.5)
    # ---- two cannon turrets
    def tm(n,c): return 'dark' if n[1]<-.3 else('team' if n[1]>.45 else 'armor' if abs(n[0])<.8 else 'armor2')
    for i,s in((1,1),(2,-1)):
        R=T.child('turret%d'%i,(s*17.5,13.2,-2))
        R.add(stack(ccw([(-9,-13),(9,-13),(11,-6),(9,9),(-9,9),(-11,-6)]),[(.1,2),(2,0),(7,0)],'armor2','y'))
        for x in(-8.2,8.2): R.add(block(x-2,x+2,6,17.5,-7,5,tm,1.2))
        B=R.child('barrel%d'%i,(0,13,-1))
        B.add(lathe([(-10.6,2.6),(10.6,2.6)],['metal'],'x',12))
        B.add(stack([(-5.6,-4.6),(5.6,-4.6),(5.6,2.4),(3.4,5.6),(-3.4,5.6),(-5.6,2.4)],[(-13,1.6),(-11,0),(9,0),(12,1.4)],lambda n,c:'team' if n[1]>.5 else 'armor','z'))
        S=B.child('slide%d'%i,(0,0,0))
        S.add(lathe([(11.5,4.2),(17,4.2),(17,3.1),(38,2.7),(38,4.1),(40,4.5),(47,4.5),(48,3.9),(48,2.6),(45,2.1)],
              ['metal','metal','armor2','metal','dark','dark','dark','metal','glowO'],'z',12,(False,True)))
        for z in(21,26,31): S.add(lathe([(z,3.7),(z+2,3.7)],['glowO'],'z',12))
        S.child('flare%d'%i,(0,0,48.5))
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    d('vent','torso',(0,17,-25),(0,1,0),(0,0,1),7,5,False)
    return dict(root=base,decals=D,name='fedavalanche',radius=34.,height=56.,mid=(0,25,0),scale=SC,dirt_top=30,palette=FED)
