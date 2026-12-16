"""Crusader, Federation frigate: a trimaran with a hawk's prow. Feathered decks tie two forward-raked floats to a slim
centre hull; big particle gatling on the foredeck, rocket mount on the bridge roof."""
from shipkit import *
SC=.4; WL=1.2
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    # centre hull
    base.add(hull([(-31.5,5.2,4.8,3.5,8.6,.6),(-24,7.2,6.4,4.5,9.2,0),(2,7.8,6.8,4.5,9.6,0),(16,7.2,5.4,3.2,10.2,0),(26,4.6,2.8,1.4,10.9,.6),(34,.9,.3,.15,11.6,2.2)],WL,deck='armor',side='armor'))
    base.both(slabon([(1,10.95,28.5),(4,10.75,24.6),(6.4,10.1,15.5),(1,10.1,15.5)],.7,.35,'team','armor2'))
    # floats, raked forward like talons
    for s in(1,-1):
        base.add(hull([(-27,1.9,1.8,1.,8.2,.8),(-18,3.3,2.9,1.7,9,.2),(4,3.5,3.,1.7,9.4,.2),(16,2.5,1.8,1.,9.2,.6),(27.5,.35,.2,.1,8.4,2.4)],WL,x=23.6*s,deck='team',side='armor'))
    # decks between the hulls: stepped feathers, open water fore and aft
    f=lambda a,b,c,e,y,m:base.both(plate([(6,a),(21.5,b),(21.5,c),(6,e)],y-1.5,y,m,.4))
    f(9.5,13.5,6.6,1.6,9.0,'armor'); f(.6,5.2,-1.2,-7.2,9.3,'team'); f(-8.2,-2.6,-9,-16,9.0,'armor')
    base.both(plate([(6,-20),(13.5,-18),(15.5,-25),(9.5,-30.5),(6,-28)],7.2,8.6,'armor2',.4))
    # bridge: carries the rocket mount
    T=[(-5.6,-27),(5.6,-27),(6.4,-20),(6.4,-9.5),(3.4,-5),(-3.4,-5),(-6.4,-9.5),(-6.4,-20)]
    base.add(tower(T,9,13.9,(1.1,-.6,0),side=lambda n,p:'armor2' if n[2]<-.5 else 'armor',band=(11.4,12.7),c=.6))
    base.both(block(6.2,9,10,12.4,-21,-13,'armor2',.5)); base.both(block(6.8,8.4,10.6,11.8,-21.5,-20.9,'heat',.2))
    for p in mast(0,12.5,-25.6,11,((.62,3.4),(.85,2.))): base.add(p)
    for q in dish(0,9.6,-1.5,1.5,30): base.add(q)
    base.both(waterjet(2.4,4.4,-33,1.7)); base.both(waterjet(23.6,4.4,-28.4,1.3))
    # 1: particle gatling
    Z=11.5; base.add(ring(5.2).xf(t=(0,9.7,Z)))
    T1=base.child('turret1',(0,10.3,Z))
    T1.add(stack(ccw([(-4.6,-3.6),(4.6,-3.6),(5.2,0),(4.,3.6),(-4.,3.6),(-5.2,0)]),[(0,.5),(.6,0),(2.,0),(2.6,.8)],lambda n,c:'armor2','y'))
    T1.both(stack([(-3.4,.8),(3.2,.8),(2.2,8.6),(-2.2,8.6)],[(3.5,.3),(3.9,0),(5.1,0),(5.5,.4)],lambda n,c:'team' if n[1]>.4 else 'armor','x'))
    B=T1.child('barrel1',(0,6.6,0))
    B.add(lathe([(-5.4,1.8),(-4.8,2.8),(1.5,3.2),(1.5,3.5),(3.6,3.5),(4.2,2.9)],['dark','armor','dark','amber','armor2'],'z',12)); B.add(lathe([(-3.7,1.1),(3.7,1.1)],['metal'],'x',10))
    S=B.child('spin1',(0,0,4.2)); L=19.
    g=lathe([(-.3,.62),(L-2.2,.62),(L-2.1,.8),(L,.8),(L,.5),(L-1,.35)],['metal','dark','dark','metal','glowO'],'z',7,(False,True))
    S.add(g,[(1.75*np.cos(a),1.75*np.sin(a),0) for a in np.arange(6)*np.pi/3])
    for z in(5.5,12.5): S.add(lathe([(z,2.7),(z+1.1,2.7)],['armor2'],'z',12))
    S.add(lathe([(-.3,1.),(L-3,1.)],['dark'],'z',6,(False,True)))
    B.child('flare1',(0,0,4.2+L+.3))
    # 2: rocket mount on the bridge roof
    base.add(ring(4.,.6).xf(t=(0,13.8,-15.6)))
    T2=base.child('turret2',(0,14.3,-15.6)); T2.add(gunhouse([(-3.2,-3.4),(3.2,-3.4),(3.4,1.5),(2,3.2),(-2,3.2),(-3.4,1.5)],0,3.,'armor2','armor2',.5,.5))
    B2=T2.child('barrel2',(0,4.8,0)); B2.add(block(-2.,2.,-1.8,1.8,-3.2,3,'armor2',.5))
    pod=block(1.8,6.4,-2.3,2.5,-5,5.4,lambda n,c:'team' if n[1]>.5 else 'armor',.6); B2.both(pod)
    for x in(3,5.2):
        for y in(-1.1,1.2): 
            tb=lathe([(5.2,.92),(5.75,.92),(5.75,.66),(5.3,.55)],['dark','dark','glowR'],'z',8,(False,True)); B2.add(tb,[(x,y,0),(-x,y,0)])
    B2.child('flare2_1',(4.1,0,6.2)); B2.child('flare2_2',(-4.1,0,6.2))
    base.child('wake',(0,0,-32))
    for x in(23.6,-23.6): d('text','base',(x,9.2,-7),(0,1,0),(0,0,1),5,3.6,False,text='07')          # text is never mirrored
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedcrusader',radius=43.187,height=28.,mid=(0,4.24,0),scale=SC,dirt_top=0,palette=FED)
