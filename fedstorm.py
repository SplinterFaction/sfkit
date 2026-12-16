"""Storm, Federation tier 1 rocket walker: two big rocket boxes held out wide like shoulders. A compact hull on two legs, a central turret column,
and one long pitching axle (barrel1) through it carrying a four-tube box on each end, clear of the hull. Four muzzles fire in turn."""
from kit import *
from legs import *
SC=.4
def build():
    H=40.; base=Piece('pelvis',(0,H,0)); D=[]
    def sec(z,*h): return [(x,y,z) for x,y in h]+[(-x,y,z) for x,y in h[::-1]]
    # ---- hips
    base.add(block(-14,14,-5.5,5.5,-7,7,lambda n,c:'dark' if n[1]<-.3 else 'armor2',1.4,'x'))
    base.child('dirt',(0,-8,-8))
    biped(base,18.25,H,10.5,toes=2,heavy=.3)
    # ---- hull: compact wedge
    T=base.child('torso',(0,0,0))
    def hm(n,c):
        if n[1]<-.3: return 'dark'
        if abs(n[0])>.75 or n[2]<-.7: return 'armor2'
        return 'armor'
    T.add(loft([sec(17,(5,7),(9,9.5),(9,14),(6,16)),sec(9,(8,5),(14,8.5),(14,17.5),(10,20)),
                sec(-8,(8,5),(14.5,8.5),(14.5,18.5),(10.5,20)),sec(-17,(6,8),(11,10),(11,17.5),(8,19))],hm))
    g=lambda x,z:np.array([x,16+(17-z)/8*4,z])
    T.both(slabon([g(1.2,16.4),g(4.6,16.4),g(8.8,9.6),g(1.2,9.6)],1.0,.45,'team','armor2'))
    T.both(block(2,5.8,10.6,12.6,16.8,18.2,'glow',.3,'x'))                                       # eyes
    T.both(block(12.5,16.5,9,17,-12,6,lambda n,c:'team' if n[1]>.5 else 'armor2',1.2,'z'))       # side plates
    T.add(block(-7,7,15,21,-21,-14,lambda n,c:'armor' if n[1]>.5 else 'armor2',1.2))              # backpack
    T.both(lathe([(0,2.4),(4,2.4),(4,1.7),(2.5,1.5)],['metal','metal','heat'],'z',10).xf(R=rot('y',180),t=(3.6,18,-21)))
    T.add(lathe([(19.4,9.5),(20.8,9.5),(21.3,8.4)],['metal','amber'],n=20,caps=(False,True)).xf(t=(0,0,-1)))
    # ---- turret: base plate and a column the axle runs through
    R=T.child('turret1',(0,21,-1))
    R.add(stack(ccw([(-9,-10),(9,-10),(11.5,-4),(11.5,4),(8,9),(-8,9),(-11.5,4),(-11.5,-4)]),[(0,1),(1.2,0),(4.5,0),(6,1.4)],
                lambda n,c:'dark' if n[1]<-.3 else('armor' if n[1]>.5 else 'armor2'),'y'))
    R.add(stack(ccw([(-6.5,-8),(6.5,-8),(7.5,-3),(7.5,4),(5,8.5),(-5,8.5),(-7.5,4),(-7.5,-3)]),[(5,0),(16.5,0),(19,[1.5,1.5,1.5,1.5,3,1.5,1.5,1.5])],
                lambda n,c:'team' if n[1]>.5 else('armor' if n[2]>.3 else 'armor2'),'y',(False,True)))
    R.add(block(-3.6,3.6,13.6,15.6,8,9.2,'glow',.4,'x'))
    R.add(lathe([(18.6,.6),(19.6,.5),(19.8,.22),(26,.15)],['dark','metal','dark'],n=5).xf(t=(-4.5,0,-6)))
    # ---- the axle and the two rocket boxes
    B=R.child('barrel1',(0,13,0))
    B.add(lathe([(-20.5,2.5),(20.5,2.5)],['metal'],'x',12,(False,False)))
    B.add(lathe([(8.4,3.4),(10,3.4)],['amber'],'x',12)); B.add(lathe([(-10,3.4),(-8.4,3.4)],['amber'],'x',12))
    B.add(lathe([(17.5,3.6),(19.6,3.6)],['amber'],'x',12)); B.add(lathe([(-19.6,3.6),(-17.5,3.6)],['amber'],'x',12))
    def bm(n,c):
        if n[1]<-.5: return 'dark'
        if n[1]>.5: return 'team'
        return 'armor' if n[0]>.7 else 'armor2'
    box_=stack(ccw([(-10,-9.5),(-10,9.5),(9,9.5),(11.5,7),(11.5,-7),(9,-9.5)]),[(19.5,1),(20.5,0),(33.5,0),(35,1.2)],bm,'x')
    face=block(20.6,33.4,-8.4,8.4,11.2,12.4,'armor2',.6)
    back=slabon([(22.5,-7,-10),(31.5,-7,-10),(31.5,7,-10),(22.5,7,-10)],1.,.45,'grille','armor2')
    top=slabon([(22,9.5,-8),(32,9.5,-8),(32,9.5,6),(22,9.5,6)],1.1,.5,'armor','armor2')
    tube=lathe([(8,3.4),(12.6,3.4),(13.4,3.1),(13.4,2.4),(10.6,2.4)],['amber','metal','dark','dark'],'z',10,(False,False))
    nose=lathe([(10.4,2.4),(12,2.2),(13,0)],['dark','glowO'],'z',8,(False,False))
    pos=[(23.6,4.4),(30.4,4.4),(23.6,-4.4),(30.4,-4.4)]
    for s in(1,-1):
        for p in(box_,face,top,back): B.add(p if s>0 else p.mirror())
    at=[(s*x,y,0) for s in(1,-1) for x,y in pos]
    B.add(tube,at); B.add(nose,at)
    k=0
    for x,y in((30.4,4.4),(23.6,-4.4)):
        for s in(1,-1): k+=1; B.child('flare1_%d'%k,(s*x,y,14))
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    d('vent','torso',(0,21,-17.5),(0,1,0),(0,0,1),8,4,False)
    d('hazard','barrel1',(35.1,0,0),(1,0,0),(0,1,0),8,5)
    return dict(root=base,decals=D,name='fedstorm',radius=19.84,height=34.,mid=(0,17,0),scale=SC,dirt_top=24,palette=FED)
