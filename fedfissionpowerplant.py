"""Fed Fission Energy Generator: a nest. Three wing shells open round a blue core with a turning rotor."""
from bldkit import *
SC=.42
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(3,29.5,22.5,38),4.2,c=.8)); base.add(lathe([(4.1,17.5),(5.6,17.5),(6.2,16.6)],['armor2','armor2'],n=24,caps=(False,True)))
    # wing shells: three layered feather plates each
    for a in(0,120,240):
        R=lambda p:base.add(p.xf(Y(a)))
        R(blade([(26.5,4),(27.4,9),(25.4,15.4),(20.6,21),(13.6,25.2)],[11.5,12.6,11.6,8.4,2.6],[2.4,2.2,2,1.6,1],'team','armor2','armor',.5))
        for s in(1,-1):
            R(blade([(23,4),(24.4,9),(22.4,14.6),(17.4,19.4)],[5.6,6,5,1.6],[2.2,2,1.6,1],'armor','armor2','armor2',.4).xf(Y(s*31)))
        R(block(-4.5,4.5,4,8.6,27,30.2,'armor2',.6)); R(block(-3.4,3.4,5.4,7.2,30,30.6,'glowB',.2))
    for a in(60,180,300):                                                              # cable ducts in the gaps
        for p in pipe([(0,5.2,17),(0,5.2,21.5),(0,2.2,25.5),(0,1.6,29)],1.5,'metal',8,(False,True),'amber'): base.add(p.xf(Y(a)))
    for p in core(6.4,13.5,6,'glowB',10,'dark',6): base.add(p)
    base.add(lathe([(5.9,9.4),(7.4,9.4),(8.2,7.6)],['armor2','metal'],n=12,caps=(False,False)))
    base.add(lathe([(18.6,7.4),(19.6,8.6),(21.4,8.2),(23.4,5),(23.8,3.)],['metal','armor2','armor','dark'],n=12,caps=(True,False),smooth=False)); base.add(lathe([(23.3,3.1),(23.3,2.4),(22.6,1.6)],['dark','glowB'],n=12,caps=(False,True)))
    r=base.child('ring1',(0,12.6,0)); r.add(collar(9.6,12.,-1.2,1.2,'armor2',16,.4,top='amber'))
    for p in around(3,blade([(11.6,.2),(16.6,.2)],[2.4,1.3],1.3,'team','dark','armor',.4)): r.add(p)
    base.child('sfxpoint1',(0,25,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedfissionpowerplant',radius=34.3,height=33.,mid=(0,13.,0),scale=SC,dirt_top=14,palette=FED)
