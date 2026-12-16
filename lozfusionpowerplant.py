"""Loz Fusion Energy Generator: the hive grows a spire. Three tall capped cells and three purple open cells round a caged plasma core;
three mandibles rise from the rim and close over it into a needle, holding the fireball inside their cage."""
from loz_power_kit import *
SC=.6
def build():
    base=Piece('base',(0,0,0)); D=[]
    base.add(plinth(hexa(34.5,True),3.6,top='armor2',c=.8))
    base.add(stack(hexa(16,True),[(3.5,0),(5.5,0),(6.3,.8)],lambda n,p:'armor' if n[1]>.5 else 'armor2',caps=(False,True)))
    for a in(0,120,240):                                                               # capped cells, two storeys
        put(base,[p.xf(t=(0,0,20.5)) for p in capcell(10,18,10.5,'glowP',3.5)],a)
        put(base,block(-3,3,3.5,9,9.6,13,'armor2',.5),a)                               # cell to core bridge
    for a in(60,180,300):                                                              # open cells: purple heat fins
        put(base,[p.xf(t=(0,0,19)) for p in opencell(8.6,9,'glowP',3,3.5)],a)
        MP=[(29.5,3.5),(32.4,18),(32,36),(26.5,58),(16.5,80),(5.2,97.5)]; MW=[5.6,6.6,6.2,5,3.6,1.8]; MT=[4.6,4.4,4,3.4,2.8,2]
        put(base,mandible(MP,MW,MT,'team','dark','armor2',.7),a); put(base,cuffs(MP,MW,MT,(.3,.62),'armor2',2.4),a); put(base,thorns([((22.5,70),(15.5,66)),((14.5,84),(8.5,80))],2.6),a); put(base,cuffs(MP,MW,MT,(.62,),'amber',.8,2.9),a)
        put(base,block(-5,5,3,9,26.5,34,'armor2',.8),a)                               # mandible root socket
    for k in range(6):                                                                 # gripping claws at the corners
        put(base,claw(24,36,9.5,4.8,'armor','armor2'),30+k*60)
    base.add(stack(hexa(9,True),[(6,0),(15,0),(16,.8)],lambda n,p:'armor2' if abs(n[1])<.5 else 'armor',caps=(False,True)))
    for p in core(6.4,27,15.5,'glowP',6,'armor2',6,.8): base.add(p)
    base.add(stack(hexa(8.4,True),[(42,.9),(43,0),(45.5,0),(47.5,2.4)],lambda n,p:'team' if .3<n[1]<.99 else('dark' if n[1]<-.3 else 'armor'),'y'))
    base.add(stack(hexa(3.4,True),[(47.3,0),(48.8,0),(49.4,.6)],'glowP',caps=(False,True)))
    base.add(lathe([(96,5.4),(100,5.6),(104,3.6),(116,1.2),(120.5,.2)],['armor2','armor','armor','glowP'],n=6,caps=(True,False),phase=0))   # needle
    base.add(lathe([(101.5,5.2),(103,5.2)],['amber'],n=6,phase=0))
    r=base.child('ring1',(0,33,0)); r.add(collar(9.4,12.6,-1.2,1.2,'armor2',6,.4,phase=0,top='amber'))
    for p in around(3,block(-1.4,1.4,-1,1,12.,15.5,'armor',.35),60): r.add(p)
    base.child('sfxpoint1',(0,58,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozfusionpowerplant',radius=87.,height=157.,mid=(0,60.,0),scale=SC,dirt_top=17)
