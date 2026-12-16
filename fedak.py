"""A.K., Federation tier 1 raider: a lean running bird. Arrowhead hull on two long legs, swept tail fins, twin orange lasers on a low turret.
Pieces follow Scripts/headers/walker_includes_lus.lua: hull fixed on the pelvis, turret1 turns, barrel1 pitches."""
from kit import *
from legs import *
SC=.4
def build():
    H=37.; base=Piece('pelvis',(0,H,0)); D=[]
    def sec(z,*h): return [(x,y,z) for x,y in h]+[(-x,y,z) for x,y in h[::-1]]
    # ---- hips: a narrow dark block with the leg joints on its ends
    base.add(block(-11,11,-5,5,-6.5,6.5,lambda n,c:'dark' if n[1]<-.3 else 'armor2',1.4,'x'))
    base.add(lathe([(4,6.4),(7.4,6.4)],['metal'],n=14,caps=(False,False)))
    base.child('dirt',(0,-8,-7))
    biped(base,17.5,H,9.5)
    # ---- hull: long arrowhead, deep keel, flat back
    T=base.child('torso',(0,0,0))
    def hm(n,c):
        if n[1]<-.3: return 'dark'
        if abs(n[0])>.75 or n[2]<-.7: return 'armor2'
        return 'armor'
    T.add(loft([sec(29,(1.6,9),(2.6,10),(2.6,11),(1.4,12)),sec(13,(5,6.6),(11,10.5),(11,13.5),(6.5,18)),sec(0,(6,6.4),(14.5,10.5),(14.5,14.5),(9,20.5)),
                sec(-13,(6,6.6),(13.5,10.5),(13.5,15),(9,20.5)),sec(-23,(4.5,9),(9.5,11.5),(9.5,15.5),(6.5,18.6))],hm))
    g=lambda x,z:np.array([x,12+(29-z)/16*6 if z>13 else 18+(13-z)/13*2.5,z])
    T.both(slabon([g(1.1,26),g(1.9,26),g(6,13.6),g(1.1,13.6)],1.1,.5,'team','armor2'))
    T.both(block(2.8,5.2,10.2,11.8,20.5,22.4,'glow',.3,'x'))                                     # eyes
    # cheek blades running back from the nose into swept fins
    BL=ccw([(10,15),(15.5,9),(19,-8),(27,-27),(21.5,-27),(13,-14),(10,-6)])
    T.both(stack(BL,[(11.6,.8),(12.6,0),(14.2,0),(16.2,[1.8,1.8,1.8,.6,.8,.8,.4])],lambda n,c:'dark' if n[1]<-.3 else('team' if n[1]>.3 else 'armor2'),'y'))
    T.both(block(2,7,11.8,15,-24,-22.4,'heat',.4,'x'))                                            # exhausts
    T.add(lathe([(19.6,9.2),(20.9,9.2),(21.4,8.2)],['metal','amber'],n=20,caps=(False,True)).xf(t=(0,0,-4)))
    # ---- turret: low wedge head between the two guns
    R=base.children[-1].child('turret1',(0,21.4,-4))
    R.add(stack(ccw([(-5.6,-9),(5.6,-9),(6.6,-3),(4.6,7.5),(-4.6,7.5),(-6.6,-3)]),[(.1,1),(1.4,0),(5.2,0),(8.4,[1.6,1.4,1.6,3.4,1.6,1.4])],
                lambda n,c:'dark' if n[1]<-.3 else('team' if n[1]>.3 else 'armor2'),'y',(False,True)))
    R.add(block(-2.6,2.6,8.2,9.8,-7.5,-1.5,'armor2',.5))
    R.add(lathe([(8.2,.7),(9.6,.6),(9.8,.25),(20,.16)],['dark','metal','dark'],n=5).xf(t=(-3.6,0,-6.5)))
    # ---- guns: one pitching piece, twin lasers
    B=R.child('barrel1',(0,4.6,-1))
    B.add(lathe([(-11.5,1.8),(11.5,1.8)],['metal'],'x',10,(False,False)))
    gun=[stack([(-2.9,-3),(2.9,-3),(3.4,-1.6),(3.4,1.8),(2.2,3.4),(-2.2,3.4),(-3.4,1.8),(-3.4,-1.6)],[(-8.5,1),(-7,0),(5.5,0),(8,.9)],lambda n,c:'team' if n[1]>.55 else 'armor','z'),
         lathe([(7.6,2.2),(10,2.2),(10,1.6),(17.5,1.5),(17.5,2.1),(20.2,2.1),(20.2,1.5),(22,1.5),(22,2.5),(25.5,2.3),(25.5,1.4),(24.4,1.1)],
               ['metal','metal','metal','glowO','glowO','glowO','metal','dark','dark','dark','glowO'],'z',10,(False,True)),
         box(-.5,.5,-2.9,-1.9,8,20,'armor2')]
    for p in gun: B.add(p,[(-11.6,0,0),(11.6,0,0)])
    B.child('flare1_1',(11.6,0,26)); B.child('flare1_2',(-11.6,0,26))
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    F,U=(0,0,1),(0,1,0)
    d('vent','torso',(0,20,-18),(0,1,-.19),F,8,4,False)
    return dict(root=base,decals=D,name='fedak',radius=17.,height=28.,mid=(0,13,0),scale=SC,dirt_top=14,palette=FED)
