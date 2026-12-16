"""Emperor Scorpion, Loz Alliance tier 3 artillery / flak tank. Piece names and tree match ref/lozemperorscorpion.s3o.
The Scorpion grown up: heavy segmented pincers with layered armour, an oval carapace of plates, the abdomen arched over
twin rear wheels, and the huge cannon carried by a curled tail on the turret, with a counterweight behind the breech."""
from kit import *
from scorpion import ccw,oval,seg,drum
def convex(p):
    p=np.array(ccw(p)); cr=[(lambda u,v:u[0]*v[1]-u[1]*v[0])(p[i]-p[i-1],p[(i+1)%len(p)]-p[i]) for i in range(len(p))]
    assert min(cr)>-1e-6,(p,cr); return p
def build():
    base=Piece('base',(0,0,0)); D=[]
    TP=(0,20.1,-13.75)
    def topm(top,side='armor2'):
        return lambda n,c:'dark' if n[1]<-.3 else (top if n[1]>.3 else side)
    # ================= head: keel between the front wheel pairs, a carapace over them
    base.add(stack([(-8,49),(8,49),(10,46),(10,12),(-10,12),(-10,46)],[(4,1),(5.5,0),(15,0),(16.2,.8)],
                   lambda n,c:'dark' if n[1]<-.3 else 'armor2','y',(True,False)))
    HD=convex([(0,50.5),(8.5,49.5),(14.5,45.5),(17.6,37),(18.4,26),(17.6,14),(-17.6,14),(-18.4,26),(-17.6,37),(-14.5,45.5),(-8.5,49.5)])
    def hdm(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.3 and n[2]>.35: return 'team'
        if n[1]>.3: return 'armor'
        return 'armor2'
    base.add(stack(HD,[(15.6,1),(17,0),(19.5,0),(22.5,[3.4,3,2.6,2.2,1.6,0,1.6,2.2,2.6,3,3.4])],hdm,'y'))
    base.add(slabon([(-1.8,22.5,46),(1.8,22.5,46),(1.8,22.5,16),(-1.8,22.5,16)],1.,.5,'dark'))
    base.both(slabon([(3,22.5,44.5),(7.5,22.5,44.5),(13,22.5,31),(13,22.5,22),(3,22.5,22)],1.1,.55,'team','armor2'))
    base.both(slabon([(5,23.6,40),(7.2,23.6,40),(10.4,23.6,31),(5,23.6,31)],.7,.35,'armor2'))       # second layer
    for x,z in((4.4,49.4),(9.4,48.6)): base.both(block(x-1.6,x+1.6,18.2,19.7,z,z+1,'glow',.3,'x'))
    base.add(block(-6,6,9,13.5,48.5,51,'armor2',.8,'x'))                                      # bumper
    base.both(lathe([(0,1.4),(2.6,1.4),(2.6,1.0),(3.4,1.0)],['metal','metal','dark'],'z',8,(True,False)).xf(t=(7,11,50.6)))  # tow lugs
    # head flank skirts over the wheels
    for z0,z1 in((16,26),(27.5,35.5)):
        base.both(slabon([(18.35,16.4,z1),(18.35,16.4,z0),(18.35,19.2,z0),(18.35,19.2,z1)],.9,.45,'armor2'))
    # ================= thorax: wide oval, a ring of layered carapace plates round the turret ring
    TH=oval(0,-7,29,20,20)
    def thm(n,c):
        if n[1]<-.3: return 'dark'
        if abs(n[1])<.3: return 'armor2'
        return 'armor'
    base.add(stack(TH,[(9,3.5),(11,0),(15.6,0),(19,4.5)],thm,'y'))
    lo=np.array(TH); hi=inset(np.array(ccw(TH)),4.5)
    if area2(np.array(TH))<0: hi=hi[::-1]
    for i in range(len(TH)):
        a,b=lo[i],lo[(i+1)%len(TH)]; c,d=hi[(i+1)%len(TH)],hi[i]
        cz=(a[1]+b[1])/2
        if cz>8 or abs((a[0]+b[0])/2)<6 and cz<-20: continue     # skip under the head and the tail
        q=[(a[0],15.6,a[1]),(b[0],15.6,b[1]),(d[0],19,d[1]) if False else (c[0],19,c[1]),(d[0],19,d[1])]
        q=np.array(q); m=q.mean(0); q=m+(q-m)*[.86,.86,.86]
        base.add(slabon(q,.9,.45,'team' if i%4==1 else 'armor2'))
    base.add(lathe([(17.6,15.6),(19.4,15.6),(19.8,14.6)],['dark','amber'],n=32,caps=(False,True)).xf(t=(0,0,TP[2])))
    # side light bars on the thorax rim
    base.both(box(28.4,29.6,12.4,13.6,-12,-2,'glow',('-x',)))
    # ================= abdomen: three arched segments over the twin rear wheels, a keel between them
    WR,WZ=10.65,-36.6
    wtop=lambda z0,z1:max(WR+np.sqrt(max(0,WR*WR-(z-WZ)**2)) for z in np.linspace(z1,z0,40))
    AB=((-27.6,-34.5,26.5),(-33.5,-40.5,23),(-39.5,-46,19.8))
    for i,(z0,z1,w) in enumerate(AB):
        inn=wtop(z0,z1)+1.; yt=inn+4.2
        def ring(w,yt,inn):
            return ccw([(-17.4,inn),(17.4,inn),(w,inn-2.6),(w+.5,yt-4.6),(w-4,yt-.8),(w-9,yt),(-(w-9),yt),(-(w-4),yt-.8),(-(w+.5),yt-4.6),(-w,inn-2.6)])
        def am(n,c,i=i):
            if n[1]<-.3: return 'dark'
            if n[1]>.6: return 'team' if i%2==0 else 'armor'
            if n[1]>.3: return 'armor'
            return 'armor2'
        R0=ring(w,yt,inn); R1=ring(w-1.8,yt-1.4,inn)
        sc=lambda R,z,yo=0:[(x,y+yo,z) for x,y in R]
        base.add(loft([sc(R0,z0,-1.),sc(R0,z0-1.4),sc(R1,z1+.7),sc(R1,z1,-.9)],am))
        if i==1: AT=yt
        if i==2:
            LT=(inn,yt); za,zb=z0-1.4,z1+.7; yz=lambda z:yt-1.4*(za-z)/(za-zb)
            base.both(slabon([(2.6,yz(za-.6),za-.6),(8.6,yz(za-.6),za-.6),(8.6,yz(zb+.4),zb+.4),(2.6,yz(zb+.4),zb+.4)][::-1],.9,.45,'grille','armor2'))
    base.add(stack([(-4.6,-27),(4.6,-27),(4.6,-45.5),(-4.6,-45.5)],[(4.5,.6),(5.5,0),(LT[0]-.5,0)],lambda n,c:'dark' if n[1]<-.3 else 'armor2','y',(True,False)))
    base.add(slabon([(-3.6,6,-45.5),(3.6,6,-45.5),(3.6,13,-45.5),(-3.6,13,-45.5)],.7,.35,'heatgrille','armor2'))
    base.both(block(8,13,LT[1]-5.2,LT[1]-3.8,-46.4,-45.4,'heat',.35,'z'))
    # rear exhaust stacks either side of the abdomen
    for x in(24,):
        ex=stack([(-34,9),(-28,9),(-28,17),(-31,20),(-34,20)],[(x-3.2,.5),(x-2.6,0),(x+2.6,0),(x+3.2,.5)],lambda n,c:'heatgrille' if n[2]<-.8 else ('armor' if n[1]>.5 else 'armor2'),'x')
        base.both(ex)
    # ================= pincers: five convex segments, layered armour
    SEGS=[([(26,-24),(33,-25),(40,-17),(40.5,-9),(32,-6.5),(26,-12)],8.5,18.5,'armor'),                         # upper arm
          ([(35,-4),(41.5,-3),(43.5,8),(43,21),(39.5,27),(30,26.5),(26.5,19),(27,7),(30,-1.5)],7,21,'armor'),     # hand
          ([(43.6,23),(43.4,34.6),(35,34.6),(36.6,28.4)],8,19.8,'team'),                                        # fixed finger
          ([(43.2,35.6),(41.6,43.6),(33.6,46),(33.6,38),(35,35.6)],8.6,19.2,'team'),
          ([(41,44.8),(36.6,50.6),(27,53),(33.8,47)],9.2,18.4,'team'),                                          # its tip
          ([(26.5,28),(33,28.2),(31.4,34),(28.5,40),(23.5,43),(23.4,34)],8.8,18.6,'team'),                      # moving finger
          ([(28.6,41),(25,48),(21.4,49.6),(22.8,44.4)],9.4,17.8,'team')]
    for poly,y0,y1,top in SEGS:
        base.both(stack(convex(poly),[(y0,1.2),(y0+1.6,0),(y1-3.4,0),(y1,1.6)],topm(top),'y'))
    # layered armour: big plate on the hand, a smaller one on it, plates on the arm and fingers
    hp=inset(convex(SEGS[1][0]),3.2); base.both(slabon([(x,21,z) for x,z in hp],1.2,.6,'team','armor2'))
    base.both(slabon([(32,22.2,4),(38.5,22.2,4),(39,22.2,19),(32,22.2,20.5)][::-1],1.,.5,'armor','armor2'))
    ap=inset(convex(SEGS[0][0]),2.8); base.both(slabon([(x,18.5,z) for x,z in ap],1.,.5,'team','armor2'))
    fp=inset(convex(SEGS[2][0]),1.6); base.both(slabon([(x,19.6,z) for x,z in fp],.8,.4,'armor2'))
    # outer skirt plates on the hand
    for z0,z1 in((-1,9),(10.5,19.5)):
        base.both(slabon([(43.3,10,z1),(43.3,10,z0),(43.3,17.5,z0),(43.3,17.5,z1)],1.1,.55,'armor2'))
    base.both(box(26.3,27,12,13.6,9,19,'glow',('+x','-y','-z','+z')))                        # light on the inner jaw
    # knuckles between the segments
    kn=lathe([(-2.4,2.6),(-1.6,3.2),(1.6,3.2),(2.4,2.6)],['metal','amber','metal'],'x',10)
    base.both(kn.xf(rot('y',-55),(32.5,13.5,-3.5)))
    base.both(lathe([(22,3.4),(26,3.4),(26,2.6),(28,2.6)],['metal','amber','metal'],'x',12,(False,False)).xf(t=(0,13.5,-14)))   # shoulder
    # ================= running gear
    small=drum(7.5,4.4,10,16); big=drum(10.65,5.2,12,11)
    for nm,off,dr in(('wheels1',(0,7.5,35.83),small),('wheels2',(0,7.5,20.43),small),('wheels3',(0,10.65,-36.6),big)):
        w=base.child(nm,off)
        for p in dr[0]: w.add(p,dr[1])
    for z in(35.83,20.43): base.add(lathe([(-11.6,2.4),(11.6,2.4)],'metal','x',10,(False,False)).xf(t=(0,7.5,z)))
    base.add(lathe([(-5.8,2.8),(5.8,2.8)],'metal','x',10,(False,False)).xf(t=(0,10.65,-36.6)))
    # ================= turret: low base plate, two cheeks with a gun bay between, a curled tail carrying the cannon
    T=base.child('turret',TP)
    half=[(5,12.4),(10.5,7.5),(12.8,0),(10.5,-7.5),(5,-12.2)]; plan=half+[(-x,z) for x,z in half[::-1]]
    T.add(stack(plan,[(-.6,2.6),(1.6,0),(3.2,0),(4.2,1.2)],lambda n,c:'dark' if n[1]<-.1 else ('armor' if n[1]>.5 else 'armor2'),caps=(False,True)))
    def chm(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.5: return 'team'
        if n[0]>.5: return 'armor'
        return 'armor2'
    cheek=stack([(6.4,3.5),(6.4,6.5),(2.5,11.5),(-3,13),(-6.4,11),(-6.6,3.5)],[(5.6,.5),(6.3,0),(10.6,0),(11.4,.8)],chm,'x')
    T.both(cheek)
    T.add(stack([(-5.6,6),(5.6,6),(5.6,9),(-5.6,9)],[(10,0),(12.5,0)],'armor2','z') if False else block(-5.6,5.6,3.8,7.4,1,11,'armor2',.8))   # glacis between the cheeks
    BP=(0,14,-8)                                                     # barrel pivot relative to the turret
    # tail root: wedge climbing from the base plate's back, then the curled segments
    T.add(stack([(-8,3.6),(-12.4,3.6),(-13,7),(-21,10.6),(-19.5,13.6),(-14,11.6),(-9,7.6)],[(-4.6,.4),(-4,0),(4,0),(4.6,.4)],lambda n,c:'team' if n[1]>.6 else 'armor2','x'))
    pts=[(0,11.5,-19.5),(0,15,-24),(0,20,-26.5),(0,25,-25.5),(0,28.5,-21.5),(0,29,-15.5)]
    ws=[10,9.4,8.8,8.2,7.6]
    for k,(a,b) in enumerate(zip(pts,pts[1:])):
        a=np.array(a,float); b=np.array(b,float); dd=b-a; a2=a+dd*.03; b2=b-dd*.03
        upv=np.cross(nrm(dd),(1,0,0))
        T.add(seg(a2,b2,ws[k],7.2-k*.4,lambda n,c,upv=upv:'team' if (n@upv)<-.6 else ('armor2' if abs(n[0])>.6 else 'armor'),up=-upv,taper=.93))
        if k: T.add(lathe([(-ws[k]/2-.7,2.6),(ws[k]/2+.7,2.6)],'metal','x',10).xf(t=tuple(a)))
        # crown: a small fin with a light on top of every segment
        m=(a+b)/2; o=-upv*(3.6-k*.2)
        fin=loft([[m+o+(-.5,0,0)+dd*.22,m+o+(.5,0,0)+dd*.22,m+o+(.5,0,0)-dd*.22,m+o+(-.5,0,0)-dd*.22],
                  [m+o*1.75+(-.3,0,0)+dd*.05,m+o*1.75+(.3,0,0)+dd*.05,m+o*1.75+(.3,0,0)-dd*.2,m+o*1.75+(-.3,0,0)-dd*.2]],
                 lambda n,c:'glowO' if n@(-upv)>.7 else 'armor2')
        T.add(fin)
    # yoke: plates from the tail tip down to the trunnion
    T.both(stack([(-4,12),(-13,10.5),(-16,16.5),(-17,24),(-14.8,28),(-11.5,25.5),(-7.5,19)],[(5.6,.4),(6.2,0),(8.6,0),(9.2,.4)],
                 lambda n,c:'team' if n[1]>.5 else ('armor' if n[0]>.5 else 'armor2'),'x'))
    T.both(lathe([(8.4,3.6),(9.8,3.6),(10.4,2.8)],['amber','metal'],'x',12,(False,True)).xf(t=BP))
    # fittings: smoke dischargers on the cheeks, sight, antennas, lamps
    for k in range(3): T.both(lathe([(0,1.2),(3.6,1.2),(3.6,.8),(2.6,.7)],['dark','metal','dark'],'z',8,(False,True)).xf(rot('y',20)@rot('x',-35),(7.4+k*1.5,11.2-k*.3,1.6-k*.9)))
    T.add(lathe([(12.6,1.9),(15,1.9),(15.4,1.4),(16.4,1.4)],['metal','dark','glow'],n=10,caps=(False,True)).xf(t=(-8.4,0,-1.5)))
    for x,h in((-9.6,12),(9.6,8)): T.add(lathe([(11.4,.7),(13.4,.6),(13.6,.25),(13.6+h,.15)],['dark','metal','dark'],n=5).xf(t=(x,0,-5.2)))
    T.both(block(7.2,10,7.6,8.8,6.3,7.1,'glow',.3,'x'))
    # ================= cannon: counterweighted breech, recoil cylinders, long barrel, big muzzle brake
    B=T.child('cannonbarrel1',BP)
    B.add(stack([(-4.4,-4),(4.4,-4),(4.8,-1.5),(4.8,2.5),(3.4,4.4),(-3.4,4.4),(-4.8,2.5),(-4.8,-1.5)],[(-8,1.4),(-6.6,0),(7,0),(9.5,1.4)],
                lambda n,c:'team' if n[1]>.6 else 'armor2','z'))
    B.add(stack([(-4,-3.4),(4,-3.4),(4.4,-1),(4.4,2.2),(3.2,3.8),(-3.2,3.8),(-4.4,2.2),(-4.4,-1)],[(-8.6,0),(-8,0)],'dark','z',(True,False)))
    for z in(-6.5,-3.6): B.add(stack([(-5.1,-3.4),(5.1,-3.4),(5.1,3.4),(-5.1,3.4)],[(z,.3),(z+.4,0),(z+1.6,0),(z+2,.3)],lambda n,c:'amber' if abs(n[0])>.5 else 'metal','z'))
    B.both(lathe([(3,1.7),(20,1.7),(20,2.1),(23,2.1),(23,1.4)],['metal','armor2','armor2','dark'],'z',10,(False,True)).xf(t=(3.2,-2.4,0)))  # recoil cylinders
    B.add(lathe([(9.5,3.6),(9.5,3),(16,2.8),(16,3.4),(19,3.4),(19,2.8),(40,2.6),(40,3.2),(43,3.2),(43,2.6),(52,2.6),(52,3.0)],
                ['metal','metal','metal','glowO','metal','metal','armor2','metal','metal','metal','metal'],'z',14,(False,False)))
    sl=stack([(-3.8,-3.6),(3.8,-3.6),(4.6,-1),(4.6,1.6),(3.4,3.9),(-3.4,3.9),(-4.6,1.6),(-4.6,-1)],[(9,.6),(10,0),(26,0),(30,[0,0,1.2,1.2,1.4,1.4,1.2,1.2])],
             lambda n,c:'team' if n[1]>.6 else 'armor','z')
    B.add(sl)
    mz=stack([(-3.8,-3.4),(3.8,-3.4),(4.4,-1.6),(4.4,1.6),(3.8,3.4),(-3.8,3.4),(-4.4,1.6),(-4.4,-1.6)],[(51,.8),(52.2,0),(60,0),(61,.7)],
             lambda n,c:'armor2' if abs(n[2])>.5 else ('team' if n[1]>.6 else 'armor2'),'z')
    B.add(mz)
    for z in(53.6,56.6): B.both(box(4.4,4.8,-1.6,1.6,z,z+1.6,'glowO',('-x',)))
    B.add(lathe([(60.9,2.2),(60.9,1.6),(59.8,1.4)],['dark','glowO'],'z',12,(False,True)))
    B.child('cannonbarrelfirepoint1',(0,0,61))
    # ================= decals
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    F,U=(0,0,1),(0,1,0)
    d('text','base',(0,AT-.7,-37),U,F,13,8,False,text='99')
    d('text','base',(35.4,23.2,12),U,F,6,5.4,False,text='99'); d('text','base',(-35.4,23.2,12),U,F,6,5.4,False,text='99')
    d('vent','turret',(0,4.2,-6.5),U,F,7,4,False)
    d('vent','base',(12.5,22.5,17.5),U,F,5,3); d('hatch','base',(0,23.4,25),U,F,0,0,False) if False else None
    d('hazard','base',(0,AT-.7,-31.6),U,F,14,1.6,False)
    d('hatch','base',(0,23.5,35),U,F,0.1,0.1,False) if False else None
    d('vent','base',(29.3,13.5,-22),(1,0,0),U,6,3) if False else None
    return dict(root=base,decals=D,name='lozemperorscorpion',radius=60.68001937866211,height=47.,mid=(-0.0,18.0,0.0),scale=1.,dirt_top=12)
