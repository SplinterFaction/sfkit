"""Equalizer, Federation tier 1 assault walker: stocky and square-shouldered. A broad faceted hull on two heavy legs, big shoulder pads,
and one heavy turret with two fat red disruption cannons side by side. turret1 turns, barrel1 pitches both cannons."""
from kit import *
from legs import *
SC=.4
def build():
    H=37.5; base=Piece('pelvis',(0,H,0)); D=[]
    def sec(z,*h): return [(x,y,z) for x,y in h]+[(-x,y,z) for x,y in h[::-1]]
    # ---- hips
    base.add(block(-14,14,-5.5,5.5,-7,7,lambda n,c:'dark' if n[1]<-.3 else 'armor2',1.4,'x'))
    base.child('dirt',(0,-8,-8))
    biped(base,18,H,10,toes=2,heavy=.3)
    # ---- hull: broad blunt box, chamfered all round
    T=base.child('torso',(0,0,0))
    def hm(n,c):
        if n[1]<-.3: return 'dark'
        if abs(n[0])>.75 or n[2]<-.7: return 'armor2'
        return 'armor'
    T.add(loft([sec(18,(6,7),(11,9.5),(11,15),(7,18)),sec(12,(9,5),(16,8.5),(16,18.5),(11,22)),
                sec(-10,(9,5),(16,8.5),(16,19.5),(11.5,22)),sec(-18,(7,8),(13,10),(13,18.5),(9,20.5))],hm))
    g=lambda x,z:np.array([x,18+(18-z)/6*4,z])
    T.both(slabon([g(1.2,17.4),g(5.4,17.4),g(9.6,12.4),g(1.2,12.4)],1.0,.45,'team','armor2'))
    T.both(block(2.2,6.6,11.2,13.4,17.8,19.2,'glow',.3,'x'))                                      # eyes
    # shoulder pads over the hips, standing off the hull
    T.both(stack(ccw([(16,-13),(22,-13),(26,-8),(26,7),(22,12),(16,12)]),[(8.5,1.2),(10,0),(17,0),(19.2,[1.6,2.2,2.2,1.6,1.6,1.6])],
                 lambda n,c:'dark' if n[1]<-.3 else('team' if n[1]>.3 else 'armor2'),'y'))
    T.both(block(24.5,27,10.5,17.5,-6,5,'armor',.6,'x'))
    T.both(block(3,8,13,18,-19.4,-17.8,'heat',.4,'x'))                                              # exhausts
    T.add(lathe([(21.4,11.2),(22.7,11.2),(23.2,10)],['metal','amber'],n=22,caps=(False,True)).xf(t=(0,0,-2)))
    # ---- turret: wide low wedge, sloped front
    R=T.child('turret1',(0,23,-2))
    def tm(n,c): return 'dark' if n[1]<-.3 else('armor' if n[1]>.5 or n[2]>.3 else 'armor2')
    R.add(stack(ccw([(-10,-13),(10,-13),(12.5,-7),(12.5,1),(7.5,10),(-7.5,10),(-12.5,1),(-12.5,-7)]),[(0,1),(1.2,0),(7.5,0),(10.5,[2.4,2.6,2.4,4,2.4,2.6,2.4,1.6])],tm,'y'))
    R.add(block(-2.2,2.2,10,11.6,-11,-2,'armor2',.5))
    R.both(slabon([(2.8,10.5,-10.5),(9.4,10.5,-10.5),(9.4,10.5,0),(5.6,10.5,4.5),(2.8,10.5,4.5)][::-1],1.1,.5,'team','armor2'))
    R.add(lathe([(10.4,.7),(12,.6),(12.2,.25),(20,.16)],['dark','metal','dark'],n=5).xf(t=(-9,0,-10)))
    # ---- twin cannons on one cradle
    B=R.child('barrel1',(0,6,6))
    B.add(stack([(-9,-4.2),(9,-4.2),(10,-2.6),(10,2.8),(8,4.6),(-8,4.6),(-10,2.8),(-10,-2.6)],[(-3,1),(-1.6,0),(5.5,0),(7.5,1.4)],
                lambda n,c:'team' if n[1]>.6 else 'armor','z'))
    gun=lathe([(6.8,3.9),(14,3.9),(14.6,3.4),(16,3.4),(16,2.8),(29,2.5),(29,3.5),(30,3.5),(30,3.0),(33.5,3.0),(33.5,3.6),(35,3.6),(35,2.3),(34,1.9)],
              ['metal','dark','dark','metal','metal','glowR','dark','glowR','dark','dark','dark','dark','glowR'],'z',10,(False,True))
    for z in(18.5,22.5): B.add(lathe([(z,3.05),(z+1.6,3.05)],['glowR'],'z',10),[(-5,0,0),(5,0,0)])
    B.add(gun,[(-5,0,0),(5,0,0)])
    B.add(block(-1.4,1.4,-3.6,.6,7,24,'armor2',.4))
    B.child('flare1_1',(5,0,35.6)); B.child('flare1_2',(-5,0,35.6))
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    d('vent','torso',(0,21.5,-15),(0,1,-.12),(0,0,1),9,3.6,False)
    return dict(root=base,decals=D,name='fedequalizer',radius=18.,height=29.,mid=(0,14.5,0),scale=SC,dirt_top=22,palette=FED)
