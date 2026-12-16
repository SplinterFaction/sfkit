"""Warlord, Loz heavy cruiser: a cross. A thick ram-bowed centre hull carries three long plasma guns, the middle one
raised to fire over the others; two armoured shell pods on short arms carry the purple lightning cannons,
with open water between pods and hull. Command tower on the port pod, sensor mast on the starboard one."""
from shipkit import *
SC=.5; WL=1.2
XP=36.                          # pod centre line

def plasma(base,n,Z,Y,L,back=7.4):
    T=base.child('turret%d'%n,(0,Y,Z))
    T.add(gunhouse([(-5.2 if back>6 else -4.,-back),(5.2 if back>6 else 4.,-back),(6.4,-2.6),(5.,4.6),(-5.,4.6),(-6.4,-2.6)],0,5.2,top='armor',side='armor',c=.9,sl=1.2))
    T.both(block(4.4,6.2,1.6,5.8,-back+1.4,1.4,'armor2',.5)); T.add(block(-2.8,2.8,5.,6.2,-back+.6,-back+3.6,'armor2',.4))
    T.add(lathe([(5.,.9),(5.9,.9)],['glowO'],'y',8).xf(t=(3.4,0,-2.6)))
    B=T.child('barrel%d'%n,(0,5.2,1.2)); B.add(lathe([(-3.6,1.7),(3.6,1.7)],['metal'],'x',10))
    B.add(stack([(-2.2,-2.),(2.2,-2.),(2.6,0),(2,2.2),(-2,2.2),(-2.6,0)],[(-3.2,.6),(-2.4,0),(3.,0),(4.,.6)],lambda n,c:'team' if n[1]>.4 else 'armor2','z'))
    S=B.child('slide%d'%n,(0,0,0))
    S.add(barrel(3.4,L,1.05,'glowO',True,10,'metal',.28))
    for z in(3.4+L*.2,3.4+L*.45): S.add(lathe([(z,1.75),(z+1.,1.75)],['armor2'],'z',10))
    S.child('flare%d'%n,(0,0,3.4+L+.4))

def lightning(base,n,X,Z,Y=14.3):
    s=1 if X>0 else -1
    T=base.child('turret%d'%n,(X,Y,Z))
    T.add(lathe([(0,4.4),(1.4,4.6),(3.,4.),(4.,2.8)],['armor2','armor','armor'],'y',14,(False,True)))
    T.both(block(2.6,3.8,1.,5.6,-2.,2.4,'armor2',.4))
    B=T.child('barrel%d'%n,(0,4.,0)); B.add(lathe([(-3.,1.),(3.,1.)],['metal'],'x',8))
    B.add(lathe([(-3.4,1.4),(-2.6,2.4),(2.2,2.4),(3.2,1.6)],['armor2','team','armor2'],'z',10,(True,True)))
    B.add(lathe([(2.6,.7),(14.4,.5),(14.4,.95),(15.8,.95),(15.8,.5),(15.2,.3)],['metal','dark','dark','metal','glowP'],'z',8,(False,True)))
    for z in(4.6,6.6,8.6,10.6):
        B.add(lathe([(z,1.9),(z+.7,1.9)],['glowP'],'z',10))
    for a in(90,210,330):
        c=np.radians(a); B.add(beam((1.6*np.cos(c),1.6*np.sin(c),3.),(1.*np.cos(c),1.*np.sin(c),13.6),.5,.5,'armor2'))
    B.child('flare%d'%n,(0,0,16.2))

