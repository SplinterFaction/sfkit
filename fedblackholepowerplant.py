"""Fed Black Hole Generator: the crown of the nest. Six giant wings rise from a lobed plinth and spread out to a six pointed star round the black hole (drawn by the game at 0,158,0); six tall sand feathers between them close a crown over it. Two rings turn round the hole, one level, one tilted."""
from bldkit import *
SC=.9
C=158.                                                        # centre of the black hole sphere, keep r 60 free
def offs(path,d):
    """the path moved d along its outward normal"""
    p=np.array(path,float); o=[]; d=np.broadcast_to(d,(len(p),))
    for i in range(len(p)):
        t=nrm(p[min(i+1,len(p)-1)]-p[max(i-1,0)]); o.append(tuple(p[i]+np.array([t[1],-t[0]])*d[i]))
    return o
TAL=[(80,10),(84,50),(90,90),(100,120),(113,148),(123,176)]
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(6,100,84,22,0),10.,c=2,foot=3))
    base.add(lathe([(9.9,68),(14,68),(16,66)],['armor2','armor2'],n=48,caps=(False,True)))
    for a in range(0,360,60):
        R=lambda p:base.add(p.xf(Y(a)))
        R(blade(TAL,[26,30,31,26,15,2.4],[8,7.4,6.8,6,4.6,2.4],'team','team','armor',1.6))   # talon
        R(blade(offs(TAL[1:4],4.3),[3,3.4,3],2.4,'glowP','glowP','armor2',.6))                                           # vein light on the talon
        R(blade(offs(TAL[2:],[-5.4,-5,-4.2,-2.8]),[6,7,5,1.2],[4.6,4,3.4,2.2],'armor','armor2','armor2',1.))                         # beak edge on the tip
        R(block(-12,12,10,28,84,94,'armor2',2)); R(block(-8,8,14,24,93.4,94.8,'glowP',.6))                                                           # talon foot
        R(blade([(74,10),(80,60),(88,108),(92,150),(88,190),(74,228)],[9,11,12,12,9,2],[5,4.6,4,3.4,2.8,2],'armor','armor2','armor2',1.).xf(Y(30)))                      # smaller feather between the wings
    # emitter below the hole
    base.add(lathe([(15.9,60),(24,56),(34,44),(60,30),(76,26),(84,30),(92,38),(94,44),(91,38)],['armor2','armor','team','armor2','dark','armor','amber','dark'],n=36,caps=(False,False),smooth=False))
    for p in core(16,40,30,'glowP',16,'dark',8,.8): base.add(p)
    for p in around(6,blade([(56,30),(52,56),(44,80),(38,92)],[5,6,5,3],4,'armor','dark','armor2',.8),30): base.add(p)
    # rings round the hole
    r=base.child('ring1',(0,C,0)); r.add(collar(70,80,-3,3,'armor2',48,1,top='amber'))
    for p in around(6,block(-4,4,-4,4,77,84,'glowP',1),0): r.add(p)
    t=base.child('ring2',(0,C,0)); t.add(collar(61,66.5,-2.4,2.4,'armor2',40,.8,top='team').xf(rot('x',24)))
    for p in around(4,block(-3,3,-3.4,3.4,60.5,67.5,'armor',.8),45): t.add(p.xf(rot('x',24)))
    base.child('sfxpoint1',(0,C,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedblackholepowerplant',radius=184.5,height=267.,mid=(0,120.,0),scale=SC,dirt_top=11,palette=FED)
