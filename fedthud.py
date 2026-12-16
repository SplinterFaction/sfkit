"""Thud, Federation tier 1 mortar walker: fat and round. A wide low hull with saddle pods on two heavy legs, a domed turret,
and two stubby, fat mortar tubes on trunnions either side of the dome (barrel1 pitches both, up to 75 degrees). Orange plasma."""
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
    # ---- hull: wide, rounded, low
    T=base.child('torso',(0,0,0))
    def hm(n,c):
        if n[1]<-.3: return 'dark'
        if abs(n[0])>.75 or n[2]<-.7: return 'armor2'
        return 'armor'
    T.add(loft([sec(16,(6,6.5),(11,8.5),(12,13),(8,16)),sec(10,(9,5),(16,8),(17,15),(12,19)),
                sec(-9,(9,5),(16,8),(17,15),(12,19)),sec(-16,(7,7.5),(12,9),(13,14.5),(9,17.5))],hm))
    g=lambda x,z:np.array([x,16+(16-z)/6*3,z])
    T.both(slabon([g(1.2,15.4),g(4.6,15.4),g(8.6,10.6),g(1.2,10.6)],1.0,.45,'team','armor2'))
    T.both(block(2,5.8,10,12,15.6,17,'glow',.3,'x'))                                        # eyes
    # saddle pods over the hips: rounded drums lying fore and aft
    pod=stack([(-6,-2.5),(-2.5,-6),(2.5,-6),(6,-2.5),(6,2.5),(2.5,6),(-2.5,6),(-6,2.5)],[(-11.5,2),(-9.5,0),(8.5,0),(10.5,2)],lambda n,c:'dark' if n[1]<-.4 else('team' if n[1]>.5 else 'armor2'),'z')
    T.add(pod,[(26,12,-1),(-26,12,-1)])
    T.both(box(16.5,21,9,14,-7,5,'armor2',('-x',)))
    T.add(lathe([(10.6,4.4),(11.6,4.4)],['amber'],'z',10),[(26,12,-12.6),(-26,12,-12.6)])
    T.both(block(3.5,8,14,17,-17.4,-16,'heat',.4,'x'))                                       # exhausts
    T.add(lathe([(18.6,13),(19.8,13),(20.3,11.8)],['metal','amber'],n=24,caps=(False,True)).xf(t=(0,0,-2)))
    # ---- turret: dome
    R=T.child('turret1',(0,20.3,-2))
    R.add(lathe([(0,14.6),(1.5,15.4),(5,15.4),(9,13.6),(12,10),(14,5),(14.4,0)],['armor2','armor2','armor','armor','team','team'],n=18,caps=(False,False)))
    R.add(block(-3.6,3.6,3.6,7.6,13,16.2,lambda n,c:'glow' if n[2]>.8 else 'armor2',.5))      # sight
    R.add(lathe([(13.4,.6),(14.6,.5),(14.8,.22),(21,.15)],['dark','metal','dark'],n=5).xf(t=(-4,0,-7)))
    # ---- trunnion axle and the two mortars
    B=R.child('barrel1',(0,9.6,0))
    B.add(lathe([(-18,2.8),(18,2.8)],['metal'],'x',12,(False,False)))
    tube=lathe([(-7,3.6),(-6.2,5.2),(-5.4,6.7),(7.5,6.7),(7.5,7.2),(9.2,7.2),(9.2,6.7),(10.6,6.7),(11.6,7.4),(13,7.4),(13,5.2),(9.5,5)],
               ['dark','armor2','armor','amber','amber','amber','metal','dark','dark','dark','dark','glowO'],'z',12,(True,True))
    B.add(tube,[(-24,0,0),(24,0,0)])
    B.both(lathe([(15.8,3.8),(16.8,3.8)],['amber'],'x',12))
    B.add(slabon([(-2.6,6.4,-4),(2.6,6.4,-4),(2.6,6.4,6.5),(-2.6,6.4,6.5)],1.0,.45,'team','armor2'),[(-24,0,0),(24,0,0)])
    B.child('flare1_1',(24,0,13.4)); B.child('flare1_2',(-24,0,13.4))
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    d('vent','torso',(0,19,-13.5),(0,1,0),(0,0,1),8,3.5,False)
    return dict(root=base,decals=D,name='fedthud',radius=19.,height=31.,mid=(0,15.5,0),scale=SC,dirt_top=22,palette=FED)
