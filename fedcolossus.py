"""Colossus, Federation destroyer: an H. A long spine hull with a hawk prow, four separate pontoons at the corners,
open water between them. Three plasma cannons across the bow, a raised bridge deck over the water amidships carries
two cluster rocket boxes, a four-barrel anti-air phalanx on the stern."""
from shipkit import *
SC=.5; WL=1.2

def cannon(base,n,x,z,deck):
    base.add(ring(5.,.7).xf(t=(x,deck,z)))
    T=base.child('turret%d'%n,(x,10.4,z))
    T.add(gunhouse([(-4.2,-5.4),(4.2,-5.4),(5.,.5),(3.2,5.),(-3.2,5.),(-5.,.5)],0,4.,'armor','armor',.7,.9))
    T.both(block(3.4,5.,1.,4.6,-4.2,1.6,lambda n,c:'team' if n[1]>.5 else 'armor2',.4))
    B=T.child('barrel%d'%n,(0,5.,0))
    B.add(lathe([(-3.5,1.4),(3.5,1.4)],['metal'],'x',10))
    B.add(stack([(-2.2,-1.8),(2.2,-1.8),(2.6,0),(1.9,1.9),(-1.9,1.9),(-2.6,0)],[(-3.,.5),(-2.2,0),(3.2,0),(4.,.5)],'armor2','z'))
    S=B.child('slide%d'%n,(0,0,0))
    S.add(barrel(3.,13.,.95,'glowO',True,10))
    for z in(9.,11.):S.add(lathe([(z,1.5),(z+.8,1.5)],['glowO'],'z',10))
    S.child('flare%d'%n,(0,0,16.4))

