"""Executioner, Loz destroyer: two long armoured slabs with a glowing slot between them and a spear nose pushed out ahead.
Two red beam cannons stand on each slab for broadsides, a narrow bridge tower rises over the slot between their arcs,
and a stubby twin torpedo mortar sits on the nose."""
from shipkit import *
SC=.5; WL=1.2
XS=12.5                         # slab centre line

def beamgun(base,n,X,Z,Y=12.1):
    """beam cannon: low wedge house, coil block, long emitter that recoils"""
    T=base.child('turret%d'%n,(X,Y,Z))
    T.add(gunhouse([(-3.8,-5.),(3.8,-5.),(4.6,-1.4),(3.4,3.4),(-3.4,3.4),(-4.6,-1.4)],0,4.4,top='team',side='armor2',c=.7,sl=1.))
    T.both(block(2.6,4.,2.,6.6,-3.,1.8,'armor2',.5))
    B=T.child('barrel%d'%n,(0,6.3,0))
    B.add(lathe([(-3.,1.2),(3.,1.2)],['metal'],'x',10))
    B.add(stack([(-2.,-1.5),(2.,-1.5),(2.3,0),(1.6,1.8),(-1.6,1.8),(-2.3,0)],[(-3.6,.5),(-3.,0),(3.4,0),(4.2,.5)],lambda n,c:'team' if n[1]>.4 else 'armor','z'))
    S=B.child('slide%d'%n,(0,0,0))
    S.add(lathe([(3.6,.95),(11.6,.75),(11.6,1.15),(13.4,1.15),(13.4,.7),(12.6,.45)],['metal','dark','dark','metal','glowR'],'z',10,(False,True)))
    for z in(5.4,7.4,9.4): S.add(lathe([(z,1.25),(z+.9,1.25)],['glowR' if z==7.4 else 'armor2'],'z',10))
    S.child('flare%d'%n,(0,0,13.8))

