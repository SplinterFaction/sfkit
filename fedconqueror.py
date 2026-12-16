"""Conqueror, Federation light cruiser: a long-range artillery ship shaped like a trident. A long slim centre hull runs
far ahead of two long thin floats, tied to them by three swept spars over open water. Four gun turrets in a row on the
centre line, the inner pair raised to fire over the outer pair; twin bridge towers stand on the middle spar, out of the guns' sweep."""
from shipkit import *
SC=.5; WL=1.2

def gun(base,n,z,y,deck):
    if y-deck>.7:
        base.add(stack(ccw([(-6.2,-3.),(-3.,-6.2),(3.,-6.2),(6.2,-3.),(6.2,3.),(3.,6.2),(-3.,6.2),(-6.2,3.)]),[(deck-.5,0),(y-1.4,.0),(y-.6,.6)],lambda n,c:'armor2' if n[1]<.5 else 'armor','y',(False,True)).xf(t=(0,0,z)))
    base.add(ring(4.8,.6).xf(t=(0,y-.6,z)))
    T=base.child('turret%d'%n,(0,y,z))
    T.add(gunhouse([(-4.6,-7.),(4.6,-7.),(5.5,-1.),(4.,5.),(-4.,5.),(-5.5,-1.)],0,3.8,'team','armor',.7,.9))
    T.both(block(4.4,5.6,.6,3.4,-5.6,-1.,'armor2',.35))
    T.add(block(-2.6,2.6,2.8,4.2,-7.4,-4.2,'armor2',.4))
    B=T.child('barrel%d'%n,(0,3.5,1.))
    B.add(lathe([(-3.,1.1),(3.,1.1)],['metal'],'x',8))
    B.add(stack([(-1.9,-1.5),(1.9,-1.5),(2.2,0),(1.6,1.6),(-1.6,1.6),(-2.2,0)],[(-2.,.4),(-1.4,0),(3.,0),(3.7,.45)],'armor2','z'))
    S=B.child('slide%d'%n,(0,0,0))
    S.add(barrel(2.4,11.4,.72,'glowO',True,10))
    S.add(lathe([(7.4,1.05),(8.,1.05)],['glowO'],'z',10))
    S.child('flare%d'%n,(0,0,14.1))

def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    # centre hull, long prow
    base.add(hull([(-46.5,5.4,5.,3.4,7.8,.6),(-40,7.4,6.8,4.4,8.2,0),(18,7.6,6.8,4.4,8.4,0),(34,6.6,5.2,2.8,8.6,0),(45,3.4,2.,.8,9.2,.8),(52.5,.6,.25,.1,9.8,2.4)],WL,deck='armor',side='armor'))
    base.both(slabon([(1.,9.5,51),(2.6,9.3,46),(5.,8.95,34),(6.,8.7,25),(1.,8.75,25)],.5,.3,'team','armor2'))
    base.both(slabon([(1.,8.5,-26),(5.6,8.5,-26),(6.,8.35,-33),(1.,8.35,-33)],.35,.25,'armor2'))
    base.both(slabon([(1.,8.55,26),(5.6,8.6,26),(6.,8.55,23),(1.,8.55,23)],.3,.2,'amber'))
    # floats
    FX=24.
    for s in(1,-1):
        base.add(hull([(-44.5,2.,1.8,1.,7.,.8),(-38,3.3,3.,1.8,7.6,.1),(14,3.3,3.,1.8,7.8,.1),(24,2.4,1.8,.9,7.8,.5),(31,.45,.2,.1,7.6,2.2)],WL,x=FX*s,deck='team',side='armor'))
    # spars: swept back, open water between
    for z,w,m in((-27.,4.,'armor'),(1.5,6.5,'armor2'),(24.,4.,'armor')):
        base.both(plate([(6.8,z+w*.5),(FX-2.,z-4.),(FX-2.,z-4.-w),(6.8,z-w*.5)],6.4,7.9,m,.35))
    # twin bridge towers on the middle spar, outside the guns' sweep
    for s in(1,-1):
        T=[(s*12.8,-6.),(s*19.,-7.),(s*19.,1.),(s*16.4,5.),(s*12.8,3.)]
        base.add(tower(T,7.6,13.,(.3,0,0),top='armor',side='armor2',c=.5))
        T=[(s*13.4,-5.),(s*18.4,-6.),(s*18.4,.5),(s*16.2,3.8),(s*13.4,2.)]
        base.add(tower(T,13.,19.4,(1.4,-1.,0),top='team',side=lambda n,p:'armor2' if n[2]<-.5 else 'armor',band=(15.6,17.),c=.6))
        base.add(block(min(s*18.,s*21.5),max(s*18.,s*21.5),15.,16.,-3.5,1.,'armor2',.3,'x'))
        for p in mast(s*15.8,19.2,-3.,6.,((.62,2.),)): base.add(p)
    base.add(block(-3.8,3.8,8.,10.8,-5.,3.,'armor2',.7)); base.add(slabon([(-2.6,10.8,-4),(2.6,10.8,-4),(2.6,10.8,2),(-2.6,10.8,2)],.3,.15,'heatgrille'))
    for q in dish(FX,7.6,-36,1.6,30,180): base.add(q)
    for q in dish(-FX,7.6,-36,1.6,30,180): base.add(q)
    base.both(waterjet(3.,4.2,-48,1.8)); base.both(waterjet(FX,3.8,-46,1.3))
    # four guns, inner pair raised
    gun(base,1,-40.1,9.,8.2); gun(base,2,-13.9,12.,8.3); gun(base,3,12.4,12.,8.4); gun(base,4,38.,9.8,8.6)
    base.child('wake',(0,0,-45))
    for x in(FX,-FX): d('text','base',(x,7.8,-12),(0,1,0),(0,0,1),4.4,3.4,False,text='44')
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedconqueror',radius=53.263816833496094,height=21.,mid=(0,8.96796989440918,0),scale=SC,dirt_top=0,palette=FED)
