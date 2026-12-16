"""Fed Medium Storage: a tall domed silo held by four feathered buttresses, four pressure tanks on the diagonal lobes,
a turning ring high on the silo."""
from fed_eco_kit import *
SC=.6
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(4,55,43,26,45),5,c=1.,foot=1.6))
    base.add(lathe([(4.9,30),(7,30),(8,28.4)],['armor2','armor2'],n=24,caps=(False,True)))
    # central silo
    base.add(lathe([(7.8,20),(12,20),(13,18.4),(34,18.4),(34,19.6),(39,19.6),(39,18.4),(86,17.6),(92,15),(97,10.4),(100,5.6)],
                   ['armor2','armor2','armor','amber','amber','amber','armor','armor2','team','team'],n=20,caps=(False,True)))
    base.add(lathe([(99.9,5.7),(101.6,3.4)],['glow'],n=20,caps=(False,True)))
    for p in around(4,box(-2.4,2.4,40,84,17.4,18.9,lambda n,p:'glow' if n[2]>.9 else 'armor2',('-y','+y')),0): base.add(p)
    base.add(collar(17.6,21.2,49,50.6,'armor2',20,.4,top='armor2'))
    for p in around(4,box(-1.4,1.4,20,86,17.8,19.4,'dark',('-y','+y')),20): base.add(p)
    # buttresses on the axes, team outside
    but=blade([(48,4.6),(50,18),(47.4,36),(40.4,52),(31,64),(25.4,74),(21.6,84),(18.4,88)],[9,10,9.6,8.4,7,5.6,3.6,1.4],[3.4,3.2,3,2.8,2.4,2,1.6,1],'team','armor2','armor',.7)
    side=blade([(44,4.6),(45,16),(41,28),(35,36)],[5,5.4,4.4,1.4],[2.4,2.2,1.8,1],'armor','armor','armor2',.5)
    for a in(0,90,180,270):
        R=lambda p:base.add(p.xf(Y(a)))
        R(but)
        for s in(1,-1): R(side.xf(Y(s*14)))
        R(box(-4.6,4.6,4.6,10,41,46,'armor2',('-y',))); R(box(-3.4,3.4,6.4,8.6,45.9,46.8,'glowO',('-y','-z')))
    # tanks on the diagonals
    T=tank(12,58,4.8,'armor','team',14,'armor2')
    strap=box(-1.1,1.1,8,52,11.8,12.9,'armor2',('-y','+y'))
    for a in(45,135,225,315):
        base.add(T.xf(t=(0,0,39)).xf(Y(a)))
        for b in(-60,60,180): base.add(strap.xf(Y(b)).xf(t=(0,0,39)).xf(Y(a)))
        base.add(box(-2.4,2.4,62,64.6,36.6,41.4,'amber',('-y',)).xf(Y(a)))
        for p in pipe([(0,24,18),(0,24,24),(0,20,28)],2,'metal',8,(False,False),'amber'): base.add(p.xf(Y(a)))
    r=base.child('ring1',(0,66,0)); r.add(collar(17.2,21.4,-1.6,1.6,'armor2',20,.5,top='amber'))
    for p in around(4,box(-1.6,1.6,-1.3,1.3,21,24,'armor2'),45): r.add(p)
    base.child('sfxpoint1',(0,103,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedmediumstorage',radius=84.,height=110.,mid=(0,52.,0),scale=SC,dirt_top=12/SC,palette=FED)
