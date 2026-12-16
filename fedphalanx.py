"""Phalanx, Federation tier 2 anti-air: a walking flak tower. Tall octagonal hull with an ammo drum on each flank,
a round cupola on top carrying two pods of twin long thin machineguns and a small radar dish behind."""
from kit import *
from legs import *
SC=.5
def build():
    H=46.; X=30.; base=Piece('pelvis',(0,H,0)); D=[]
    base.add(block(-22,22,-7,6,-8,8,lambda n,c:'dark' if n[1]<-.3 else 'armor2',1.8,'x'))
    base.child('dirt',(0,-14,-6))
    biped(base,X,H,11)
    T=base.child('torso',(0,0,0))
    def hm(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.5: return 'armor'
        if n[2]>.6 and c[1]>12: return 'armor'
        return 'armor2' if c[1]<12 else 'armor'
    OCT=ccw([(-12,-21),(12,-21),(21,-12),(21,10),(13,19),(-13,19),(-21,10),(-21,-12)])
    T.add(stack(OCT,[(-7,8),(-3,5),(8,3),(9.5,4.2),(11,4.2),(12.5,3),(26,0),(36,0),(38,[1,1,1,1,1,1,1,1]),(40,[5,5,5,5,5,5,5,5])],hm,'y'))
    # front: glacis plate with a sensor slit, team chest plate
    T.add(slabon([(-12,32.5,19.5),(12,32.5,19.5),(10,14,16.8),(-10,14,16.8)],1.8,.9,'team','armor2'))
    T.add(block(-8,8,33.6,35.2,18.6,20,'glow',.4))
    # flank ammo drums over the hips
    for s in(1,-1):
        T.add(lathe([(-15,6),(-13,7.6),(10,7.6),(12,6)],['armor2','armor','armor2'],'z',14,phase=0).xf(t=(s*34,22,-3)))
        T.add(lathe([(11.5,3),(12.5,3)],['amber'],'z',10,(False,True)).xf(t=(s*34,22,-3)))
    T.both(block(19,29,16,28,-12,8,'armor2',1.,'x'))
    T.both(slabon([(30,29.4,-12),(38,29.4,-12),(38,29.4,7),(30,29.4,7)],1.2,.6,'team','armor2'))
    # rear: exhaust grille
    T.add(slabon([(-9,24,-21.4),(9,24,-21.4),(9,34,-21.4),(-9,34,-21.4)],1.,.5,'heatgrille','armor2'))
    T.add(lathe([(40.4,12.4),(40.4,13.8),(39,14.6)],['metal','amber'],n=24,caps=(False,True)))
    # ---- turret: round cupola, gun pods either side on one pitching axle
    R=T.child('turret1',(0,40,0))
    R.add(lathe([(0,13.6),(2,13.6),(3,13),(11,12),(13.5,9.5),(14.5,0)],['dark','armor2','armor2','armor','team'],n=16,caps=(False,True),smooth=False))
    R.add(block(-4.5,4.5,12,15,-12,-2,'armor2',.8))                                          # sight housing
    R.add(block(-3,3,12.5,14.5,7,10.2,'glow',.4))
    # radar mast and dish at the back
    R.add(lathe([(10,1.6),(28,1.2)],['metal'],n=8,caps=(False,True)).xf(t=(0,0,-10)))
    dish=lathe([(-2,0),(-1.2,5),(0,8.4),(.7,9),(1.1,8.8)],['metal','armor2','armor2','amber'],'z',16,(True,False),smooth=False)
    R.add(dish.xf(rot('x',-30),t=(0,30,-10)))
    R.add(lathe([(0,.5),(4,.3)],['metal'],'z',6).xf(rot('x',-30),t=(0,30,-10)))
    B=R.child('barrel1',(0,12,0))
    B.add(lathe([(-14.5,2.2),(14.5,2.2)],['metal'],'x',10))
    pod=block(14.5,24,-5.5,5.5,-6.5,14,lambda n,c:'team' if n[1]>.5 else('dark' if n[1]<-.5 else 'armor'),1.2)
    B.add(pod); B.add(pod.mirror())
    bar=lathe([(12.5,1.6),(16,1.6),(16,.85),(42,.85),(42,1.35),(46,1.35),(46,.9),(45,.6)],['metal','metal','metal','dark','dark','dark','glowO'],'z',8,(False,True))
    MZ=[(19,2.4),(-19,2.4),(19,-2.4),(-19,-2.4)]
    for x,y in MZ: B.add(bar,[(x,y,0)])
    B.both(box(15.5,22.5,-1,1,24,26,'armor2'))                                               # barrel clamps
    for i,(x,y) in enumerate(MZ): B.child('flare1_%d'%(i+1),(x,y,46.5))
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    d('hazard','barrel1',(19,5,4),(0,1,0),(0,0,1),5,4)
    d('vent','torso',(0,40,-14),(0,1,0),(0,0,1),8,3.5,False)
    return dict(root=base,decals=D,name='fedphalanx',radius=38.,height=60.,mid=(0,30,0),scale=SC,dirt_top=28,palette=FED)
