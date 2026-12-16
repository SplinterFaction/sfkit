"""Silverback, Loz Alliance tier 4 'Endbringer class mobile target evaporator'. Piece names and tree match ref/lozsilverback.s3o.
Plan: a silverback gorilla. Two long running-gear nacelles reach forward like fists on the ground, broad team-coloured shoulders
carry the two medium railguns, the hips are narrower. A hunched back rises behind a low chest (burning laser, shield dome);
the main turret with a colossal twin-rail gun rides high on that silver back.
Layers, so every gun turns freely: chest and shield dome under the burning laser (y < 27.5), hull and shoulders under
the side railguns (y < 33.5 within their reach), the main turret body above everything (y > 46.9)."""
from kit import *

def ccw(p):
    p=[tuple(map(float,x)) for x in p]
    return p if area2(np.array(p))>0 else p[::-1]
def sec(z,*h): r=[(x,y) for x,y in h]; return [(x,y,z) for x,y in r]+[(-x,y,z) for x,y in r[::-1]]

def drum(r,w,n):
    c=lathe([(-w,r*.45),(-w,r*.72),(-w+.9,r*.9),(w-.9,r*.9),(w,r*.72),(w,r*.45)],['metal','dark','rubber','dark','metal'],'x',18 if r>10 else 14,(False,False))
    hub=lathe([(w-1.8,r*.45),(w-1.8,r*.2),(w+.8,r*.15)],['dark','metal'],'x',10,(False,True))
    c=c+hub+hub.xf(rot('y',180)); c.ao=False; L=[]
    for s in(0,1):
        for k in range(n):
            a=(k+.5*s)/n*360; h=np.pi*r*.36/n; sk=2.1*r/11
            x0,x1=(.35,w-.3) if s else(-w+.3,-.35); z0,z1=(sk,-sk) if s else(-sk,sk)
            A=[(x0,r*.86,z0-h),(x1,r*.86,z1-h),(x1,r*.86,z1+h),(x0,r*.86,z0+h)]; B=[(x0+.4,r,z0-h*.7),(x1-.4,r,z1-h*.7),(x1-.4,r,z1+h*.7),(x0+.4,r,z0+h*.7)]
            l=loft([A,B],'lug',(False,True)).xf(rot('x',a)); l.ao=False; L.append(l)
    return [c]+L

