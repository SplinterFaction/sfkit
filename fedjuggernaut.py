"""Juggernaut, Federation tier 4 walking fortress on six legs.
Plan: a long armoured citadel slung between three pairs of massive legs. A central keep carries the main turret with one huge
orange particle gatling; squat gun bastions on the front corners carry the plasma cannons, rocket boxes ride the rear corners,
two open missile silo cells sit in the rear deck between them.
Layers, so every gun turns all the way round: deck (< 81) under the corner guns, corner guns (< 94) under the main turret's
body (> 94.5) and gatling (> 95); the keep under the main turret is narrow enough that the corner guns cannot reach it."""
from kit import *
from legs import *
from fedgoliath import heavy_crawler, sec
SC=1.0

def build():
    H=48.; base=Piece('pelvis',(0,H,0)); D=[]
    T=base.child('torso',(0,0,0)); base.child('dirt',(0,-H+2,-8))
    W_=lambda p:p.xf(t=(0,-H,0))
    add=lambda p,at=None:T.add(W_(p),at); both=lambda p:T.both(W_(p))
    def hm(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.55: return 'armor'
        if n[1]>.2 and n[2]>.3: return 'team'
        return 'armor' if c[1]>56 else 'armor2'
    gm=lambda n,c:'dark' if n[1]<-.3 else('armor' if n[1]>.5 else 'armor2')
    # ---- citadel: long armoured hull, deep keel
    add(loft([sec(58,(10,48),(17,53),(17,64),(10,68)),sec(49,(20,38),(29,44),(29,74),(21,79)),sec(-44,(20,38),(29,44),(29,76),(21,80)),
              sec(-58,(14,44),(22,48),(22,72),(14,76))],hm))
    for z in(26,0,-30): both(block(24,36,37,52,z-10,z+10,lambda n,c:'dark' if n[1]<-.3 else 'armor2',2.5,'x'))      # hip sockets
    # prow: layered wedge glacis, sensor slits
    g=lambda x,z:np.array([x,68+(58-z)/9*10 if z>49 else 78+(49-z)/20*1.6,z])
    both(slabon([g(2,56.5),g(7,56.5),g(20,44),g(20,36),g(2,36)][::-1],2,1,'team','armor2'))
    add(slabon([g(-1.2,56),g(1.2,56),g(1.2,37),g(-1.2,37)],1,.5,'armor2'))
    both(block(4,13,59,61.5,57.4,59,'glowO',.5,'x'))
    add(block(-8,8,46,52,56,60.5,'armor2',1.5,'x'))
    # flank walls: big armour plates between the hips, layered
    for z0,z1 in((5,20),(-25,-6)):
        both(slabon([(29.2,47,z1+3),(29.2,47,z0-3),(29.2,73,z0-1),(29.2,73,z1+1)],2.6,1.4,'armor','armor2'))
        both(slabon([(31.8,52,z1),(31.8,52,z0),(31.8,69,z0+1),(31.8,69,z1-1)],1.6,.8,'team','armor2'))
    both(slabon([(29.2,47,-36),(29.2,47,-54),(29.2,71,-52),(29.2,71,-37)],2,1,'armor2'))
    # ---- corner gun bastions
    BP=ccw([(-10,-11),(10,-11),(13,-3),(10,12),(-10,12),(-13,-3)])
    both(stack([(x+43,z+40) for x,z in BP],[(68,6),(74,0),(80,0),(81,1)],gm,'y'))
    both(stack([(x+43,z-36) for x,z in BP],[(68,6),(74,0),(80,0),(81,1)],gm,'y'))
    both(slabon([(56.2,72,32),(56.2,72,46),(56.2,79.5,46),(56.2,79.5,32)],1.2,.6,'team','armor2'))
    both(slabon([(56.2,72,-44),(56.2,72,-30),(56.2,79.5,-30),(56.2,79.5,-44)],1.2,.6,'team','armor2'))
    rg=lathe([(80.6,12.6),(81.5,12.6),(82,11.6)],['metal','amber'],n=22,caps=(False,True))
    both(rg.xf(t=(43,0,40))); both(rg.xf(t=(43,0,-36)))
    # deck between: walkway plates, rails along the deck edges
    both(slabon([(6,79.6,48),(20,79.6,48),(20,79.6,26),(6,79.6,26)][::-1],1,.5,'armor2'))
    both(slabon([(22,79.6,18),(28,79.6,18),(28,79.6,-22),(22,79.6,-22)][::-1],1,.5,'team','armor2'))
    for z in(-20,-10,0,10):
        both(box(27.6,28.4,80,85,z-.4,z+.4,'metal',('-y',)))
    both(box(27.6,28.4,84.4,85.2,-20.4,10.4,'metal'))
    # ---- keep: octagonal tower under the main turret
    KP=ccw([(-8,-18),(8,-18),(18,-8),(18,8),(8,18),(-8,18),(-18,8),(-18,-8)])
    add(stack([(x,z+4) for x,z in KP],[(78,1),(80,0),(88,0),(90,2)],lambda n,c:'dark' if n[1]<-.3 else('armor' if n[1]>.5 else 'team' if abs(n[2])>.9 and c[2]>0 else 'armor2'),'y'))
    add(lathe([(89.6,15.6),(90.6,15.6),(91.2,14.6)],['metal','amber'],n=28,caps=(False,True)).xf(t=(0,0,4)))
    for a in(45,135,225,315):
        add(slabon([(np.sin(np.radians(a))*13.2+np.cos(np.radians(a))*x,y,np.cos(np.radians(a))*13.2-np.sin(np.radians(a))*x+4) for x,y in((-5,81),(5,81),(5,87.5),(-5,87.5))],1,.5,'armor2'))
    # ---- rear deck: two open silo cells, exhaust block behind
    for x in(-10,10):
        add(block(x-7.5,x+7.5,78,82,-52,-36,gm,1,'y'))
        add(box(x-5,x+5,81.9,82.3,-49,-39,'dark'))
        add(lathe([(82.3,3.6),(84,3.6),(87,2.6),(89,0)],['metal','armor2','glowO'],n=10,caps=(False,False)).xf(t=(x,0,-44)))   # missile nose
        for s in(-1,1):                                                                                   # silo doors standing open
            add(block(x+s*6.6-.7,x+s*6.6+.7,82,91,-49.5,-38.5,lambda n,c:'team' if abs(n[0])>.9 and (n[0]>0)==(s>0) else 'armor2',.3,'y'))
            add(lathe([(-5.5,1.1),(5.5,1.1)],['amber'],'z',8).xf(t=(x+s*5.6,82.4,-44)))
    T.child('flare6_1',(10,90-H,-44)); T.child('flare6_2',(-10,90-H,-44))
    add(block(-16,16,58,78,-64,-54,lambda n,c:'dark' if n[1]<-.3 else('grille' if n[1]>.5 else 'armor2'),2))
    for x in(-10,0,10): add(block(x-3.5,x+3.5,62,74,-64.8,-63.4,'heat',.6,'z'))
    stk=lathe([(70,4),(86,4),(86.6,3.4),(91,3.4),(91.4,2.6),(90.6,1.8)],['armor2','metal','metal','dark','heat'],n=10,caps=(False,True))
    both(stk.xf(t=(20,0,-57)))
    for k in range(6): add(box(-4,4,46+k*3,47+k*3,-58.9,-58.2,'metal'))
    # ---- legs: three pairs
    heavy_crawler(base,H,[(38,-2,26,50)],r1=20,up=16,reach=38,W=17)
    heavy_crawler(base,H,[(38,-2,0,90)],r1=19,up=16,reach=31,W=17,i0=2)
    heavy_crawler(base,H,[(38,-2,-30,130)],r1=20,up=16,reach=38,W=17,i0=4)
    def tm(n,c): return 'dark' if n[1]<-.3 else('team' if n[1]>.5 else 'armor' if abs(n[0])<.8 else 'armor2')
    # ---- plasma cannons on the front bastions
    CB=ccw([(-9,-9),(9,-9),(10.5,-2),(8,10),(-8,10),(-10.5,-2)])
    cbody=stack(CB,[(0,2),(1.5,0),(7,0),(9.5,[3,3,2,4,2,3])],tm,'y')
    O1=((-6.5,-5),(6.5,-5),(7.5,-3.5),(7.5,3.5),(6,5.5),(-6,5.5),(-7.5,3.5),(-7.5,-3.5)); O2=((-7.5,-5.5),(7.5,-5.5),(8.8,-4),(8.8,4),(7,6.2),(-7,6.2),(-8.8,4),(-8.8,-4))
    O3=((-5.5,-4.5),(5.5,-4.5),(6.5,-3),(6.5,3),(5,4.5),(-5,4.5),(-6.5,3),(-6.5,-3))
    rz=lambda z,o:[(x,y,z) for x,y in o]
    cman=loft([rz(-7,O1),rz(0,O2),rz(7,O2),rz(10,O3)],lambda n,c:'team' if n[1]>.55 else 'armor2')
    cbar=lathe([(9,3.8),(14,3.8),(14,4.4),(16,4.4),(16,3.6),(29,3.4),(29,4.6),(31,4.6),(31,3.6),(32,3.6),(32,4.6),(34,4.6),(34,2.8),(32.5,2.2)],
               ['metal','armor2','metal','metal','glowO','glowO','glowO','dark','dark','dark','glowO','glowO','glowO'],'z',12,(False,True))
    shroud=stack([(-1.2,-1.8),(1.2,-1.8),(1.2,1.8),(-1.2,1.8)],[(16,0),(27,0)],'armor2','z')
    for i,s in((2,1),(3,-1)):
        R=T.child('turret%d'%i,(s*43,82-H,40))
        R.add(cbody); R.add(block(-5,5,5,9,-12.5,-8,'armor2',.8))
        B=R.child('barrel%d'%i,(0,6.5,1))
        B.add(lathe([(-10,2.8),(10,2.8)],['metal'],'x',12)); B.add(cman)
        S=B.child('slide%d'%i,(0,0,0)); S.add(cbar)
        for a in(0,120,240): S.add(shroud.xf(rot('z',a),(np.sin(np.radians(a))*-4.2,np.cos(np.radians(a))*4.2,0)))
        S.child('flare%d'%i,(0,0,34.5))
    # ---- rocket boxes on the rear bastions
    def rbox():
        L=[block(-11.5,11.5,-5.6,5.6,-10,10,lambda n,c:'dark' if n[1]<-.3 else('team' if n[1]>.5 else 'armor2' if abs(n[0])>.6 else 'armor'),1.2)]
        for x,y in TB:
            L.append(lathe([(9.4,1.9),(10.4,1.9),(10.4,1.25),(8.2,1.05)],['dark','metal','glowO'],'z',8,(False,True)).xf(t=(x,y,0)))
        L.append(block(-3.5,3.5,5.5,7.2,-7,3,'armor2',.5))
        L.append(box(-11.9,11.9,-.4,.4,-8,8,'armor2'))
        return L
    TB=[(x,y) for y in(2.6,-2.6) for x in(-7.8,-2.6,2.6,7.8)]; RB=rbox()
    for i,s in((4,1),(5,-1)):
        R=T.child('turret%d'%i,(s*43,82-H,-36))
        R.add(lathe([(0,8),(2,8),(3,6),(5.5,6)],['armor2','armor2','metal'],n=12,caps=(False,True)))
        for x in(-9.5,9.5): R.add(block(x-1.2,x+1.2,2,8,-4,4,'armor2',.5))
        B=R.child('barrel%d'%i,(0,6.8,0))
        B.add(lathe([(-11.6,1.8),(11.6,1.8)],['metal'],'x',10))
        for p in RB: B.add(p)
        for k,(x,y) in enumerate(TB): B.child('flare%d_%d'%(i,k+1),(x,y,10.8))
    # ---- main turret: wide armoured head on the keep, one huge gatling
    M=T.child('turret1',(0,90.6-H,4))
    M.add(lathe([(0,13.5),(4,13.5)],['dark'],n=20,caps=(False,False)))
    half=[(12,24),(21,16),(25,4),(25,-14),(20,-22),(10,-25)]; plan=half+[(-x,z) for x,z in half[::-1]]
    def mm(n,c):
        if n[1]<-.3: return 'dark'
        if .3<n[1]<.95: return 'team'
        if abs(n[1])<.3: return 'armor2'
        return 'armor'
    M.add(stack(plan,[(3.6,3),(5.4,0),(12,0),(13.4,1.4)],mm))
    CH=ccw([(-24,12.6),(20,12.6),(23,16.5),(15,23),(4,25),(-20,25),(-24,21)])
    def cm(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.3 and n[2]>.3: return 'team'
        if .3<n[1]<.95 and abs(n[0])>.3: return 'team'
        if n[1]>.3: return 'armor'
        return 'armor2'
    M.both(stack(CH,[(10.5,.8),(11.3,0),(21,0),(24,3)],cm,'x'))
    M.add(stack([(-10.5,-18),(10.5,-18),(10.5,-25),(-10.5,-25)],[(12.6,0),(19,0),(20.5,1)],lambda n,c:'armor2' if n[1]<.5 else 'grille','y',(False,True)))
    cap=lathe([(-8,2.3),(-7.4,2.6),(-4,2.6),(-4,2.1),(-3,2.1),(-3,2.6),(1,2.6),(1.6,2.2)],['metal','armor2','metal','glowO','metal','armor2','metal'],'x',10)
    M.add(cap,[(0,22.4,-20.5),(0,22.4,-23.2)])
    for x,h in((-19,18),(19,11)): M.add(lathe([(25,.9),(27,.8),(27.3,.35),(27+h,.18)],['dark','metal','dark'],n=5).xf(t=(x,0,-12)))
    M.add(block(13,20,25,27.6,-6,1,'armor2',.6)); M.add(lathe([(25,3.4),(27.5,3.4),(28,2.6),(29,2.6)],['metal','dark','glowO'],n=10,caps=(False,True)).xf(t=(-16,0,-2)))
    for k in range(3): M.both(lathe([(0,1.3),(4.2,1.3),(4.2,.85),(3,.7)],['dark','metal','dark'],'z',8,(False,True)).xf(rot('y',30)@rot('x',-20),(20.6-k*.9,18,15+k*2.2)))
    G=M.child('barrel1',(0,16.5,6))
    G.add(lathe([(-10.6,3.2),(10.6,3.2)],['metal'],'x',12))
    Q1=((-7,-5),(7,-5),(8.5,-3.5),(8.5,5),(6.5,7),(-6.5,7),(-8.5,5),(-8.5,-3.5)); Q2=((-9,-8),(9,-8),(10.4,-6.4),(10.4,6),(8,8.4),(-8,8.4),(-10.4,6),(-10.4,-6.4))
    Q3=((-7.5,-6.5),(7.5,-6.5),(8.8,-5),(8.8,4.6),(6.8,6.8),(-6.8,6.8),(-8.8,4.6),(-8.8,-5))
    G.add(loft([rz(-10,Q1),rz(-6,Q2),rz(21,Q2),rz(24,Q3)],lambda n,c:'team' if n[1]>.6 else 'armor2'))
    G.add(block(8.6,12,-3,3,2,16,'armor2',.5)); G.add(block(-12,-8.6,-3,3,2,16,'armor2',.5))
    for s in(-1,1): G.add(box(s*11.9-.2,s*11.9+.2,-1.2,1.2,4,14,'glowO'))
    # fixed shroud rings around the spinning cluster, orange coils between
    ring=lathe([(0,9.4),(3,9.4),(3,8.2),(0,8.2)],['armor2','armor2','metal','dark'],'z',16,(False,False))
    G.add(ring,[(0,0,26),(0,0,44)])
    G.add(lathe([(24,7.4),(26,7.4)],['metal'],'z',16,(False,False)))
    G.add(lathe([(56,8.4),(58,8.4),(58,7.2),(56,7.2)],['armor2','armor2','metal','dark'],'z',16,(False,False)))
    G.child('flare1',(0,0,63))
    SP=G.child('spin1',(0,0,0))
    SP.add(lathe([(24,7),(25,7.6),(28,7.6),(28,4.6),(59,4.6),(59,7),(61.5,7),(61.5,2.5)],['armor2','metal','metal','dark','metal','metal','dark'],'z',12,(True,False)))
    bar=lathe([(28,1.8),(40,1.8),(40,2.2),(43,2.2),(43,1.8),(59,1.8),(59,2.2),(62.5,2.2),(62.5,1.2),(61.5,.9)],
              ['metal','glowO','glowO','glowO','metal','metal','dark','dark','glowO'],'z',8,(False,True))
    SP.add(bar,[(4.8*np.cos(a),4.8*np.sin(a),0) for a in np.radians(np.arange(6)*60+30)])
    # ---- painted details
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    U,F=(0,1,0),(0,0,1)
    d('text','turret1',(25.05,8.5,-5),(1,0,0),U,10,6,False,text='04'); d('text','turret1',(-25.05,8.5,-5),(-1,0,0),U,10,6,False,text='04')
    d('vent','turret1',(0,20.6,-21.5),U,F,9,5,False)
    d('hatch','torso',(13,80.7-H,37),U,F,7,7)
    d('hazard','torso',(0,81.6-H,-35.6),U,F,30,2,False); d('hazard','torso',(0,81.6-H,-52.4),U,F,30,2,False)
    d('vent','torso',(0,78.05-H,-59),U,F,14,6,False)
    return dict(root=base,decals=D,name='fedjuggernaut',radius=93.,height=115.,mid=(0,57,0),scale=SC,dirt_top=30,palette=FED)