def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    # spine
    base.add(hull([(-47,5.,4.6,3.,9.,.6),(-40,7.,6.4,4.2,9.4,0),(8,7.6,6.8,4.5,9.8,0),(28,6.,4.8,2.8,10.3,0),(39,3.4,2.2,1.,10.9,.6),(47,.7,.3,.15,11.5,2.2)],WL,deck='armor',side='armor'))
    base.both(slabon([(1.,10.4,40),(3.,10.2,36),(5.4,9.9,20),(1.,9.95,20)],.6,.35,'team','armor2'))
    base.both(slabon([(1.,9.6,-30),(5.2,9.6,-30),(5.6,9.55,-44),(1.,9.3,-44)],.4,.3,'armor2'))
    # four pontoons, raked bows, team decks
    PX=29.5
    for s in(1,-1):
        base.add(hull([(-1.,5.,4.4,3.,9.,.8),(5,8.4,7.4,4.6,9.6,.1),(20,8.4,7.2,4.4,9.8,.1),(31,5.8,4.4,2.4,10.1,.4),(40,2.2,1.2,.5,10.5,1.4),(44.5,.5,.2,.1,10.8,2.6)],WL,x=PX*s,deck='team',side='armor'))
        base.add(hull([(-46.5,5.4,4.8,3.,8.8,.8),(-41,7.8,7.,4.4,9.3,.1),(-22,7.8,7.,4.4,9.4,.1),(-15,5.6,4.4,2.6,9.3,.5),(-11,1.6,.8,.3,8.9,1.6)],WL,x=PX*s,deck='team',side='armor'))
        base.add(tower([(PX*s-4.4,-45.),(PX*s+4.4,-45.),(PX*s+5.,-37.),(PX*s+2.6,-29.),(PX*s-2.6,-29.),(PX*s-5.,-37.)],9.,12.2,(.8,-.6,0),top='armor',side=lambda n,p:'armor2' if n[2]<-.5 else 'armor',c=.5))
        base.add(slabon([(PX*s-2.8,12.2,-43.4),(PX*s+2.8,12.2,-43.4),(PX*s+2.8,12.2,-38.5),(PX*s-2.8,12.2,-38.5)],.3,.15,'heatgrille'))
    # front arms: two stepped feathers from spine to the bow pontoons, water between
    f=lambda a,b,c,e,y,m:base.both(plate([(6.5,a),(22.,b),(22.,c),(6.5,e)],y-1.4,y,m,.4))
    f(19.,14.,7.,12.5,9.6,'armor'); f(8.,4.,.2,3.,9.2,'armor2')
    # bridge deck: a raised wing over open water amidships, resting on the spine and the rear pontoons
    W=[(-24.,-12.5),(-10,-8.5),(10,-8.5),(24.,-12.5),(24.,-21.5),(10,-25),(-10,-25),(-24.,-21.5)]
    base.add(plate(W,11.8,14.4,'armor',.45))
    for s in(1,-1):
        base.add(block(min(s*16,s*19),max(s*16,s*19),8.,12.,-21,-13,'armor2',.6))
        base.add(slabon([(s*18.,14.4,-12.),(s*23.4,14.4,-13.4),(s*23.4,14.4,-20.8),(s*18.,14.4,-22.4)],.35,.25,'team','armor2'))
    T=[(-5.,-23),(5.,-23),(5.4,-17),(4.,-11.5),(-4.,-11.5),(-5.4,-17)]
    base.add(tower(T,14.4,18.4,(.5,-.3,0),top='armor',side=lambda n,p:'armor2' if n[2]<-.5 else 'armor',c=.5))
    T2=[(-4.,-21.6),(4.,-21.6),(4.4,-17),(3.2,-13.4),(-3.2,-13.4),(-4.4,-17)]
    base.add(tower(T2,18.4,23.,(.9,-.6,0),top='team',side=lambda n,p:'armor2' if n[2]<-.5 else 'armor',band=(19.8,21.2),c=.5))
    for p in mast(0,22.8,-19.,8.,((.6,3.),(.84,1.8))): base.add(p)
    for q in dish(PX,12.2,-34,1.8,30,180): base.add(q)
    for q in dish(-PX,12.2,-34,1.8,30,180): base.add(q)
    base.both(waterjet(3.,4.4,-48.5,1.8)); base.both(waterjet(PX,4.4,-48,1.6))
    # 1-3: plasma cannons across the bow
    cannon(base,1,26.3,11.7,9.7); cannon(base,2,0,11.7,9.7); cannon(base,3,-26.3,11.7,9.7)
    # 4,5: cluster rocket boxes on the bridge deck wings
    for n,x in((4,13.2),(5,-13.2)):
        base.add(ring(4.2,.5).xf(t=(x,14.4,-17.3)))
        T4=base.child('turret%d'%n,(x,14.9,-17.3))
        T4.add(gunhouse([(-3.,-3.4),(3.,-3.4),(3.6,0),(2.6,3.),(-2.6,3.),(-3.6,0)],0,2.2,'armor2','armor2',.4,.4))
        T4.both(block(2.4,3.4,1.,6.2,-2.6,1.2,'armor2',.35))
        B4=T4.child('barrel%d'%n,(0,5.2,-1.2)); B4.add(lathe([(-3.,.9),(3.,.9)],['metal'],'x',8))
        B4.add(block(-2.3,2.3,-2.5,2.6,-4.2,6.6,lambda n,c:'team' if n[1]>.5 else 'armor',.6))
        tb=lathe([(6.4,.9),(7.,.9),(7.,.62),(6.5,.5)],['dark','dark','glowR'],'z',8,(False,True))
        P=[(1.15,1.2),(-1.15,1.2),(1.15,-1.1),(-1.15,-1.1)]
        B4.add(tb,[(a,b,0) for a,b in P])
        for i,(a,b) in enumerate(P): B4.child('flare%d_%d'%(n,i+1),(a,b,7.3))
    # 6: anti-air phalanx on the stern
    Z=-38.7; base.add(ring(4.6,.6).xf(t=(0,9.8,Z)))
    T6=base.child('turret6',(0,10.4,Z))
    T6.add(gunhouse([(-3.8,-4.),(3.8,-4.),(4.4,0),(3.,3.6),(-3.,3.6),(-4.4,0)],0,2.6,'armor2','armor2',.5,.5))
    T6.both(block(3.2,4.4,1.4,8.2,-2.8,1.8,lambda n,c:'team' if n[1]>.5 else 'armor',.4))
    B6=T6.child('barrel6',(0,6.6,0)); B6.add(lathe([(-3.6,.9),(3.6,.9)],['metal'],'x',8))
    B6.add(lathe([(-3.4,2.),(-2.6,2.9),(2.2,2.9),(3.,2.2)],['dark','armor','armor2'],'z',12))
    for q in dish(0,2.6,-1.5,1.4,20,180): B6.add(q)
    P=[(1.45,1.35),(-1.45,1.35),(1.45,-1.25),(-1.45,-1.25)]
    for i,(a,b) in enumerate(P):
        S=B6.child('slide6_%d'%(i+1),(a,b,0))
        S.add(lathe([(2.8,.55),(10.,.55),(10.,.75),(11.,.75),(11.,.45),(10.5,.3)],['metal','dark','dark','metal','glowO'],'z',8,(False,True)))
        S.child('flare6_%d'%(i+1),(0,0,11.3))
    base.child('wake',(0,0,-46))
    for x in(PX,-PX): d('text','base',(x,10.,28),(0,1,0),(0,0,1),5.,3.8,False,text='31')
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedcolossus',radius=58.1203727722168,height=32.,mid=(0,12.654345512390137,0),scale=SC,dirt_top=0,palette=FED)
