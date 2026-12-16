"""Loz Black Hole Generator: the hive's crown. Three giant insect legs rise from a hexagonal nest and hook over the black hole (drawn by the game
at (0,158,0), r about 50); three ribs cradle it from below, two rings turn under it, the lower one carrying three orbiting pods."""
from loz_power_kit import *
SC=.9
def build():
    base=Piece('base',(0,0,0)); D=[]
    base.add(plinth(hexa(95,True),8,top='armor2',c=1.4,foot=2))
    base.add(stack(hexa(56,True),[(7.9,0),(11.5,0),(12.6,1.2)],lambda n,p:'armor' if n[1]>.5 else 'armor2',caps=(False,True)))
    LP=[(50,10),(68,36),(82,60),(106,90),(126,120),(131,146),(126,176),(108,204),(80,226),(54,238)]
    LW=[14,17,19,21,22,21,19,16,13,9.5]; LT=[13,13,13,12.5,12,11.5,11,10,8.5,7]
    PP=[(62,235),(44,246),(28,245),(16,233)]; PW=[5.6,5,3.6,1.4]; PT=[7.2,6.4,5.2,3]
    for a in(30,150,270):                                                              # the giant legs, bowed wide, each ending in a split pincer
        put(base,mandible(LP,LW,LT,'team','armor2','dark',1.4),a)
        for s in(-1,1): put(base,mandible(PP,PW,PT,'team','armor2','dark',.8)[0].xf(t=(s*5,0,0)),a)
        put(base,cuffs(LP,LW,LT,(.14,.36,.62,.84),'armor2',6,3),a); put(base,cuffs(LP,LW,LT,(.36,.62),'amber',2,5.2),a)
        put(base,thorns([((123,150),(110,152)),((104,206),(93,201)),((78,233),(70,225))],5),a)
        put(base,block(-20,20,7,22,36,60,lambda n,p:'team' if n[1]>.6 else 'armor2',2),a)                    # hip socket
        put(base,claw(62,95,17,10,'armor','armor2'),a)
    RP=[(86,8),(88,46),(96,82),(98,116),(88,146),(76,164)]; RW=[8,10,11,11,8.5,3.6]; RT=[7.5,7.5,7,6,5,3]
    for a in(90,210,330):                                                              # capped cells and lesser cradle legs
        put(base,[p.xf(t=(0,0,64)) for p in capcell(20,30,14,'glowP',7.9)],a)
        put(base,mandible(RP,RW,RT,'armor','dark','armor2',1.),a); put(base,cuffs(RP,RW,RT,(.3,.6),'amber',1.5,2.2),a)
    for k in range(6): put(base,claw(70,94,16,9,'armor','armor2'),k*60)
    # central pillar and emitter cup
    base.add(stack(hexa(30,True),[(12,0),(58,0),(66,7),(84,14),(85.5,15.5)],lambda n,p:'team' if n[1]>.3 and p[1]>60 else('armor2' if p[1]>58 else 'armor'),caps=(False,True)))
    for a in range(0,360,60): put(base,block(-4,4,22,52,25.4,26.8,'glowP',.5),a)
    base.add(lathe([(85,11),(89,16),(93,19.5),(94.5,19.5),(92,15),(90,8)],['armor2','armor','amber','dark','glowP'],n=12,caps=(False,True),smooth=False))
    r=base.child('ring1',(0,70,0)); r.add(collar(33,50,-3,3,'armor2',6,.8,phase=0,top='amber'))
    for a in(0,120,240):
        put(r,stack(hexa(7.5,False),[(2.9,0),(10,0),(11,1.1)],lambda n,p:'armor',caps=(False,True)).xf(t=(0,0,56)),a)
        put(r,dome(6.2,6,6,10.8,('armor','team','glowP'),3,'armor2',0).xf(t=(0,0,56)),a)
        put(r,block(-4,4,-1.2,4.5,46,58,'armor',.8),a)
    r2=base.child('ring2',(0,106,0)); r2.add(collar(52,68,-2.2,2.2,'armor2',6,.7,phase=0,top='armor'))
    for a in range(0,360,60): put(r2,block(-6,6,1.8,3.6,54.5,66,'team' if a%120==0 else 'glowP',.7),a)
    for a in(60,180,300):
        put(r2,stack(hexa(7.5,False),[(-6.5,.7),(-5.5,0),(5.5,0),(6.5,.9)],lambda n,p:'armor' if n[1]>.5 else 'armor2').xf(t=(0,0,75)),a)
        put(r2,block(-3.5,3.5,-1.6,1.6,65,69,'armor',.5),a); put(r2,lathe([(6.4,3.2),(9.4,2.4),(10.5,0)],['glowP','glowP'],n=6,caps=(False,False)).xf(t=(0,0,75)),a)
    base.child('sfxpoint1',(0,158,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozblackholepowerplant',radius=184.5,height=267.,mid=(0,120.,0),scale=SC,dirt_top=11)
