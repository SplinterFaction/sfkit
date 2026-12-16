"""Loz Rattlesnake, flak tower: a slim abdomen held up by three huge spider legs, a tall open cradle on top
and a long flak gun balanced on it, heavy muzzle brake in front and a segmented rattle tail behind."""
from loz_def_kit import *
SC=.42
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(hexa(11.6),2.6,top='armor2',c=.6,foot=.8))
    for a in(0,120,240):                                                                 # three tall spider legs, one forward
        for p in spiderleg((30.,6.6),(39.,12.6),(0,16.2),3.0): base.add(p.xf(Y(a)))
        base.add(block(-2.6,2.6,27.6,33.,4.6,8.,'armor2',.6).xf(Y(a)))
        base.add(block(-2.,2.,2.,8.,7.2,10.6,lambda n,p:'team' if n[1]>.5 else 'armor2',.5).xf(Y(a)))
    for p in column((9.,8.2,7.6,7.,6.6),(2.2,11.,19.8,28.2,36.8,45.4)): base.add(p)
    base.add(stack(hexa(7.8,False),[(45.,1.),(45.8,0),(49.8,0),(50.8,.6)],lambda n,p:'dark' if n[1]<-.3 else('amber' if n[1]>.5 else 'armor2'),'y',(False,True)))
    for a in(60,180,300):                                                                # amber ammo feed cells between the legs
        base.add(block(-1.4,1.4,12.,26.,6.6,8.4,lambda n,p:'glowO' if n[2]>.9 else 'armor2',.4,'y').xf(Y(a)))
    T=base.child('turret1',(0,51.7,0))
    T.add(lathe([(-.8,8.4),(0,8.4),(.5,8.)],['dark','armor2'],n=14,caps=(False,True)))
    T.add(stack([(-5.,-3.6),(5.,-3.6),(8.8,-1.),(8.8,4.),(5.6,9.4),(-5.6,9.4),(-8.8,4.),(-8.8,-1.)],[(0,.3),(.9,0),(2.2,0),(3.,.6)],lambda n,p:'dark' if n[1]<-.3 else('team' if n[1]>.5 else 'armor2'),'y'))
    cheek=stack([(-7.,0),(2.,0),(2.6,9.),(.4,20.6),(-5.2,20.6),(-6.8,9.)],[(6.,.25),(6.5,0),(8.4,0),(8.9,.3)],lambda n,p:'team' if n[1]>.5 else('armor' if n[0]>.6 else 'armor2'),'x')
    T.both(cheek.xf(t=(0,2.,0)))
    T.both(slabon([(8.95,6.,-5.),(8.95,6.,0.),(8.95,15.,-.8),(8.95,15.,-4.4)],.4,.3,'armor2'))
    B=T.child('barrel1',(0,18.6,-2.7))
    B.add(lathe([(-6.4,2.2),(6.4,2.2)],['metal'],'x',10))
    B.add(stack([(-3.,-2.6),(3.,-2.6),(3.5,0),(2.6,2.9),(-2.6,2.9),(-3.5,0)],[(-3.6,.6),(-2.8,0),(6.,0),(7.2,.9)],lambda n,p:'team' if n[1]>.5 else 'armor2','z'))
    for x in(-4.4,4.4):                                                                  # flak magazines
        B.add(lathe([(-3.2,1.4),(-2.8,1.9),(3.2,1.9),(3.6,1.4)],['armor2','armor','armor2'],'z',10,(True,True)).xf(t=(x,-.4,0)))
        B.add(lathe([(-1.,2.0),(0.,2.0)],['amber'],'z',10,(False,False)).xf(t=(x,-.4,0)))
    tail=[(-3.4,3.,'armor2'),(-5.9,2.75,'amber'),(-8.2,2.45,'team'),(-10.3,2.1,'amber'),(-12.2,1.8,'team'),(-13.9,1.45,'amber')]   # the rattle
    for z,r,m in tail:
        B.add(lathe([(z+.2,r*.7),(z,r*.85),(z-.4,r),(z-1.9,r*.94),(z-2.3,r*.7)],['dark','armor2',m,'dark'],'z',8,(False,False)))
    B.add(lathe([(-16.0,1.),(-16.4,0)],['dark'],'z',8,(False,False)))
    S=B.child('slide1',(0,.4,0))
    S.add(lathe([(5.,2.2),(12.,2.2),(13.,1.6)],['armor','armor2'],'z',10,(True,False)))
    S.add(barrel(5.,19.6,1.45,'glowO',True,10))
    for z in(15.,18.): S.add(lathe([(z,1.75),(z+.8,1.75)],['amber' if z<16 else 'armor2'],'z',10,(True,True)))
    S.child('flare1',(0,0,25.))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozrattlesnake',radius=48.4,height=83.,mid=(0,37.,0),scale=SC,dirt_top=24)
