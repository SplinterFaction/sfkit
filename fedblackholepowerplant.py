"""Fed Black Hole Generator: the crown of the nest. Six giant wing talons rise from a lobed plinth and cup the black hole (drawn by the game at 0,158,0) like a clutch; two rings turn round it, one level, one tilted."""
from bldkit import *
SC=.9
C=158.                                                        # centre of the black hole sphere, keep r 60 free
def offs(path,d):
    """the path moved d along its outward normal"""
    p=np.array(path,float); o=[]; d=np.broadcast_to(d,(len(p),))
    for i in range(len(p)):
        t=nrm(p[min(i+1,len(p)-1)]-p[max(i-1,0)]); o.append(tuple(p[i]+np.array([t[1],-t[0]])*d[i]))
    return o
TAL=[(118,10),(128,46),(126,90),(112,138),(94,178),(74,210),(52,236)]
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(6,136,116,19,0),10.,c=2,foot=3))
    base.add(lathe([(9.9,96),(14,96),(16,93)],['armor2','armor2'],n=48,caps=(False,True)))
    for a in range(0,360,60):
        R=lambda p:base.add(p.xf(Y(a)))
        R(blade(TAL,[36,42,42,36,27,16,5],[8,7.4,6.8,6,5,4,2.6],'team','armor2','armor',1.6))   # talon
        R(blade(offs(TAL[1:4],4.3),[4,4.4,3],2.4,'glowP','glowP','armor2',.6))                                           # vein light on the talon
        R(blade(offs(TAL[3:],[5.2,4.6,3.8,2.6]),[12,10,6,2],[4.6,4,3.4,2.2],'armor','armor2','armor2',1.))                         # beak edge on the tip
        R(block(-14,14,10,30,126,136,'armor2',2)); R(block(-10,10,14,26,135.4,136.8,'glowP',.6))                                                           # talon foot
        for s in(1,-1): R(blade([(104,10),(110,34),(108,60),(98,84)],[12,13,10,3],[5,4.6,3.8,2.4],'armor','armor2','armor2',1.2).xf(Y(s*24)))              # side feathers
    # emitter below the hole
    base.add(lathe([(15.9,64),(24,60),(34,46),(60,30),(78,26),(86,30),(92,40),(94,46),(91,40)],['armor2','armor','team','armor2','dark','armor','amber','dark'],n=36,caps=(False,False),smooth=False))
    for p in core(16,40,30,'glowP',16,'dark',8,.8): base.add(p)
    for p in around(6,blade([(56,30),(52,56),(44,80),(38,92)],[5,6,5,3],4,'armor','dark','armor2',.8),30): base.add(p)
    # rings round the hole
    r=base.child('ring1',(0,C,0)); r.add(collar(76,88,-3,3,'armor2',48,1,top='amber'))
    for p in around(6,block(-4,4,-4,4,84,93,'glowP',1),0): r.add(p)
    t=base.child('ring2',(0,C,0)); t.add(collar(64,71,-2.4,2.4,'armor2',40,.8,top='team').xf(rot('x',24)))
    for p in around(4,block(-3,3,-3.4,3.4,63,72,'armor',.8),45): t.add(p.xf(rot('x',24)))
    base.child('sfxpoint1',(0,C,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedblackholepowerplant',radius=184.5,height=267.,mid=(0,120.,0),scale=SC,dirt_top=11,palette=FED)