def build():
    base=Piece('base',(0,0,0)); D=[]
    NX0,NX1=33.,61.                                  # nacelle walls
    WX=47.                                           # wheel centre line
    # ================= central hull: low chest in front, sides slate, dark belly
    def hm(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.3 and n[2]>.3: return 'team'
        if abs(n[0])>.6: return 'armor2'
        return 'armor'
    S=[sec(71,(11,11),(15,13),(15,18.5),(10,20.5)),sec(64,(20,8),(26,10.5),(27,21.5),(19,25)),
       sec(52,(22,7.5),(28.5,10),(28.5,24),(22,26)),sec(-62,(22,7.5),(28.5,10),(28.5,24),(22,26)),sec(-88,(17,10),(23,12),(23,22),(17,24))]
    base.add(loft(S,hm))
    # glacis: team chevrons either side of a slate spine, headlamps in the brow
    g=lambda x,z:np.array([x,(25+(64-z)/12*1.) if z<64 else 25-(z-64)/7*4.5,z])
    base.both(slabon([g(3.5,69.5),g(9,69.5),g(20,58),g(12,58)][::-1],1.2,.6,'team','armor2'))
    base.add(slabon([g(-2.2,70),g(2.2,70),g(2.2,57),g(-2.2,57)],1.,.5,'armor2'))
    base.both(block(4,10,14.6,16.4,70.6,71.8,'glow',.3,'x'))
    base.both(block(12,14,17,18.2,69.4,70.6,'glow',.25,'x'))
    base.add(block(-8,8,9,12,70.5,73,'armor2',.8,'x'))           # bumper
    # chest deck: slate plates, hatches, the emitter well
    base.both(slabon([(10,26,50),(26,26,50),(26,26,36),(13,26,36)][::-1],.8,.4,'armor2'))
    base.both(slabon([(17,26,32),(26,26,32),(26,26,-6),(17,26,-6)][::-1],.8,.4,'armor2'))
    base.both(lathe([(25.4,2.2),(26.6,2.2),(27.1,1.4)],['metal','metal'],n=10,caps=(False,True)).xf(t=(21.5,0,-1)))   # deck lamps
    # ================= hunched back: a chevron ridge that rises from the chest to the turret, the silver saddle on top
    def bm(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.75: return 'armor'
        if n[1]>.3: return 'armor' if n[2]<.3 else 'armor2'
        return 'armor2'
    B=[sec(-3,(4,24),(4,25.5),(1.5,27)),sec(-11,(11,24),(11,29.5),(8.5,32)),sec(-19,(17.5,24),(17.5,34.5),(15,36.5)),
       sec(-28,(24,24),(24,38.5),(21.5,41)),sec(-35,(29.5,24),(29.5,39),(26.5,41.5)),sec(-68,(29.5,24),(29.5,39.5),(26.5,42)),
       sec(-80,(26,24),(26,37.5),(23,40)),sec(-91,(19,22),(19,28),(15,31))]
    base.add(loft(B,bm))
    # silver saddle: big light plate framed in team colour, behind and under the turret
    ys=lambda z:41.5+(z+35)/-33*.5
    base.both(slabon([(4,ys(-42),-42),(26,ys(-42),-42),(26,ys(-67),-67),(4,ys(-67),-67)][::-1],.7,.4,'team','armor2'))
    base.both(slabon([(6,ys(-44),-44),(24,ys(-44),-44),(24,ys(-65),-65),(6,ys(-65),-65)][::-1],1.5,.7,'armor','armor2'))
    base.add(block(-2.5,2.5,41,43.4,-67,-42,'armor2',.6))           # spine
    # chevron ridge plates rising to the turret
    def rp(x,z):
        # point on the ramp's top surface between sections
        zz=[-3,-11,-19,-28,-35]; yy=[27,32,36.5,41,41.5]
        return np.array([x,np.interp(-z,[-v for v in zz],yy),z])
    base.both(slabon([rp(2.5,-6),rp(5.5,-8.5),rp(14,-22),rp(2.5,-22)][::-1],1.,.5,'team','armor2'))
    # rear: engine grilles, heat vents, exhaust stacks above the turret's reach
    base.both(slabon([(6,40.2,-70),(22,40.2,-70),(20,38.3,-79),(6,38.3,-79)],1.2,.6,'grille','armor2'))
    base.add(block(-3,3,38,42,-80,-69,'armor2',.6))
    for y in(25.5,28.5): base.both(block(4,15,y,y+1.6,-91.4,-90.5,'heat',.3,'z'))
    stk=lathe([(30,3.6),(40,3.6),(40.6,3.2),(45,3.2),(45.5,2.4),(44.7,1.6)],['armor2','metal','metal','dark','heat'],n=10,caps=(False,True))
    base.both(stk.xf(t=(20,0,-80)))
    base.both(block(18.5,21.5,34,42.5,-85,-82.5,'armor2',.6))        # stack brace
    # ladder up the stern, rail round the saddle's rear edge
    for k in range(6): base.add(box(-4.5,4.5,24+k*2.6,24.7+k*2.6,-92.4,-91.6,'metal'))
    for x in(-5,5): base.add(box(x-.5,x+.5,22,40,-92.6,-91.4,'metal'))
    for x in(8,16,24):
        base.both(box(x-.35,x+.35,40,45.5,-79.2,-78.5,'metal',('-y',)))
    base.both(box(7.6,24.4,45.2,45.9,-79.2,-78.5,'metal'))
    # ================= turret ring on the back
    base.add(lathe([(39.6,15.5),(40.6,15.5),(41.2,14.6)],['metal','amber'],n=28,caps=(False,True)).xf(t=(0,0,-26.7)))
    # ================= nacelles: long running-gear pods, fists in front, hips at the back
    NP=ccw([(91.5,21),(88,28.5),(79,34.5),(64,37.5),(54,35),(49,33),(-33,33),(-39,36.5),(-50,39),(-73,39),(-84,35),(-90.5,27),(-90.5,22),
            (-60,9),(38,9),(58,13.5),(70,18),(88,17)])
    def nm(n,c):
        if n[1]<-.5: return 'dark'
        if n[1]>.25 and n[2]>.35 and c[2]>55: return 'team'
        if n[1]>.25 and n[2]<-.35 and c[2]<-60: return 'team'
        if n[1]>.3: return 'armor'
        return 'armor'
    base.both(stack(NP,[(NX0,1.2),(NX0+1.2,0),(NX1-1.6,0),(NX1,2.2)],nm,'x'))
    # skirts on the outer walls, hazard-striped arches, ladders
    for a,b,y0,y1,m in((-52,-36,11,30,'armor2'),(-34,-14,11,30.5,'team'),(-12,8,11,30.5,'armor2'),(10,34,11,30.5,'armor2')):
        base.both(slabon([(NX1,y0,b),(NX1,y0,a),(NX1,y1,a),(NX1,y1,b)],1.4,.8,m,'armor2'))
    base.both(slabon([(NX1,20,72),(NX1,20,62),(NX1,30,62),(NX1,30,72)],1.2,.6,'armor2'))
    base.both(slabon([(NX1,24,-62),(NX1,24,-78),(NX1,34,-78),(NX1,34,-62)],1.2,.6,'armor2'))
    # fender tops: walkway plates either side of the shoulder gun, lamps in the fists
    base.both(slabon([(36,33,-34),(47,33,-21),(58,33,-34),(58,33,-26),(47,33,-13),(36,33,-26)][::-1],.6,.35,'team','armor2'))
    base.both(slabon([(36,33,-46),(47,33,-33),(58,33,-46),(58,33,-41),(47,33,-28),(36,33,-41)][::-1],.6,.35,'armor2'))
    base.both(slabon([(35,33,24),(45,33,24),(45,33,45),(35,33,45)][::-1],.8,.4,'armor2'))
    for x in(38,56): base.both(block(x-2.4,x+2.4,23,25,90.6,91.9,'glow',.35,'x'))
    for x in(39,55): base.both(block(x-2.4,x+2.4,29,30.6,-90.9,-89.8,'heat',.3,'x'))
    # railings along the fist tops, ladders on the hips
    ft=lambda z:np.interp(z,[54,64,79,88],[35,37.5,34.5,28.5])
    for x in(35.6,58.4):
        zs=[57,65,73,81]
        for z in zs: base.both(box(x-.35,x+.35,ft(z)-.5,ft(z)+3.6,z-.35,z+.35,'metal',('-y',)))
        for z0,z1 in zip(zs,zs[1:]): base.both(beam((x,ft(z0)+3.3,z0),(x,ft(z1)+3.3,z1),.6,.6,'metal'))
    for k in range(7): base.both(box(62.2,63.1,12.5+k*2.7,13.2+k*2.7,-75,-69,'metal',('-x',)))
    for z in(-75.4,-68.6): base.both(box(61,63.3,11,32,z-.45,z+.45,'metal',('-x',)))
    # hip plates
    base.both(slabon([(36,39,-52),(58,39,-52),(58,39,-71),(36,39,-71)][::-1],1.,.5,'armor2'))
    # ================= shoulders: wide team pauldrons outboard of the front of the nacelles
    PP=ccw([(59.1,-24),(77,2),(77,46),(59.1,72)])
    def pm(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.95: return 'armor'
        if n[1]>.3: return 'team'
        return 'armor2'
    base.both(stack(PP,[(10.5,1.2),(12,0),(22,0),(33.6,[8,10,9,0])],pm,'y'))
    base.both(slabon([(77,13,6),(77,13,40),(77,20.5,40),(77,20.5,6)],1.,.5,'armor2'))
    base.both(box(77,77.9,16,17.6,42,45,'glow',('-x',)))
    # yokes: the shoulders reach across the gap to the hull
    base.both(stack([(-10,12),(44,12),(44,28),(40,31),(-6,31),(-10,27)],[(27.5,0),(34,0)],lambda n,c:'dark' if n[1]<-.3 else 'armor2','x',(False,False)))
    # hip struts across the gap, amber joints
    st=lathe([(27.5,2.4),(29.5,2.4),(29.5,3),(31.5,3),(31.5,2.4),(33.5,2.4)],['metal','metal','amber','metal','metal'],'x',10,(False,False))
    for z in(-30,-50,-70): base.both(st.xf(t=(0,20,z)))
    # side-gun pads
    pad=lathe([(32.4,11.6),(33.4,11.6),(33.9,10.6)],['metal','amber'],n=24,caps=(False,True))
    base.both(pad.xf(t=(47.3,0,7)))
    # ================= running gear
    big,small=drum(15.7,12,18),drum(7.9,12,10)
    for i,(z,r,parts) in enumerate([(78.2,7.9,small),(52,15.7,big),(-38.3,15.7,big),(-69.9,15.7,big)]):
        w=base.child('wheels%d'%(i+1),(0,r,z))
        for p in parts: w.add(p,[(-WX,0,0),(WX,0,0)])
    base.child('dirt1',(47.2,0,-70.2)); base.child('dirt2',(-47.2,0,-70.2))
    # ================= main turret, high on the back
    T=base.child('heavyrailturret1',(0,40.9,-26.7))
    T.add(lathe([(0,13.5),(1.2,13.5),(1.6,12.6),(6.6,12.6)],['metal','amber','dark'],n=24,caps=(False,False)))
    half=[(10,24),(21,19),(27,7),(27,-22),(22,-31),(10,-35)]; plan=half+[(-x,z) for x,z in half[::-1]]
    def tm(n,c):
        if n[1]<-.3: return 'dark'
        if .3<n[1]<.95: return 'team'
        if abs(n[1])<.3: return 'armor2'
        return 'armor'
    T.add(stack(plan,[(6.2,3),(8.6,0),(11.4,0),(12.6,1.2)],tm))
    # cheeks either side of the barrel slot
    CH=ccw([(-30,12.4),(20,12.4),(24.5,16.5),(17,24.5),(4,27.5),(-24,27.5),(-31,22)])
    def cm(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.3 and n[2]>.3: return 'team'
        if .3<n[1]<.95 and abs(n[0])>.3: return 'team'
        if n[1]>.3: return 'armor'
        return 'armor2'
    T.both(stack(CH,[(10.8,.8),(11.6,0),(23.4,0),(26.8,3.6)],cm,'x'))
    # bustle behind the breech, capacitor banks on it
    T.add(stack([(-10.8,-27),(10.8,-27),(10.8,-33.5),(-10.8,-33.5)],[(12.4,0),(20,0),(21.5,1)],lambda n,c:'armor2' if n[1]<.5 else 'grille','y',(False,True)))
    cap=lathe([(-9,2.3),(-8.4,2.6),(-6,2.6),(-6,2.1),(-5,2.1),(-5,2.6),(-1,2.6),(-1,2.1),(0,2.1),(0,2.6),(4,2.6),(4.6,2.2)],
              ['metal','armor2','metal','glow','metal','armor2','metal','glow','metal','armor2','metal'],'x',10)
    T.add(cap,[(0,24,-29.4),(0,24,-32.4)])
    # cheek-top details: capacitor tubes, hatch, sensor, railing, aerials
    tube=lathe([(-25,2.1),(-24,2.6),(-11,2.6),(-10,2.1)],['metal','armor2','metal'],'z',10)
    for x in(14.6,19.8): T.both(tube.xf(t=(x,29.4,0)))
    band=lathe([(0,2.85),(1.4,2.85)],['glow'],'z',10,(False,False))
    for x in(14.6,19.8): T.both(band.xf(t=(x,29.4,-21))); T.both(band.xf(t=(x,29.4,-15)))
    T.add(lathe([(27.5,4.2),(29.2,4.2),(29.6,3.4),(30.6,3.4),(31,2.4)],['metal','dark','glow','armor2'],n=12,caps=(False,True)).xf(t=(-16.9,0,7)))
    T.add(block(13.5,20.5,27.5,30.4,6,11.6,'armor2',.7)); T.add(block(14.3,19.7,28.2,29.8,11.4,12.0,'glow',.2,'x'))
    for z in(-22,-12,-2,8):
        T.both(box(22.8,23.4,27.5,31.5,z-.3,z+.3,'metal',('-y',)))
    T.both(box(22.8,23.4,31.2,31.8,-22.3,8.3,'metal'))
    for x,h in((-23,20),(23,13)): T.add(lathe([(27,.9),(29,.8),(29.3,.35),(29+h,.18)],['dark','metal','dark'],n=5).xf(t=(x,0,-27)))
    # smoke dischargers on the cheek fronts
    for k in range(3): T.both(lathe([(0,1.3),(4.2,1.3),(4.2,.85),(3,.7)],['dark','metal','dark'],'z',8,(False,True)).xf(rot('y',30)@rot('x',-20),(22.6-k*.9,21.5,14+k*2.4)))
    # ---- the gun: armoured breech, twin rails, glowing gap, coil rings, capacitor packs, flared muzzle
    G=T.child('heavyrailbarrel1',(0,22.1,-11.7))
    G.add(loft([[(x,y,-12) for x,y in((-6.5,-3),(6.5,-3),(8,-1.5),(8,5),(6,6.6),(-6,6.6),(-8,5),(-8,-1.5))],
                [(x,y,-8) for x,y in((-7.5,-6.5),(7.5,-6.5),(9.4,-4.5),(9.4,5),(7.4,7),(-7.4,7),(-9.4,5),(-9.4,-4.5))],
                [(x,y,18) for x,y in((-7.5,-6.5),(7.5,-6.5),(9.4,-4.5),(9.4,5),(7.4,7),(-7.4,7),(-9.4,5),(-9.4,-4.5))],
                [(x,y,22) for x,y in((-6.5,-5.5),(6.5,-5.5),(8,-3.5),(8,4),(6,5.6),(-6,5.6),(-8,4),(-8,-3.5))]],
               lambda n,c:'team' if n[1]>.6 else 'armor2'))
    G.both(stack([(2.2,-5.4),(7.6,-5.4),(8.6,-3.8),(8.6,3.8),(7,5.6),(2.2,5.6)],[(20,0),(42,0),(45,[0,.6,1,1,.8,0])],'armor','z'))   # armoured root
    G.both(stack([(2.2,-4.4),(6.4,-4.4),(7.4,-3),(7.4,3),(6,4.6),(2.2,4.6)],[(43,0),(82,[0,.4,.8,.8,.5,0])],'metal','z',(False,False)))  # rails
    G.add(box(-2.2,2.2,-2.6,3.2,14,88.5,'rail',('-z','+z'))); G.add(box(-2.6,2.6,-5.6,-2.4,20,82,'dark',('-z','+y')))
    G.both(box(.9,2.3,4.4,5.2,44,80,'dark',('-z','+z','-x')))       # cooling slots along the rail tops
    cl=stack([(-9.6,-7.4),(9.6,-7.4),(12.6,-4.4),(12.6,4.6),(9.6,7.6),(-9.6,7.6),(-12.6,4.6),(-12.6,-4.4)],[(0,.9),(.9,0),(3.8,0),(4.7,.9)],
             lambda n,c:'team' if n[1]>.3 else ('line' if abs(n[0])>.6 else 'armor2'),'z')
    G.add(cl,[(0,0,z) for z in(37,49,61,73)])
    pk=block(8.6,11.4,-3.5,3.5,42.4,48.4,'armor2',.5)
    G.both(pk); G.both(box(11.3,11.6,-1.2,1.2,43.4,47.4,'glow',('-x',)))
    mz=stack([(2.3,-4.6),(7.6,-4.6),(9.2,-2.8),(9.2,3),(7.4,5),(2.3,5)],[(80,.8),(81.5,0),(86,0),(88,0),(92,[0,1.2,2.2,2,1.6,0])],
             lambda n,c:'armor2' if c[2]>88 else 'amber' if c[2]>85.9 else 'armor','z')
    G.both(mz)
    G.child('heavyrailfirepoint1',(0,0,91.3))
    # ================= medium railguns on the shoulders
    def rt():
        return [stack(ccw([(-5.5,8.5),(5.5,8.5),(9.2,4),(9.2,-5),(6,-9.5),(-6,-9.5),(-9.2,-5),(-9.2,4)]),[(.8,1),(1.6,0),(2.2,0),(2.8,.8)],
                      lambda n,c:'team' if n[1]>.5 else 'armor2','y',(False,True)),
                block(-8.6,-5,1.6,10.6,-6.5,4.5,lambda n,c:'team' if n[1]>.5 else 'armor2',.7,'x'),
                block(5,8.6,1.6,10.6,-6.5,4.5,lambda n,c:'team' if n[1]>.5 else 'armor2',.7,'x'),
                block(-4,4,2,5.5,-12.5,-9.6,'armor2',.5)]
    def rb():
        L=[loft([[(x,y,z) for x,y in pts] for z,pts in((-7,((-3.4,-2.4),(3.4,-2.4),(4.5,-1),(4.5,2.6),(3.2,3.8),(-3.2,3.8),(-4.5,2.6),(-4.5,-1))),
                                                         (-4,((-3.4,-3.8),(3.4,-3.8),(4.5,-2.6),(4.5,2.6),(3.2,3.8),(-3.2,3.8),(-4.5,2.6),(-4.5,-2.6))),
                                                         (6,((-3.4,-3.8),(3.4,-3.8),(4.5,-2.6),(4.5,2.6),(3.2,3.8),(-3.2,3.8),(-4.5,2.6),(-4.5,-2.6))),
                                                         (8.5,((-2.8,-3),(2.8,-3),(3.8,-2),(3.8,2),(2.8,3),(-2.8,3),(-3.8,2),(-3.8,-2))))],
                lambda n,c:'team' if n[1]>.6 else 'armor2')]
        s=stack([(1.1,-2.6),(3.6,-2.6),(4.1,-1.6),(4.1,1.8),(3.2,2.8),(1.1,2.8)],[(8,0),(34,[0,.3,.5,.5,.3,0])],'metal','z',(False,False))
        L+=[s,s.mirror(),box(-1.1,1.1,-1.4,1.9,6,37,'rail',('-z','+z')),box(-1.5,1.5,-3.2,-1.2,8,33,'dark',('-z','+y'))]
        c=stack([(-4.2,-3.6),(4.2,-3.6),(5,-2.2),(5,2.4),(4,4),(-4,4),(-5,2.4),(-5,-2.2)],[(0,.5),(.5,0),(2.4,0),(2.9,.5)],
                lambda n,c:'team' if n[1]>.3 else 'armor2','z')
        L+=[c.xf(t=(0,0,z)) for z in(12,19,26)]
        m=stack([(1.2,-2.9),(4,-2.9),(4.9,-1.8),(4.9,2),(3.8,3.2),(1.2,3.2)],[(31,.5),(32.4,0),(35.2,0),(36.2,0),(38.6,[0,.8,1.3,1.2,1,0])],
                lambda n,c:'armor2' if c[2]>36.1 else 'amber' if c[2]>35.1 else 'armor','z')
        L+=[m,m.mirror()]
        return L
    RT,RB=rt(),rb()
    for i,sx in((1,-1),(2,1)):
        t=base.child('railturret%d'%i,(sx*47.3,33.1,7)); b=t.child('railbarrel%d'%i,(0,6.9,0)); b.child('railfirepoint%d'%i,(0,0,39))
        for p in RT: t.add(p)
        for p in RB: b.add(p)
    # ================= shield emitter: a low cyan dome in a well in the chest, under the main barrel
    E=base.child('emitter',(0,23.7,7.4))
    E.add(lathe([(0,7.8),(2.3,7.8),(2.9,7.2),(2.9,6.2)],['dark','metal','metal'],n=20,caps=(False,False)))
    E.add(lathe([(2,6.2),(2.6,5.6),(2.85,4.2),(3.0,2.2),(3.05,0)],['metal','glowC','glowC','glowC'],n=20,caps=(False,False)))
    for a in(0,90,180,270):
        E.add(block(-.9,.9,2,2.85,-7.6,-5.6,'armor2',.25).xf(rot('y',a)))
    E.child('emitterfirepoint1',(0,14.7,0))
    # ================= burning laser in a ball mount at the front of the chest; only the barrel turns
    F=base.child('flameturret1',(0,24.3,22.4))
    F.add(lathe([(0,7),(1.6,7),(2.6,6.5),(3.2,5.9),(1.9,5.6)],['dark','armor2','armor2','dark'],n=20,caps=(False,False)))
    FB=F.child('flamebarrel1',(0,7.3,0))
    R=5.5; prof=[(R*np.cos(t),R*np.sin(t)) for t in np.linspace(np.pi,0,9)]
    FB.add(lathe(prof,'armor','z',16,(False,False)))
    FB.add(lathe([(3.6,2.1),(4.8,3),(6.2,3),(6.2,2.6),(16,2.6),(16,3.1),(18.6,3.1),(18.6,2.6),(19.6,2.6),(19.6,3.1),(22.6,3.1),(23.6,2.3),(23.2,1.3)],
                 ['armor2','armor2','metal','metal','glowO','metal','dark','metal','dark','armor2','glowO','glowO'],'z',12,(False,True)))
    FB.add(stack([(-4.6,-3.4),(4.6,-3.4),(5.4,-2.2),(5.4,2.4),(4,3.6),(-4,3.6),(-5.4,2.4),(-5.4,-2.2)],[(5.2,.5),(5.8,0),(7.4,0),(8,.5)],
                 lambda n,c:'team' if n[1]>.5 else 'armor2','z'))
    fin=box(-.35,.35,2.4,3.9,8.5,15,'armor2'); FB.add(fin); FB.add(fin.xf(rot('z',90))); FB.add(fin.xf(rot('z',-90)))
    FB.child('flamefirepoint1',(0,0,24.1))
    # ================= painted details: kind, piece, centre, normal, up, width, height, mirrored?
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    Fw,U=(0,0,1),(0,1,0)
    d('text','heavyrailturret1',(26.85,20,4),(1,0,0),U,9.5,6.5,False,text='01'); d('text','heavyrailturret1',(-26.85,20,4),(-1,0,0),U,9.5,6.5,False,text='01')
    d('hatch','heavyrailturret1',(-18,27.5,-3),U,Fw,6.5,6,False); d('vent','heavyrailturret1',(18,27.5,-4),U,Fw,7,5,False)
    d('vent','heavyrailturret1',(26.85,18.5,-15),(1,0,0),U,12,5)
    d('text','base',(47,40.2,-61.5),U,Fw,12,9,False,text='01'); d('text','base',(-47,40.2,-61.5),U,Fw,12,9,False,text='01')
    d('hatch','base',(42,33,34.5),U,Fw,6,6)
    d('vent','base',(15,40.6,-74.5),U,Fw,10,5)
    d('hazard','base',(NX1+.05,13,-44),(1,0,0),U,12,3.5); d('hazard','base',(NX1+.05,13,44),(1,0,0),U,12,3.5)
    d('hazard','base',(NX1+.05,26,76),(1,0,0),U,10,2.5)
    d('stripe','base',(0,26.2,44),U,Fw,1.5,10,False)
    d('vent','heavyrailbarrel1',(0,7,5),U,Fw,10,8,False)
    return dict(root=base,decals=D,name='lozsilverback',radius=67.,height=72.,mid=(0,18.157400131225586,0),dirt_top=18)
