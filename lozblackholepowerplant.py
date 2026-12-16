"""Loz Black Hole Generator: the hive's crown. Three giant insect legs rise from a hexagonal nest and hook over the black hole (drawn by the game
at (0,158,0), r about 50); three ribs cradle it from below, two rings turn under it, the lower one carrying three orbiting pods."""
from loz_power_kit import *
SC=.9
def build():
    base=Piece('base',(0,0,0)); D=[]
    base.add(plinth(hexa(60,True),7.5,top='armor2',c=1.2,foot=1.6))
    base.add(stack(hexa(34,True),[(7.4,0),(11,0),(12,1)],lambda n,p:'armor' if n[1]>.5 else 'armor2',caps=(False,True)))
    LP=[(33,10),(47,36),(56.5,55),(84,88),(106,118),(113,146),(108,176),(93,204),(72,226),(50,238)]
    LW=[11,13.5,15,17,18,17,15.5,13,10.5,8]; LT=[11,11,11,10.5,10,9.5,9,8,7,6]
    PP=[(56,236),(38,246),(24,244),(14,232)]; PW=[4.6,4.2,3,1.2]; PT=[6,5.4,4.4,2.6]
    for a in(30,150,270):                                                              # the giant legs, bowed wide, each ending in a split pincer
        put(base,mandible(LP,LW,LT,'team','armor2','dark',1.2),a)
        for s in(-1,1): put(base,mandible(PP,PW,PT,'team','armor2','dark',.6)[0].xf(t=(s*4.2,0,0)),a)
        put(base,cuffs(LP,LW,LT,(.14,.36,.62,.84),'armor2',5,2.4),a); put(base,cuffs(LP,LW,LT,(.36,.62),'amber',1.6,4.2),a)
        put(base,thorns([((104,150),(94,152)),((86,203),(78,198)),((64,232),(58,224))],4),a)
        put(base,block(-15,15,7,21,20,40,lambda n,p:'team' if n[1]>.6 else 'armor2',1.5),a)                    # hip socket
        put(base,claw(40,63,15,8,'armor','armor2'),a)
    RP=[(55,8),(61,50),(76,84),(84,116),(80,146),(70,164)]; RW=[6.5,8,9,9,7,3]; RT=[6,6,5.6,5,4,2.4]
    for a in(90,210,330):                                                              # capped cells and lesser cradle legs
        put(base,[p.xf(t=(0,0,40)) for p in capcell(13,30,11,'glowP',7.5)],a)
        put(base,mandible(RP,RW,RT,'armor','dark','armor2',.8),a); put(base,cuffs(RP,RW,RT,(.3,.6),'amber',1.2,1.8),a)
    for k in range(6): put(base,claw(42,62,13,7,'armor','armor2'),k*60)
    # central pillar and emitter cup
    base.add(stack(hexa(22,True),[(11.5,0),(58,0),(66,5),(84,8.5),(85.5,9.5)],lambda n,p:'team' if n[1]>.3 and p[1]>60 else('armor2' if p[1]>58 else 'armor'),caps=(False,True)))
    for a in range(0,360,60): put(base,block(-3,3,22,52,18.4,19.8,'glowP',.4),a+30)
    base.add(lathe([(85,11),(89,16),(93,19.5),(94.5,19.5),(92,15),(90,8)],['armor2','armor','amber','dark','glowP'],n=12,caps=(False,True),smooth=False))
    r=base.child('ring1',(0,70,0)); r.add(collar(27.5,40,-2.5,2.5,'armor2',6,.7,phase=0,top='amber'))
    for a in(0,120,240):
        put(r,stack(hexa(6,False),[(2.4,0),(9,0),(10,1)],lambda n,p:'armor',caps=(False,True)).xf(t=(0,0,36)),a)
        put(r,dome(5,5,6,9.8,('armor','team','glowP'),3,'armor2',0).xf(t=(0,0,36)),a)
        put(r,block(-3.4,3.4,-1,4,30,43,'armor',.6),a)
    r2=base.child('ring2',(0,106,0)); r2.add(collar(44,60,-2,2,'armor2',6,.6,phase=0,top='armor'))
    for a in range(0,360,60): put(r2,block(-5,5,1.6,3.2,46,58,'team' if a%120==0 else 'glowP',.6),a)
    for a in(60,180,300):
        put(r2,stack(hexa(7,False),[(-6,.6),(-5,0),(5,0),(6,.8)],lambda n,p:'armor' if n[1]>.5 else 'armor2').xf(t=(0,0,66)),a)
        put(r2,block(-3,3,-1.5,1.5,57,61,'armor',.5),a); put(r2,lathe([(6,3),(9,2.2),(10,0)],['glowP','glowP'],n=6,caps=(False,False)).xf(t=(0,0,66)),a)
    base.child('sfxpoint1',(0,158,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozblackholepowerplant',radius=184.5,height=267.,mid=(0,120.,0),scale=SC,dirt_top=11)
