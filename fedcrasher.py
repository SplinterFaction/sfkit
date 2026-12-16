"""Crasher, Federation tier 1 anti-air walker: a small bird carrying a missile rack. Two pods of four open tubes, white warheads showing,
on a yoke above a short pod hull; turret1 turns, barrel1 pitches the whole rack (up to 80 degrees), eight muzzles used in turn."""
from kit import *
from legs import *
SC=.33
def build():
    H=27.5; base=Piece('pelvis',(0,H,0)); D=[]
    def sec(z,*h): return [(x,y,z) for x,y in h]+[(-x,y,z) for x,y in h[::-1]]
    # ---- hips
    base.add(block(-12,12,-4.5,4.5,-6,6,lambda n,c:'dark' if n[1]<-.3 else 'armor2',1.2,'x'))
    base.child('dirt',(0,-6,-5))
    biped(base,15.2,H,8.2,toes=2,heavy=.2)
    # ---- hull: short blunt pod, deep chin, flat back for the turret ring
    T=base.child('torso',(0,0,0))
    def hm(n,c):
        if n[1]<-.3: return 'dark'
        if abs(n[0])>.75 or n[2]<-.7: return 'armor2'
        return 'armor'
    T.add(loft([sec(17,(4,6.5),(7,8.5),(7,11),(4.5,13)),sec(9,(7,4.5),(13,8),(13,13.5),(8.5,16)),
                sec(-6,(7,4.5),(13.5,8),(13.5,14),(9.5,16)),sec(-15,(5,7),(9.5,9),(9.5,13.5),(7,15))],hm))
    g=lambda x,z:np.array([x,13+(17-z)/8*3,z])
    T.both(slabon([g(1,16.2),g(3.6,16.2),g(7.6,9.4),g(1,9.4)],1.0,.45,'team','armor2'))
    T.both(block(1.6,5,9,10.8,16.4,17.6,'glow',.3,'x'))                                       # eyes
    T.both(block(10.5,14.5,9,15,-12,-3,lambda n,c:'team' if n[1]>.5 else 'armor2',1.,'z'))     # side shoulder plates
    T.both(block(2.5,6.5,10,13.5,-16,-14.6,'heat',.35,'x'))                                     # exhausts
    T.add(lathe([(15.6,7.8),(16.8,7.8),(17.3,6.8)],['metal','amber'],n=18,caps=(False,True)).xf(t=(0,0,-1)))
    # ---- turret: low ring and a yoke column
    R=T.child('turret1',(0,17.3,-1))
    R.add(stack(ccw([(-6.5,-7),(6.5,-7),(7.5,-2),(5,6),(-5,6),(-7.5,-2)]),[(0,1),(1.2,0),(5,0),(6.5,1)],lambda n,c:'team' if n[1]>.5 else 'armor2','y',(False,True)))
    R.both(block(3.4,6.4,5,17,-5,4,lambda n,c:'armor' if n[1]>.5 or abs(n[0])>.7 else 'armor2',.9,'y'))   # yoke cheeks
    # ---- the rack: one pitching piece, two pods of four tubes
    B=R.child('barrel1',(0,14.5,0))
    B.add(lathe([(-7.5,2.4),(7.5,2.4)],['metal'],'x',12,(False,False)))
    B.add(lathe([(7.5,3.4),(8.6,3.4)],['amber'],'x',12,(True,True)))
    B.add(lathe([(-8.6,3.4),(-7.5,3.4)],['amber'],'x',12,(True,True)))
    B.add(block(-3,3,-4,4.5,-6,10,lambda n,c:'team' if n[1]>.5 else('glow' if n[2]>.8 else 'armor2'),1.,'z'))    # seeker head between the pods
    TX=(9.9,16.3); TY=(-3.1,3.1); r=2.95
    tube=lathe([(-8.5,r*.75),(-8.5,r),(13.6,r),(14.2,r*1.08),(15,r*1.08),(15,r*.8),(13.3,r*.8)],
               ['dark','dark','amber','amber','dark','dark'],'z',10,(True,False))
    nose=lathe([(11.8,r*.72),(14,r*.72),(16,r*.4),(16.8,0)],['armor','armor','glowR'],'z',8,(False,False))
    def fm(n,c): return 'team' if n[1]>.5 else('dark' if n[1]<-.5 else 'armor2')
    frame=[block(7,19.2,-6.6,6.6,-7,-3,fm,1.,'z'),block(7,19.2,-6.6,6.6,8,11.6,fm,1.,'z')]
    spine=box(12.6,13.6,-5,5,-6,11,'dark')
    side=slabon([(19.2,-5.4,10.5),(19.2,-5.4,-6),(19.2,5.4,-6),(19.2,5.4,10.5)],1.1,.5,'armor')
    for s in(1,-1):
        for p in frame+[spine,side]: B.add(p if s>0 else p.mirror())
    at=[(s*x,y,0) for s in(1,-1) for x in TX for y in TY]
    B.add(tube,at); B.add(nose,at)
    k=0
    for y in(3.1,-3.1):
        for x in(16.3,9.9):
            for s in(1,-1): k+=1; B.child('flare1_%d'%k,(s*x,y,17.2))
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    d('vent','torso',(0,16,-11),(0,1,0),(0,0,1),7,4,False)
    return dict(root=base,decals=D,name='fedcrasher',radius=15.1,height=22.,mid=(0,11,0),scale=SC,dirt_top=18,palette=FED)
