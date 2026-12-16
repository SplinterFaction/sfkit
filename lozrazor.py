"""Loz Razor, light anti-air lightning turret: a slim spine held up by three tall spider legs,
a small domed head with two swept-back antenna horns and a purple coil needle that snaps round at the sky."""
from loz_def_kit import *
SC=.42
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(ngon(6,5.4,30),1.6,top='armor2',c=.4,foot=.6))
    for a in(0,120,240):                                                                # tripod legs, one forward
        for p in spiderleg((10.5,2.4),(16.4,6.8),(0,8.0),1.5): base.add(p.xf(Y(a+60)))
    base.add(stack(hexa(4.0,False),[(9.,.5),(9.6,0),(12.,0),(12.6,.5)],lambda n,p:'team' if n[1]>.5 else 'armor2','y'))
    for p in column((3.3,3.0,2.8),(1.4,6.6,11.6,16.2)): base.add(p)
    base.add(stack(hexa(3.9,False),[(15.8,.9),(16.4,0),(18.8,0),(19.5,.4)],lambda n,p:'dark' if n[1]<-.3 else('amber' if n[1]>.5 else 'armor2'),'y',(False,True)))
    for a in(0,120,240):                                                                # purple capacitor bands between the legs
        base.add(block(-1.,1.,6.,9.,2.6,3.9,lambda n,p:'glowP' if n[2]>.9 else 'armor2',.3,'y').xf(Y(a)))
    T=base.child('turret1',(0,20.2,0))
    T.add(lathe([(-.7,3.9),(0,3.9),(.4,3.5)],['dark','armor2'],n=12,caps=(False,True)))
    T.add(stack(ngon(6,4.4,0,1.,1.08),[(0,.3),(1.,0),(2.6,0),(3.6,.9)],lambda n,p:'dark' if n[1]<-.3 else('team' if n[1]>.5 else 'armor'),'y'))
    T.both(block(2.0,3.0,2.4,8.2,-2.6,.2,'armor2',.35))                                   # yoke cheeks
    for s in(1,-1):                                                                      # antenna horns, raked back
        T.add(beam((3.7*s,3.0,-.6),(4.6*s,10.4,-5.6),1.2,1.6,lambda n,p:'team' if n[1]>.3 else 'armor2',taper=.6))
        T.add(lathe([(-.5,.55),(.5,.55),(.9,.2)],['glowP','glowP'],'y',6).xf(t=(4.7*s,10.6,-5.7)))
    B=T.child('barrel1',(0,7.2,-1.3))
    B.add(lathe([(-2.0,1.0),(2.0,1.0)],['metal'],'x',8))
    B.add(stack([(-1.7,-1.4),(1.7,-1.4),(2.0,.1),(1.3,1.6),(-1.3,1.6),(-2.0,.1)],[(-2.4,.6),(-1.6,0),(3.2,0),(4.4,.8)],lambda n,p:'team' if n[1]>.5 else 'armor2','z'))
    B.add(lathe([(4.3,.95),(5.0,.95),(5.0,.6)],['armor2','armor2'],'z',8,(False,False)).xf(t=(0,.9,0)))
    for p in coil(4.4,12.6,.75,'glowP',8,4): B.add(p.xf(t=(0,.9,0)))
    B.add(lathe([(12.6,1.1),(13.6,1.1),(13.6,.75),(14.4,.75),(15.0,0)],['armor2','metal','metal','glowP'],'z',8,(True,False)).xf(t=(0,.9,0)))
    B.child('flare1',(0,.9,15.6))
    widen(base,(1.95, 1, 1.95)); widen(T,(1.7, 1.15, 1.35),True)                         # footprint cells are 16 elmos
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozrazor',radius=22.,height=36.,mid=(0,15.,0),scale=SC,dirt_top=22)