def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    # centre hull: thick, ram bow
    base.add(hull([(-42.7,9.,8.4,6.,10.,1.),(-36,11.6,11.,7.5,10.6,.2),(10,12.,11.4,7.5,11,0),(26,10.6,9.6,6.,11.4,0),(36,6.6,5.4,3.,11.8,.5),(42.7,1.,.4,.2,12.2,2.4)],WL,deck='armor',side='armor',boot='armor2'))
    # team deck strip and the step up to the middle gun
    base.both(slabon([(4.,11.,-38.),(9.8,11.,-36.),(9.8,11.,8.),(8.6,11.4,26.),(4.,11.8,36.)],.4,.25,'team','armor2'))
    base.add(tower([(-7.,-8.5),(7.,-8.5),(8.4,-4.),(8.4,4.),(7,7.5),(-7,7.5),(-8.4,4.),(-8.4,-4.)],11,16.6,(.6,0,0),top='armor2',side='armor2',c=.6))
    # hoops between the guns, low enough for the barrels to pass over
    for z in(-12.,12.):
        o=[(-12.6,4.),(-11.4,4.),(-11.6,10.4),(-6.,12.6),(6.,12.6),(11.6,10.4),(11.4,4.),(12.6,4.),(12.8,11.),(7.,14.2),(-7.,14.2),(-12.8,11.)]
        base.add(stack(o,[(z-1.6,.3),(z-1.2,0),(z+1.2,0),(z+1.6,.3)],lambda n,c:'team' if n[1]>.5 else 'armor2','z'))
    # arms and pods
    for s in(1,-1):
        base.add(plate([(s*10.,-25.),(s*25.,-27.),(s*25.,-3.),(s*10.,-5.)],7.6,10.6,'armor',.5))
        base.add(hull([(-31,6.,5.4,3.4,10.,1.),(-27,10.6,10.,6.4,10.8,.2),(-6,12.4,11.8,7.2,11.2,0),(3,11.,10.,6.,11.2,.2),(13,2.,1.,.5,10.6,1.8)],WL,x=s*XP,deck='armor',side='armor',boot='armor2'))
        # shell plates over the pod, team, overlapping like a crab's back
        for z0,z1,w in((-29.,-17.5,9.6),(-19.,-6.5,10.8),(-8.,4.,9.8)):
            q=[(s*(XP-w),z0+1.),(s*(XP+w),z0+1.),(s*(XP+w-.6),z1),(s*XP,z1+3.),(s*(XP-w+.6),z1)]
            base.add(plate(q,11.,12.6,'team',.5,side='armor'))
        base.add(ring(5.,.7).xf(t=(s*28.7,12.6,-13.4)))
        base.add(waterjet(s*XP,4.6,-33.4,2.4))
        for k in(-1,1): base.add(block(s*XP+k*6.-1.,s*XP+k*6.+1.,10.6,11.6,8.,10.,'dark',.2))
    # port pod: command tower outboard of the lightning gun's arc
    base.add(tower([(42.4,-31.),(47.4,-30.4),(47.8,-24.),(45.,-21.6),(43.,-24.4)],12.4,25.,(.6,-.3,0),top='team',side='armor',band=(20.6,22.),c=.6))
    for p in mast(45.2,24.6,-27.,7.,((.55,2.4),(.8,1.4))): base.add(p)
    # starboard pod: sensor block and dish
    base.add(tower([(-42.4,-31.),(-47.4,-30.4),(-47.8,-24.),(-45.,-21.6),(-43.,-24.4)],12.4,17.,(.6,0,0),top='armor2',side='armor2',c=.5))
    for q in dish(-45.2,17.,-27.,2.4,35,200): base.add(q)
    # stern of the centre hull: drives
    base.add(tower([(-7.,-42.),(7.,-42.),(8.4,-38.),(-8.4,-38.)],10.,12.4,(.5,0,0),top='armor2',side='armor2'))
    base.both(slabon([(1.,12.4,-41.4),(6.,12.4,-41.4),(6.4,12.4,-38.6),(1.,12.4,-38.6)],.25,.1,'heatgrille'))
    base.both(waterjet(5.4,4.8,-44.4,2.4))
    # guns: front and rear low, middle raised
    for Z in(-23.6,23.6): base.add(ring(6.4,.8).xf(t=(0,12.6,Z)))
    base.add(ring(5.6,.8).xf(t=(0,16.6,0)))
    plasma(base,1,0.,17.2,14.4,5.6); plasma(base,2,-23.6,13.4,11.); plasma(base,3,23.6,13.4,12.)
    lightning(base,4,28.7,-13.4); lightning(base,5,-28.7,-13.4)
    base.child('wake',(0,-2.7,-40.))
    for x in(41.8,-41.8): d('text','base',(x,12.6,-11.),(0,1,0),(0,0,1),4.6,3.4,False,text='W7')
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozwarlord',radius=54.62118148803711,height=26.,mid=(0,9.,0),scale=SC,dirt_top=0)
