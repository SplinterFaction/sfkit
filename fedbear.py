"""Bear, Federation tier 2 heavy brawler: a hunched two-legged gorilla. Low head slung between two massive shoulder blocks;
an orange gatling laser rides the right shoulder and a stubby plasma cannon the left, each on its own turret above the hump."""
from kit import *
from legs import *
SC=.5
def build():
    H=46.; X=30.; base=Piece('pelvis',(0,H,0)); D=[]
    def sec(z,*h): return [(x,y,z) for x,y in h]+[(-x,y,z) for x,y in h[::-1]]
    # ---- hips: wide dark block, leg joints on its ends
    base.add(block(-22,22,-8,7,-9,9,lambda n,c:'dark' if n[1]<-.3 else 'armor2',2,'x'))
    base.child('dirt',(0,-14,-10))
    biped(base,X,H,14,heavy=1.)
    LP={p.name:p for p in base.children}
    for s in('l','r'): F=LP[s+'thigh'].children[0].children[0]; F.items[0]=(xjoint(5.0,14*.46),[(0,0,0)])   # ankle drum clear of the ground
    # heavier legs: outer thigh plate and knee cap
    for s,k in(('l',1),('r',-1)):
        LP[s+'thigh'].add(slabon([(k*7.4,1.9,-7.9),(k*7.4,-7.9,1.9),(k*7.4,-16.2,-7.8),(k*7.4,-7.8,-16.2)],1.8,.9,'armor','armor2'))
    # ---- hull: hunched, high back hump, low head forward
    T=base.child('torso',(0,0,0))
    def hm(n,c):
        if n[1]<-.3: return 'dark'
        if n[2]<-.7 or abs(n[0])>.8: return 'armor2'
        return 'armor'
    T.add(loft([sec(-25,(12,0),(16,6),(16,16),(10,21)),sec(-12,(15,-6),(19,2),(19,20),(12,25)),sec(6,(15,-6),(19,2),(19,19),(12,24)),
                sec(20,(12,-3),(16,3),(16,14),(10,18)),sec(30,(8,1),(11,5),(11,11),(7,13))],hm))
    # head: low wedge with two eyes, under the shoulder line
    T.add(stack(ccw([(-9,24),(9,24),(8,36),(4,39),(-4,39),(-8,36)]),[(1,1.5),(3,0),(10,0),(13,[1.5,1,1.5,2,1.5,1])],
                lambda n,c:'armor2' if n[1]<.3 else 'team','y'))
    T.both(block(2.4,6.2,6.2,8.2,37.2,38.6,'glow',.35))
    T.add(block(-1.2,1.2,11,15,12,26,'dark',.4))                                            # spine
    T.both(slabon([(3,23.4,-8),(3,22.7,14),(11,22.2,12),(11,22.8,-8)][::-1],1.6,.8,'team','armor2'))
    # rear power pack and exhausts
    T.add(block(-12,12,2,17,-32,-23,lambda n,c:'armor2' if n[1]<.5 else 'armor',2))
    T.both(lathe([(0,3),(7,3),(7,2.2),(4.5,1.9)],['metal','metal','heat'],n=10).xf(t=(6.5,19,-29)))
    # ---- shoulders: two massive blocks overhanging the legs, a cheek plate hanging outside each thigh
    def sr(z,xi,xo,yb,yt,c): return [(xi,yb,z),(xo-c,yb,z),(xo,yb+c,z),(xo,yt-c,z),(xo-c,yt,z),(xi,yt,z)]
    def sm(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.85: return 'armor'
        if n[2]>.3 and n[1]>.3: return 'team'
        if n[1]>.3: return 'armor'
        return 'armor' if c[1]>20 else 'armor2'
    T.both(loft([sr(-23,15,42,17,29,4),sr(-18,13,46,13,36,4.5),sr(14,13,48,13,36,4.5),sr(21,13,47,15,30,5),sr(25.5,15,43,19,24.5,4)],sm))
    # pauldron: a plate hanging off the outside of each shoulder over the thigh
    T.both(slabon([(48.6,31,-16),(48.6,31,14),(52.2,8,9),(52.2,8,-11)],2.6,1.2,'team','armor2'))
    T.both(stack([(13,26),(16.5,26),(16.5,18),(13,16)],[(-12,.6),(-11,0),(8,0),(9,.6)],'dark','z'))   # gap filler, shoulder to hull
    for x in(-X,X):
        T.add(lathe([(36.4,12.6),(36.4,13.8),(35,14.4)],['metal','amber'],n=20,caps=(False,True)),[(x,0,0)])
    def tm(n,c): return 'dark' if n[1]<-.3 else('team' if n[1]>.5 else 'armor' if abs(n[0])<.8 else 'armor2')
    TB=stack(ccw([(-11,-14),(11,-14),(13,-6),(10,9),(-10,9),(-13,-6)]),[(0,2),(2,0),(8,0),(10,[1.5,1.5,1.5,2.5,1.5,1.5])],tm,'y')
    CH=block(-2.2,2.2,5,17,-7,6,tm,1.)
    # ---- turret 1: gatling laser (right shoulder), ammo drum on its outer side
    R=T.child('turret1',(-X,36.5,0))
    R.add(TB); R.add(CH,[(10.6,0,0)])
    B=R.child('barrel1',(0,12,0))
    B.add(lathe([(-8,2.6),(12.6,2.6)],['metal'],'x',10))
    B.add(stack([(-7,-6),(7,-6),(7,3.6),(4.5,7),(-4.5,7),(-7,3.6)],[(-15,1.6),(-13,0),(8,0),(10,1.2)],lambda n,c:'team' if n[1]>.5 else 'armor','z'))
    B.add(lathe([(-15,6.4),(-14,7),(-8,7),(-7,6.4)],['armor2','dark','armor2'],'x',14,phase=0).xf(t=(0,-1,-4)))     # ammo drum
    B.add(lathe([(-15,2.2),(-15.6,1.2)],['amber'],'x',8,(False,True)).xf(t=(0,-1,-4)))
    B.add(lathe([(9,7.2),(19,7.2),(21,6.2),(21,2.6)],['metal','dark','dark'],'z',14,(False,False)))
    S=B.child('spin1',(0,0,10))
    S.add(lathe([(0,2.6),(30,2.6)],['dark'],'z',8,(False,True)))
    bl=lathe([(0,1.45),(32,1.45),(33,1.)],['metal','glowO'],'z',6,(False,True))
    S.add(bl,[(4.1*np.cos(a),4.1*np.sin(a),0) for a in np.radians(np.arange(6)*60+30)])
    for z in(13,22): S.add(lathe([(z,5.9),(z+2.4,5.9)],['glowO'],'z',12))
    S.add(lathe([(27.5,6),(30,6)],['armor2'],'z',12))
    B.child('flare1',(0,0,44.5))
    # ---- turret 2: plasma cannon (left shoulder)
    R=T.child('turret2',(X,36.5,0))
    R.add(TB); R.add(CH,[(-10.6,0,0),(10.6,0,0)])
    B=R.child('barrel2',(0,12,0))
    B.add(lathe([(-12.6,2.6),(12.6,2.6)],['metal'],'x',10))
    B.add(stack([(-7.4,-6.4),(7.4,-6.4),(7.4,3.2),(4.8,7.2),(-4.8,7.2),(-7.4,3.2)],[(-13.5,1.6),(-11.5,0),(9,0),(11,1.4)],lambda n,c:'team' if n[1]>.5 else 'armor','z'))
    S=B.child('slide2',(0,0,0))
    S.add(lathe([(10.5,5.8),(16,5.8),(16,4.4),(32,4),(32,5.8),(33.5,6.6),(40,6.6),(41,5.6),(41,3.6),(39,3)],
                ['metal','metal','armor2','metal','dark','dark','dark','metal','glowO'],'z',12,(False,True)))
    for z in(18.5,23,27.5): S.add(lathe([(z,5.2),(z+2.4,5.2)],['glowO'],'z',12))
    S.child('flare2',(0,0,41.5))
    # heavier shins: an outer plate on each
    A=np.array([-.56*H,.40*H]); dA=nrm(A); nA=np.array([-dA[1],dA[0]])
    for s,k in(('l',1),('r',-1)):
        q=[(k*xx,*(A*f+nA*h)) for f,h,xx in((.14,6,6.1),(.14,-6,6.1),(.62,-4.6,5.2),(.62,4.6,5.2))]
        LP[s+'thigh'].children[0].add(slabon(q,1.6,.8,'armor','armor2'))
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    d('vent','torso',(0,17,-27.5),(0,1,0),(0,0,1),8,5,False)
    d('hazard','torso',(44,36,-15),(0,1,0),(0,0,1),5,3)
    return dict(root=base,decals=D,name='fedbear',radius=35.,height=51.,mid=(0,25.5,0),scale=SC,dirt_top=26,palette=FED)
