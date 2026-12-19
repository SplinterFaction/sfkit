"""Bear, Federation tier 2 heavy brawler: a hunched two-legged bear. A low armoured head with a glowing visor and two ear sensors juts
forward from a high back hump; round shoulder domes carry a gatling particle cannon (right) and a fat plasma cannon (left) in open yokes;
fixed forearms with claws hang outside the legs."""
from kit import *
from legs import *
SC=.5
def build():
    H=46.; X=28.; base=Piece('pelvis',(0,H,0)); D=[]
    def sec(z,*h): return [(x,y,z) for x,y in h]+[(-x,y,z) for x,y in h[::-1]]
    # ---- hips: dark block with a waist ring above it
    base.add(block(-21,21,-8,6,-9,9,lambda n,c:'dark' if n[1]<-.3 else 'armor2',2,'x'))
    base.add(lathe([(4,11),(6,13),(8.5,13),(10,11)],['metal','amber','metal'],n=16,caps=(False,False)))
    base.child('dirt',(0,-14,-10))
    biped(base,X,H,14,heavy=1.,toes=3)
    LP={p.name:p for p in base.children}
    for s in('l','r'): F=LP[s+'thigh'].children[0].children[0]; F.items[0]=(xjoint(5.0,14*.46),[(0,0,0)])   # ankle drum clear of the ground
    A=np.array([-.56*H,.40*H]); dA=nrm(A); nA=np.array([-dA[1],dA[0]])
    for s,k in(('l',1),('r',-1)):
        # outer thigh plate, knee shield, shin plate
        LP[s+'thigh'].add(slabon([(k*7.4,2.4,-8.4),(k*7.4,-8.4,2.4),(k*7.4,-17,-8),(k*7.4,-8,-17)],2.2,1.,'team','armor2'))
        LP[s+'thigh'].add(stack(ccw([(-7.6,-21),(7.6,-21),(8.4,-12),(5,-6),(-5,-6),(-8.4,-12)]),[(-23,1.5),(-21.5,0),(-19.5,0),(-18,1.2)],
                                lambda n,c:'armor' if n[2]<-.5 else 'armor2','z'))
        q=[(k*xx,*(A*f+nA*h)) for f,h,xx in((.10,7,6.1),(.10,-7,6.1),(.70,-5.4,5.2),(.70,5.4,5.2))]
        LP[s+'thigh'].children[0].add(slabon(q,3.,1.2,'armor','armor2'))
    # ---- hull: high hump at the back, falling to a low head in front
    T=base.child('torso',(0,0,0))
    def hm(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.55: return 'armor'
        if n[2]<-.7: return 'armor2'
        return 'armor' if c[1]>12 else 'armor2'
    T.add(loft([sec(-27,(9,6),(14,11),(14,24),(7,29)),sec(-15,(13,2),(20,8),(20,28),(9,35)),sec(2,(14,0),(21,6),(21,25),(9,32)),
                sec(15,(12,1),(17,6),(17,18),(8,24)),sec(27,(9,3),(12,7),(12,14),(6,18.5)),sec(36,(6,5),(8,8),(8,11.5),(4.5,14))],hm))
    T.add(lathe([(8,12),(11,14)],['dark'],n=16,caps=(False,False)).xf(t=(0,-1,0)))                    # neck of the waist
    T.add(stack(ccw([(-12,4),(12,4),(9,24),(-9,24)]),[(-11,2),(-8,0),(2,0)],lambda n,c:'dark' if n[1]<-.3 else('armor' if n[2]>.4 else 'armor2'),'y',caps=(True,False)))   # belly plate
    # head: brow plate, visor, muzzle, ears
    T.add(slabon([(-6.6,24.2,15.5),(6.6,24.2,15.5),(5,18.9,26.5),(-5,18.9,26.5)],1.8,.8,'team','armor2'))
    T.add(stack([(-5.6,28.2),(5.6,28.2),(4.6,34.6),(-4.6,34.6)],[(13.6,0),(16.4,0),(17.4,.7)],lambda n,c:'glow' if n[2]>.3 else 'armor2','y'))
    T.add(block(-4.6,4.6,3.4,9.2,34,42,lambda n,c:'dark' if n[1]<-.3 else('grille' if n[2]>.7 else 'armor2'),1.2))
    T.both(block(5.2,7.4,8,10.4,36.2,37.4,'glow',.4))
    T.both(lathe([(0,2.2),(0,3.8),(3.4,3.8),(3.4,2.2)],['armor2','metal','glow'],'z',10,(True,True)).xf(t=(9.6,24.6,11)))
    T.both(slabon([(13.2,16.2,26),(13.2,9,26),(9.4,8.2,35),(9.4,13,35)],1.4,.6,'armor','armor2'))           # cheek plates
    # spine: raised ridge and two team plates on the hump
    T.add(stack([(-2.6,-22),(2.6,-22),(2.6,12),(-2.6,12)],[(26,0),(32.5,0),(34.2,1.2)],lambda n,c:'grille' if abs(n[0])>.7 else 'armor2','y'))
    T.both(slabon([(3.6,34.2,-13),(3.6,31.6,1),(8.4,31.6,1),(8.4,34.2,-13)],1.6,.8,'team','armor2'))
    # reactor on the back with two canted exhausts
    T.add(block(-11,11,8,25,-35,-24,lambda n,c:'armor2' if n[1]<.5 else 'armor',2))
    T.add(block(-7,7,11,21,-36.6,-34,'heatgrille',.8))
    ex=lathe([(0,3.3),(9,3.3),(9,2.4),(6,2.1)],['metal','metal','heat'],n=10).xf(rot('x',-28))
    T.add(ex,[(6.2,22,-29),(-6.2,22,-29)])
    # armoured collar either side of the head
    T.both(stack(ccw([(9.5,9),(16.5,9),(14.5,28),(10.5,28)]),[(15,0),(23.5,0),(25.5,1.2)],lambda n,c:'team' if n[1]>.5 else 'armor','y',caps=(False,True)))
    # ---- shoulders: three overlapping armour bands, like an armadillo, overhanging the legs
    def oct(cx,cz,a,b,c): return ccw([(cx-a+c,cz-b),(cx+a-c,cz-b),(cx+a,cz-b+c),(cx+a,cz+b-c),(cx+a-c,cz+b),(cx-a+c,cz+b),(cx-a,cz+b-c),(cx-a,cz+b-c-.01)][:7]+[(cx-a,cz-b+c)])
    def band(top):
        def f(n,c):
            if n[1]<-.3: return 'dark'
            if n[1]>.9: return top
            return 'armor' if n[1]>.2 else 'armor2'
        return f
    T.both(stack(oct(33,-1,17.5,22,8),[(8,3),(11,0),(17,0),(22,5.5)],band('team'),'y'))
    T.both(stack(oct(32,-2.5,14,18.5,6.5),[(19,1.5),(21,0),(27,0),(32.5,4)],band('armor2'),'y',caps=(False,True)))
    T.both(stack([(15,-14),(22,-14),(22,10),(15,10)],[(8,0),(12,0)],'dark','y',caps=(True,False)))        # root under the shoulder
    for x in(-32,32): T.add(lathe([(32.1,10.8),(32.1,12.2),(31.2,12.8)],['metal','amber'],n=20,caps=(False,True)),[(x,0,-3)])
    # fixed arms holding a slab shield in front of each leg
    ua=bar2((11,-2),(-3,-7),8.5,7.5,10,8.5,lambda n,c:'dark' if n[1]<-.6 else 'armor2')
    fa=bar2((-3,-7),(-9,15),9,8,10,8.5,lambda n,c:'dark' if n[1]<-.6 else 'armor2')
    T.both(ua.xf(t=(45,0,0))); T.both(fa.xf(t=(45,0,0)))
    T.both(xjoint(5.4,5.).xf(t=(45,-3,-7)))
    def sh(z0,z1,k): return [(38.5+k,-37,z0+6.5),(52,-37,z0+6.5),(55.5-k,-31,z0+6.5),(55.5-k,5,z1+5),(51,13,z1+5),(42,13,z1+5),(38.5+k,7,z1+5)]
    T.both(loft([sh(11,7.5,1.5),sh(12.2,8.7,0),sh(15.5,12,0),sh(17,13.5,1.8)],lambda n,c:'dark' if n[1]<-.5 else('armor' if n[2]>.5 else 'armor2')))
    T.both(slabon([(41.5,8.5,18.2),(51.5,8.5,18.2),(52.5,-7,20.2),(41.5,-7,20.2)],2.,.9,'team','armor2'))
    T.both(slabon([(41.5,-11,20.8),(52.5,-11,20.8),(50.5,-33,24.6),(41.5,-33,24.6)],1.6,.8,'armor','armor2'))
    # ---- gun mounts: turntable and two yoke cheeks, the gun rides between them
    def tm(n,c): return 'dark' if n[1]<-.3 else('team' if n[1]>.5 else 'armor' if abs(n[0])<.8 else 'armor2')
    TT=lathe([(0,12),(2.4,12),(3.4,10.6),(5,10.6)],['metal','armor2','armor'],n=16,caps=(False,True))
    CH=stack(ccw([(-8,3),(7,3),(7,9),(3.5,17),(-3.5,17),(-8,9)]),[(-2.3,.8),(-1.5,0),(1.5,0),(2.3,.8)],tm,'x')    # (z,y) outline
    PIN=lathe([(-12.8,2.7),(-12.2,3.3),(12.2,3.3),(12.8,2.7)],['amber','metal','amber'],'x',12)
    # ---- turret 1: gatling particle cannon (right shoulder), ammo drum on its outer side
    R=T.child('turret1',(-32,33,-3))
    R.add(TT); R.add(CH,[(10.4,0,0),(-10.4,0,0)])
    B=R.child('barrel1',(0,12,0))
    B.add(PIN)
    B.add(stack([(-7,-6),(7,-6),(7,3.6),(4.5,7),(-4.5,7),(-7,3.6)],[(-15,1.6),(-13,0),(8,0),(10,1.2)],lambda n,c:'team' if n[1]>.5 else 'armor','z'))
    B.add(lathe([(-15,6.4),(-14,7),(-8,7),(-7,6.4)],['armor2','dark','armor2'],'x',14,phase=0).xf(t=(0,-1,-9)))     # ammo drum, behind the yoke
    B.add(lathe([(-15,2.2),(-15.6,1.2)],['amber'],'x',8,(False,True)).xf(t=(0,-1,-9)))
    B.add(lathe([(9,7.2),(19,7.2),(21,6.2),(21,2.6)],['metal','dark','dark'],'z',14,(False,False)))
    S=B.child('spin1',(0,0,10))
    S.add(lathe([(0,2.6),(30,2.6)],['dark'],'z',8,(False,True)))
    bl=lathe([(0,1.45),(32,1.45),(33,1.)],['metal','glowO'],'z',6,(False,True))
    S.add(bl,[(4.1*np.cos(a),4.1*np.sin(a),0) for a in np.radians(np.arange(6)*60+30)])
    for z in(13,22): S.add(lathe([(z,5.9),(z+2.4,5.9)],['glowO'],'z',12))
    S.add(lathe([(27.5,6),(30,6)],['armor2'],'z',12))
    B.child('flare1',(0,0,44.5))
    # ---- turret 2: plasma cannon (left shoulder)
    R=T.child('turret2',(32,33,-3))
    R.add(TT); R.add(CH,[(10.4,0,0),(-10.4,0,0)])
    B=R.child('barrel2',(0,12,0))
    B.add(PIN)
    B.add(stack([(-7.4,-6.4),(7.4,-6.4),(7.4,3.2),(4.8,7.2),(-4.8,7.2),(-7.4,3.2)],[(-13.5,1.6),(-11.5,0),(9,0),(11,1.4)],lambda n,c:'team' if n[1]>.5 else 'armor','z'))
    B.add(lathe([(-19,4.6),(-18,5.4),(-13,5.4)],['dark','armor2'],'z',10,(True,False)))                            # capacitor at the breech
    S=B.child('slide2',(0,0,0))
    S.add(lathe([(10.5,5.8),(16,5.8),(16,4.4),(32,4),(32,5.8),(33.5,6.6),(40,6.6),(41,5.6),(41,3.6),(39,3)],
                ['metal','metal','armor2','metal','dark','dark','dark','metal','glowO'],'z',12,(False,True)))
    for z in(18.5,23,27.5): S.add(lathe([(z,5.2),(z+2.4,5.2)],['glowO'],'z',12))
    S.child('flare2',(0,0,41.5))
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    d('vent','torso',(0,25,-29.5),(0,1,0),(0,0,1),8,4,False)
    return dict(root=base,decals=D,name='fedbear',radius=35.,height=51.,mid=(0,25.5,0),scale=SC,dirt_top=26,palette=FED)
