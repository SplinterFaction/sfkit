"""Fed Geo Metal Maker: a nest-forge over a vent. Three talons hold a crucible of molten metal; a big pinwheel of six wing vanes turns over it while it works, cast ingots wait on the lobes."""
from bldkit import *
SC=.6
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(6,51,43,17,0),4.,c=.9,foot=1.4))
    base.add(lathe([(3.9,25),(6,25),(6.8,23.6)],['armor2','armor2'],n=36,caps=(False,True)))
    base.add(stack(ngon(24,22),[(6.4,0),(6.9,0)],'heatgrille',caps=(False,True)))                     # vent grate
    # crucible on a pedestal, held by three talons
    base.add(lathe([(6.8,9),(12,7),(16,7),(18,12),(22,20),(32,21),(34,19.4),(33.2,17)],['dark','armor2','armor2','armor','team','amber','dark'],n=20,caps=(False,False),smooth=False))
    base.add(stack(ngon(20,17.2,9),[(32.4,0),(33,0)],'heat',caps=(False,True)))                     # molten metal
    for a in(0,120,240):
        R=lambda p:base.add(p.xf(Y(a)))
        R(blade([(36,4),(34,16),(27,28),(22,35)],[7,7.4,5,2],[3.4,3,2.6,1.6],'armor','dark','armor2',.6))           # talon
        R(block(-6,6,4,9,30,40,'armor2',.8))
        for x in(-3.2,0,3.2): R(block(x-1.4,x+1.4,9,11.6,31,39,'heat',.3))                                         # cast ingots
        R(block(-4,4,5,8,42,46,'armor2',.6)); R(block(-2.6,2.6,6,7.4,45.6,46.4,'glowO',.2))
    for a in(60,180,300):
        for p in pipe([(0,6.8,34),(0,10,34),(0,12,26),(0,16,21)],1.8,'metal',8,(False,False),'amber'): base.add(p.xf(Y(a)))
    # the forge wheel: turns only when switched on
    w=base.child('forge',(0,44,0))
    w.add(collar(30,36,-1.8,1.8,'armor2',24,.5,top='amber'))
    for p in around(6,blade([(35,0),(43,6),(49,14)],[7,8,5],[2.2,2,1.4],'team','armor2','armor',.5).xf(t=(0,0,-40)).xf(Y(-18),(0,0,40))): w.add(p)
    for p in around(3,beam((0,1.8,31),(0,-4.4,22),2.4,2.4,'metal'),30): w.add(p)                                 # hanging electrodes
    base.child('sfxpoint1',(0,40,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedgeometalmaker',radius=61.2,height=71.,mid=(-1.,31.,0),scale=SC,dirt_top=17,palette=FED)
