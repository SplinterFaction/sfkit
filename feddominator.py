"""Dominator, Federation tier 2 assault walker: a hunched, broad-shouldered brawler. Low wedge chest with the head thrust forward,
two big shoulder pods far out to the sides, each a turret with a twin disruption cannon; one weapon fires the four muzzles in turn."""
from kit import *
from legs import *
SC=.5
def build():
    H=46.; X=30.; base=Piece('pelvis',(0,H,0)); D=[]
    def sec(z,*h): return [(x,y,z) for x,y in h]+[(-x,y,z) for x,y in h[::-1]]
    # ---- pelvis: dark hip block joining the two leg joints
    base.add(block(-X+6,X-6,-7,7,-9,9,lambda n,c:'dark' if n[1]<-.3 else 'armor2',2,'x'))
    base.add(lathe([(6,9),(10,9)],['metal'],n=16,caps=(False,False)))
    base.child('dirt',(0,-10,-8))
    biped(base,X,H,15.,heavy=.6)
    # ---- chest: a wide wedge, deep keel, sloped glacis
    T=base.child('torso',(0,0,0))
    def hm(n,c):
        if n[1]<-.3: return 'dark'
        if abs(n[0])>.7 or n[2]<-.6: return 'armor2'
        return 'armor'
    T.add(loft([sec(28,(4,6),(9,10),(9,16),(5,20)),sec(18,(9,4),(20,9),(21,20),(12,27)),sec(2,(11,8),(24,11),(25,23),(14,30)),
                sec(-14,(11,9),(23,11),(24,23),(14,29)),sec(-25,(7,12),(16,13),(16,22),(10,26))],hm))
    g=lambda x,z:np.array([x,20+(28-z)/10*7 if z>18 else 27+(18-z)/16*3,z])
    T.both(slabon([g(1.5,26.5),g(4.2,26.5),g(12.5,18.4),g(13.5,4),g(1.5,4)],1.4,.6,'team','armor2'))
    # hunched head thrust forward between the shoulders, red visor
    T.add(stack([(-6.5,20),(6.5,20),(8,25),(6,31),(-6,31),(-8,25)],[(4,1.2),(6,0),(28,0),(32,[1.5,1.5,3,1.5,1.5,3])],
                lambda n,c:'team' if n[1]>.55 else ('armor2' if n[1]<-.3 else 'armor'),'z'))
    T.add(block(-5.8,5.8,24.4,26.6,31.2,32.4,'glowR',.4,'x'))
    T.add(block(-1,1,31,33.5,8,24,'armor2',.4))
    # back: power plant with two heat stacks
    T.add(block(-12,12,12,29,-33,-21,lambda n,c:'armor2' if n[1]<.5 else 'armor',2))
    T.both(lathe([(0,3.4),(9,3.4),(9,2.6),(6.5,2.2)],['metal','metal','heat'],n=10).xf(t=(7,27,-29)))
    T.add(block(-8,8,16,24,-33.6,-32.6,'heatgrille',.3))
    # ---- shoulders: yokes out to the gun pods, armoured caps over the hips
    PX=47; PY=31
    def oc(x,y0,y1,z0,z1,c=3.5): return [(x,y,z) for y,z in((y0,z0+c),(y0,z1-c),(y0+c,z1),(y1-c*.6,z1),(y1,z1-c*.6),(y1,z0+c*.6),(y1-c*.6,z0),(y0+c,z0))]
    def ym(n,c):
        if n[1]<-.5: return 'dark'
        if n[1]>.5: return 'armor'
        return 'armor' if n[2]>.5 else 'armor2'
    T.both(loft([oc(17,11,30,-16,14),oc(36,15,PY,-15,13),oc(58,21,PY,-12,10,3)],ym,(False,True)))
    T.both(slabon([(22,15,13.9),(34,17.5,12.9),(34,28.5,12.9),(22,28.5,13.9)][::-1],1.3,.6,'team','armor2'))
    T.both(slabon([(40,19,12.4),(54,22,10.4),(54,28.5,10.4),(40,29,12.4)][::-1],1.1,.5,'armor2'))
    T.both(slabon([(37,PY,-13.5),(57.5,PY,-11.5),(57.5,PY,9.5),(37,PY,11.5)],1.6,.8,'team','armor2'))
    for s in(1,-1): T.add(lathe([(PY+1.2,12.5),(PY+2.8,12.5),(PY+3.4,11.6)],['metal','amber'],n=20,caps=(False,True)).xf(t=(s*PX,0,-1)))
    T.both(lathe([(20,2.4),(36,2.4)],['metal'],'x',8,(False,False)).xf(t=(0,15,-6)))
    # ---- shoulder turrets: a yoke, and a heavy pod with twin disruption cannons that pitches inside it
    def tm(n,c): return 'dark' if n[1]<-.3 else('team' if n[1]>.5 else 'armor' if abs(n[0])<.8 else 'armor2')
    yoke=[lathe([(0,9),(3,9),(3.5,8)],['dark','armor2'],n=16,caps=(False,True))]
    for x in(-12.6,12.6): yoke.append(block(x-1.8,x+1.8,1,16,-8,6,tm,1))
    pod=[stack([(-11,-9),(-10.5,-13),(10.5,-13),(11,-9),(11,5),(8.5,11),(-8.5,11),(-11,5)],
                 [(-6,1),(-4.5,0),(7,0),(9,1.6)],tm,'y'),
         lathe([(-10.8,3.2),(10.8,3.2)],['metal'],'x',12,(False,False))]
    gun=[lathe([(10,3.4),(14,3.4),(14,2.7),(17,2.6),(17,3.1),(19,3.1),(19,2.6),(21,2.6),(21,3.1),(23,3.1),(23,2.5),(37,2.2),(37,3.3),(42,3.3),(42,2.2),(41,1.6)],
               ['metal','metal','metal','glowR','glowR','glowR','metal','glowR','glowR','glowR','dark','dark','dark','dark','metal','glowR'],'z',10,(False,True)),
         box(-.6,.6,2.4,3.6,11,23,'armor2')]
    for i,s in((1,1),(2,-1)):
        R=T.child('turret%d'%i,(s*PX,PY+3.4,-1))
        for p in yoke: R.add(p)
        B=R.child('barrel%d'%i,(0,11,1))
        for p in pod: B.add(p)
        for p in gun: B.add(p,[(-5.2,-1,0),(5.2,-1,0)])
        B.add(slabon([(-7,9.05,-9),(7,9.05,-9),(6,9.05,3),(-6,9.05,3)],1.2,.6,'armor2'))
        B.child('flare%d_1'%i,(5.2,-1,43)); B.child('flare%d_2'%i,(-5.2,-1,43))
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    F,U=(0,0,1),(0,1,0)
    d('vent','torso',(0,29,-24),U,F,14,4,False)
    return dict(root=base,decals=D,name='feddominator',radius=35.,height=52.,mid=(0,26,0),scale=SC,dirt_top=26,palette=FED)
