"""Loz Fusion Energy Generator: the hive grows a spire. Three tall capped cells and three purple open cells round a caged plasma core;
three mandibles rise from the rim and close over it into a needle, holding the fireball inside their cage."""
from loz_power_kit import *
SC=.6
def build():
    base=Piece('base',(0,0,0)); D=[]
    base.add(plinth(hexa(64,True),4.2,top='armor2',c=1.,foot=1.5))
    base.add(stack(hexa(27,True),[(4.1,0),(6.5,0),(7.4,1)],lambda n,p:'armor' if n[1]>.5 else 'armor2',caps=(False,True)))
    for a in(0,120,240):                                                               # capped cells, two storeys
        put(base,[p.xf(t=(0,0,33)) for p in capcell(15,22,14,'glowP',4.1)],a)
        put(base,block(-4,4,4,11,15,19,'armor2',.6),a)                                 # cell to core bridge
    for a in(60,180,300):                                                              # open cells: purple heat fins, mandibles over them
        put(base,[p.xf(t=(0,0,31)) for p in opencell(13,11,'glowP',4,4.1)],a)
        MP=[(46.5,4),(53,22),(53,42),(44,63),(28,84),(8,100)]; MW=[9.5,11,10.5,8.5,6,2.4]; MT=[6.4,6.2,5.6,4.8,3.8,2.6]
        put(base,mandible(MP,MW,MT,'team','dark','armor2',1.),a); put(base,cuffs(MP,MW,MT,(.3,.62),'armor2',3.2,3),a)
        put(base,cuffs(MP,MW,MT,(.62,),'amber',1.,3.6),a); put(base,thorns([((40.5,70),(30.5,66)),((25,87),(16.5,83))],3.8),a)
        put(base,block(-9,9,3.5,11,43,53,'armor2',1.),a)                               # mandible root socket
    for k in range(6):                                                                 # outer ring: small capped cells, claws behind them
        a=30+k*60
        put(base,[p.xf(t=(0,0,49.5)) for p in capcell(8.5,10,6.5,'glowP',4.1,cap=('armor','team','glowP'))],a)
        put(base,claw(53,66.5,12,7,'armor','armor2'),a)
        put(base,pipe([(0,7,41),(0,7,36)],1.6,'metal',6),a)
    base.add(stack(hexa(16,True),[(7,0),(16.5,0),(17.5,1.2)],lambda n,p:'armor2' if abs(n[1])<.5 else 'armor',caps=(False,True)))
    for p in core(10,27,17,'glowP',6,'armor2',6,.8): base.add(p)
    base.add(stack(hexa(13,True),[(43,1.2),(44,0),(47,0),(49.5,3.6)],lambda n,p:'team' if .3<n[1]<.99 else('dark' if n[1]<-.3 else 'armor'),'y'))
    base.add(stack(hexa(5,True),[(49.3,0),(50.8,0),(51.4,.8)],'glowP',caps=(False,True)))
    base.add(lathe([(96,9),(100,9.4),(104,6),(116,2),(121,.3)],['armor2','armor','armor','glowP'],n=6,caps=(True,False),phase=0))   # needle
    base.add(lathe([(101.5,8.6),(103.2,8.6)],['amber'],n=6,phase=0))
    r=base.child('ring1',(0,38,0)); r.add(collar(14.8,19,-1.5,1.5,'armor2',6,.5,phase=0,top='amber'))
    for p in around(3,block(-2,2,-1.3,1.3,18,22.5,'armor',.45),60): r.add(p)
    base.child('sfxpoint1',(0,58,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozfusionpowerplant',radius=87.,height=157.,mid=(0,60.,0),scale=SC,dirt_top=17)
