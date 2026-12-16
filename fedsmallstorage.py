"""Fed Small Storage: three pressure tanks with team domes on a three-lobed nest, feather plates in the gaps,
a squat central silo with a turning valve ring."""
from fed_eco_kit import *
SC=.42
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(3,22.6,16.6,44),3,c=.6,foot=.9))
    T=tank(6.6,21,2.8,'armor','amber',12,'team')
    for a in(0,120,240):
        R=lambda p:base.add(p.xf(Y(a)))
        R(T.xf(t=(0,0,13.4)))
        R(box(-1.2,1.2,2.8,5,19.2,21,'armor2',('-y',)))
    feather=blade([(14.6,2.8),(16.6,9),(15.4,16),(11.4,21.5)],[4.4,5,4,1.2],[1.8,1.6,1.4,.8],'armor','armor2','armor2',.4)
    for a in(60,180,300):
        base.add(feather.xf(Y(a)))
        for p in pipe([(0,9,3.4),(0,9,8.4)],1.,'metal',8,(False,False)): base.add(p.xf(Y(a)))
    base.add(lathe([(2.8,7),(4,7),(4.6,6),(16,5.2),(16,6.2),(17.4,6.2),(17.4,5.2),(23,5.2),(25,3.6),(26.4,2.4)],
                   ['armor2','armor2','metal','amber','amber','amber','armor','armor','armor2'],n=12,caps=(False,True)))
    base.add(lathe([(26.3,2.45),(26.9,1.6)],['glowO'],n=12,caps=(False,True)))
    r=base.child('ring1',(0,12,0)); r.add(collar(5.3,7.6,-.9,.9,'armor2',12,.3,top='amber'))
    for p in around(3,box(-.8,.8,-.7,.7,7.4,9.,'armor2')): r.add(p)
    base.child('sfxpoint1',(0,28,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedsmallstorage',radius=24.,height=27.,mid=(0,12.,0),scale=SC,dirt_top=8/SC,palette=FED)