def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    # the two slabs
    for s in(1,-1):
        base.add(hull([(-48,7.6,7.2,4.6,8.8,1.),(-44,9.4,8.8,5.8,9.6,.2),(8,9.4,8.8,5.8,10,0),(20,8.4,7.6,4.6,10,.2),(30.5,1.4,.7,.3,9.4,1.8)],WL,x=s*XS,deck='armor',side='armor',boot='armor2'))
        # team strip down each slab
        base.add(slabon([(s*5.4,10,-44.5),(s*10.,10,-44.5),(s*10.,10,22.),(s*7.6,10,26.),(s*5.4,10,22.)],.35,.25,'team','armor2'))
        # broadside sponsons: armoured bulges outboard of each gun
        for z in(-32,0):
            base.add(stack(ccw([(s*20.5,z-9),(s*24.6,z-7),(s*26,z-2.5),(s*26,z+3),(s*24.4,z+6.5),(s*20.5,z+8)]),[(1.6,.6),(2.6,0),(8.4,0),(9.8,1.)],lambda n,c:'armor2' if n[1]<.5 else 'team','y'))
            for k in(-1,1): base.add(block(min(s*24.9,s*25.5),max(s*24.9,s*25.5),4.,8.,z+k*2.2-.5,z+k*2.2+.5,'dark',.15))
        # armour ribs on the slab walls between the sponsons, the Loz hoops
        for z in(-45.,-16.,16.):
            base.add(stack(ccw([(s*20.6,z-1.4),(s*22.6,z-1.1),(s*22.9,z+.9),(s*20.6,z+1.4)]),[(2.4,.3),(3.,0),(10.,0),(10.6,.5)],lambda n,c:'armor2' if n[1]<.5 else 'team','y'))
    # spear nose ahead of the slabs, carries the mortar
    base.add(hull([(6,6.2,5.6,3.6,8.4,0),(22,7.,6.2,4.,8.,0),(31,6.6,5.8,3.6,8.,0),(38,5.2,4.4,2.6,8.4,.4),(48,.8,.4,.2,7.8,2.)],WL,deck='armor',side='armor2',boot='armor2'))
    base.both(slabon([(1.,8.6,32.),(4.6,8.6,32.),(3.2,8.4,40.),(1.,8.4,44.)],.35,.2,'team','armor2'))
    # glowing slot between the slabs, crossed by ribs
    base.add(plate([(-3.,-45),(3.,-45),(3.,13),(-3.,13)],7.4,8.4,'glow',.2))
    for z in(-40.5,-25.5,-5.,6.):
        base.add(stack([(-5.,9.6),(5.,9.6),(5.,11.4),(3.2,13.4),(-3.2,13.4),(-5.,11.4)],[(z-.9,.25),(z-.65,0),(z+.65,0),(z+.9,.25)],lambda n,c:'armor2','z'))
    # bridge: narrow tall tower over the slot between the gun arcs
    base.add(tower([(-6.5,-23.5),(6.5,-23.5),(7.5,-19),(7.5,-12),(5,-9),(-5,-9),(-7.5,-12),(-7.5,-19)],9.6,13.6,(.6,0,0),top='armor2',side='armor2'))
    base.add(tower([(-3.3,-19.6),(3.3,-19.6),(3.6,-15.2),(0,-11.4),(-3.6,-15.2)],13.4,22.,(.6,-1.2,0),top='armor2',side='armor',band=(18.6,19.8),c=.5))
    base.add(stack([(-20.4,21.6),(-14.4,21.6),(-16.2,23.),(-20.8,24.2)],[(-.45,0),(.45,0)],lambda n,p:'team','x'))
    for p in mast(0,21.6,-19.,8,((.55,2.4),(.8,1.4))): base.add(p)
    for q in dish(0,13.6,-21.6,1.2,30,180): base.add(q)
    # stern: drives in each slab
    for s in(1,-1):
        base.add(waterjet(s*XS,4.6,-50.4,2.4))
        base.add(slabon([(s*8.5,10.2,-43.),(s*16.5,10.2,-43.),(s*16.5,10.2,-38.5),(s*8.5,10.2,-38.5)],.3,.12,'heatgrille'))
    # guns
    for n,X,Z in((1,12,-32),(2,12,0),(3,-12,-32),(4,-12,0)):
        base.add(plate([(X-5.6,Z-5.6),(X+5.6,Z-5.6),(X+6.6,Z),(X+5.6,Z+5.6),(X-5.6,Z+5.6),(X-6.6,Z)],10,11.4,'armor2',.4))
        base.add(ring(5.,.7).xf(t=(X,11.4,Z)))
        beamgun(base,n,X,Z)
    # 5: torpedo mortar, short fat twin tubes
    Z=27.2; base.add(ring(4.6,.6).xf(t=(0,8.,Z)))
    T=base.child('turret5',(0,8.6,Z)); T.add(gunhouse([(-3.6,-4.),(3.6,-4.),(4.4,0),(3.,3.6),(-3.,3.6),(-4.4,0)],0,3.6,top='team',side='armor',c=.6,sl=.8))
    B=T.child('barrel5',(0,6.9,0)); B.add(lathe([(-3.4,1.3),(3.4,1.3)],['metal'],'x',10)); B.add(block(-2.6,2.6,-1.8,2.,-3.,2.,'armor2',.5))
    tb=lathe([(0,1.55),(8.4,1.55),(8.4,1.95),(10.8,1.95),(10.8,1.3),(9.4,1.1)],['armor','armor2','armor2','metal','glowO'],'z',10,(True,True))
    B.add(tb,[(1.7,0,0),(-1.7,0,0)])
    B.child('flare5',(0,0,11.4))
    base.child('wake',(0,-3.5,-45))
    for x in(15.5,-15.5): d('text','base',(x,10.36,-14.),(0,1,0),(0,0,1),5.,3.6,False,text='X2')
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozexecutioner',radius=56.232059478759766,height=28.,mid=(0,7.0280680656433105,0),scale=SC,dirt_top=0)
