"""Fed Small Storage: three pressure tanks with team domes on a three-lobed nest, feather plates in the gaps,
a squat central silo with a turning valve ring."""
from fed_eco_kit import *
SC=.42
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(3,23,18.6,48),3,c=.6,foot=.9))
    T=tank(6.2,21,2.8,'armor','amber',12,'team')
    strap=box(-.7,.7,4.4,17.4,6.1,6.8,'armor2',('-y','+y'))
    for a in(0,120,240):
        R=lambda p:base.add(p.xf(Y(a)))
        R(T.xf(t=(0,0,15)))
        for b in(-55,55): R(strap.xf(Y(b)).xf(t=(0,0,15)))
        R(box(-1.2,1.2,2.8,5,20.6,22,'armor2',('-y',)))
    feather=blade([(15.4,2.8),(17.4,10),(16,18),(11.6,24.4)],[4.8,5.4,4.4,1.2],[1.8,1.6,1.4,.8],'armor','armor2','armor2',.4)
    for a in(60,180,300):
        base.add(feather.xf(Y(a)))
        for p in pipe([(0,9,3.4),(0,9,8.4)],1.,'metal',8,(False,False)): base.add(p.xf(Y(a)))
    base.add(lathe([(2.8,7),(4,7),(4.6,6),(16,5.2),(16,6.2),(17.4,6.2),(17.4,5.2),(23,5.2),(25,3.6),(26.4,2.4)],
                   ['armor2','armor2','metal','amber','amber','amber','armor','armor','armor2'],n=12,caps=(False,True)))
    base.add(lathe([(26.3,2.45),(26.9,1.6)],['glowO'],n=12,caps=(False,True)))
    r=base.child('ring1',(0,12,0)); r.add(collar(5.3,6.8,-.9,.9,'armor2',12,.3,top='amber'))
    for p in around(3,box(-.8,.8,-.7,.7,6.6,7.7,'armor2')): r.add(p)
    base.child('sfxpoint1',(0,28,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedsmallstorage',radius=24.,height=27.,mid=(0,12.,0),scale=SC,dirt_top=8/SC,palette=FED)
