"""Luger, Loz Alliance tier 2 self-propelled plasma artillery. Piece names and tree match ref/lozluger.s3o.
Plan: a broad octagonal hull with the four wheels in deep corner notches and two spade trails behind;
asymmetric like the original: a fat howitzer on the left of the deck, a sunken bay of four round purple plasma tanks on the right."""
from kit import *
SC=.65                                    # design units -> elmos
E=lambda *a: tuple(x/SC for x in a)       # original elmo offsets -> design units
def ccw(p):
    p=[tuple(map(float,x)) for x in p]
    return p if area2(np.array(p))>0 else p[::-1]
def tube(path,r,mat,n=8):
    """pipe along a 3d polyline, open ends"""
    P=np.asarray(path,float); T=[]
    for i in range(len(P)):
        a,b=P[max(i-1,0)],P[min(i+1,len(P)-1)]; T.append(nrm(b-a))
    u=nrm(np.cross(T[0],(0,1,0)) if abs(T[0][1])<.9 else np.cross(T[0],(1,0,0))); R=[]
    for p,t in zip(P,T):
        u=nrm(u-t*(u@t)); v=np.cross(t,u)
        R.append([p+(np.cos(k*2*np.pi/n)*u+np.sin(k*2*np.pi/n)*v)*r for k in range(n)])
    return loft(R,mat,(False,False))
def drum(r,w,n):
    c=lathe([(-w,r*.45),(-w,r*.72),(-w+.8,r*.9),(w-.8,r*.9),(w,r*.72),(w,r*.45)],['metal','dark','rubber','dark','metal'],'x',16,(False,False))
    hub=lathe([(w-1.6,r*.45),(w-1.6,r*.2),(w+.7,r*.16)],['dark','metal'],'x',10,(False,True))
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
    TP=E(-12.76,17.58,-4.25)              # turret pivot, design units (-19.6,27.0,-6.5)
    BY=17.                                # barrel trunnion above the turret pivot (world y 44)
    def hm(n,c):
        if n[1]<-.3: return 'dark'
        if .3<n[1]<.97 and n[2]>.25: return 'team'
        if n[1]>.3: return 'armor'
        return 'armor2'
    # ---- lower hull: octagon with the four wheel notches cut out of its corners
    half=[(15,49),(23,45),(23,26.5),(43,26.5),(47,20),(47,-20),(43,-26.5),(23,-26.5),(23,-44),(17,-49)]
    plan=ccw(half+[(-x,z) for x,z in half[::-1]])
    base.add(stack(plan,[(5,3),(8.5,0),(18,0)],hm,'y',(False,False)))
    # ---- upper decks: gun side (left, x<7) full length, right side front and rear blocks round the tank bay
    def deck(pts,hts,ins_fn):
        p=ccw(pts); ins=[ins_fn(a,b) for a,b in zip(p,p[1:]+p[:1])]
        return stack(p,[(hts[0],0),(hts[1],0),(hts[2],ins)],hm,'y',(False,True))
    def edge_ins(a,b):
        mx,mz=(a[0]+b[0])/2,(a[1]+b[1])/2
        if abs(a[0]-7)<.01 and abs(b[0]-7)<.01: return 0               # seam between decks
        if abs(abs(a[1])-19)<.01 and abs(abs(b[1])-19)<.01 and mx>6: return 0   # bay walls
        if mz>40: return 12                                             # glacis
        if mz<-42: return 4
        return 3
    A=[(7,46),(-15,46),(-23,42),(-23,26.5),(-43,26.5),(-47,20),(-47,-20),(-43,-26.5),(-23,-26.5),(-23,-44),(-17,-48),(7,-48)]
    base.add(deck(A,(18,21,26),edge_ins))
    Bf=[(7,19),(47,19),(47,20),(43,26.5),(23,26.5),(23,42),(15,46),(7,46)]
    base.add(deck(Bf,(18,21,26),edge_ins))
    Cr=[(x,-z) for x,z in Bf]
    base.add(deck(Cr[::-1],(18,21,26),lambda a,b:edge_ins(a,b) if (a[1]+b[1])/2>-40 else 4))
    # outer bay wall: low, so the tanks show from the side
    base.add(stack(ccw([(41,-19),(47,-19),(47,19),(41,19)]),[(18,0),(21.5,0),(23.5,[0,2,0,0])],hm,'y',(False,True)))
    base.add(box(7,41,17.2,18.2,-19,19,'dark',('-y','-x','+x','-z','+z')))          # bay floor
    for z in(-8.5,8.5): base.add(box(41,41.8,19,21,z-4,z+4,'glow',('-x','-y')))    # bay wall light slots
    # ---- tank bay: the round tanks live in their own piece; a manifold on the seam feeds the gun
    base.add(block(1,9,26,30,-5,5,'armor2',.8,'y'))
    base.add(lathe([(29.5,2.4),(31,2.4),(31.6,1.6)],['metal','glowP'],n=10,caps=(False,True)).xf(t=(5,0,0)))
    # ---- glacis: team chevrons on the gun side, lamps in the nose
    base.add(slabon([(-36,26,12),(-5,26,12),(-5,26,31),(-28,26,31)],1.,.5,'team','armor2'))
    base.add(slabon([(-44.5,26,-17),(-38,26,-17),(-38,26,22),(-44.5,26,18)],1.,.5,'team','armor2'))
    base.add(slabon([(-2,26,22),(-2,26,33),(4,26,33),(4,26,22)],1.,.5,'armor2'))
    base.add(slabon([(9.5,26,21),(19.5,26,21),(19.5,26,33),(9.5,26,33)],1.,.5,'team','armor2'))
    base.add(slabon([(22,26,20.6),(42,26,20.6),(42,26,23.4),(22,26,23.4)],1.,.5,'armor2'))
    for x in(-12,-4,4,12): base.add(block(x-2.6,x+2.6,13,15,48.3,49.6,'glow',.35,'x'))
    base.add(block(-14,14,7,11.5,48,51,'armor2',1.,'x'))                             # bumper
    # ---- engine deck behind the turret, heat in the stern
    base.add(slabon([(-38,26,-27),(-38,26,-41),(-12,26,-41),(-12,26,-27)],1.2,.6,'grille','armor2'))
    base.add(block(-26.6,-23.4,25.4,29.6,-42,-26,'armor2',.6))
    for x in(-32,-18): base.add(block(x-5,x+5,12,13.6,-49.9,-48.6,'heat',.3,'z')); base.add(block(x-5,x+5,9,10.6,-49.9,-48.6,'heat',.3,'z'))
    base.add(slabon([(8.5,26,-21.5),(19.5,26,-21.5),(19.5,26,-42),(8.5,26,-42)],1.,.5,'team','armor2'))
    base.add(slabon([(22,26,-20.6),(42,26,-20.6),(42,26,-23.4),(22,26,-23.4)],1.,.5,'armor2'))
    # turret ring
    base.add(lathe([(25.4,16.2),(26.6,16.2),(27.05,15.4),(27.05,13)],['metal','amber','amber'],n=28,caps=(False,True)).xf(t=(TP[0],0,TP[2])))
    # ---- flank skirts
    for z0,z1 in((-18,-3),(3,18)):
        base.both(slabon([(47,9.5,z0),(47,9.5,z1),(47,16.5,z1),(47,16.5,z0)],1.1,.5,'team' if z0<0 else 'armor2','armor2'))
    # ---- spade trails: arms from the rear wings past the rear wheels, digging spades at the tail
    arm=beam((42,15.5,-24),(42,10,-47),8,4,lambda n,c:'team' if n[1]>.5 else ('dark' if n[1]<-.5 else 'armor2'))
    ram=lathe([(0,1.3),(10,1.3),(10,.8),(22,.8)],['metal','metal','metal'],'z',8,(True,True)).xf(rot('x',-19),(42,19.5,-24.5))
    spade=stack([(-46,13),(-50,13),(-54,2),(-50.5,.8),(-47.5,8)],[(36.5,.6),(37.5,0),(46.5,0),(47.5,.6)],
                lambda n,c:'team' if n[1]>.4 else ('dark' if n[1]<-.3 else 'armor2'),'x')
    pin=lathe([(36,1.7),(48,1.7)],['amber'],'x',10,(True,True)).xf(t=(0,10,-48.5))
    for p in(arm,ram,spade,pin): base.both(p)
    # axle housings
    ax=lathe([(19,2.6),(25,2.6),(25,1.8),(26.5,1.8)],['dark','metal','metal'],'x',10,(False,True))
    for z in(37.9,-37.9): base.both(ax.xf(t=(0,9.5,z)))
    # ---- wheels: big lugged drums in the corner notches
    dr=drum(9.5,5,12)
    for nm,z in(('frontwheels',37.9),('rearwheels',-37.9)):
        w=base.child(nm,(0,9.5,z))
        for p in dr: w.add(p,[(-31,0,0),(31,0,0)])
    # ================= plasma tanks
    TK=base.child('tanks',E(14.35,16.51,0))    # (22.1,25.4,0)
    ty=TK.off[1]
    y0=18-ty
    tank=lathe([(y0,6.8),(y0+1.6,6.8),(y0+1.6,5.9),(y0+2.3,5.2),(5.6,5.2),(6.3,5.9),(7.6,5.9),(9.0,4.7),(9.9,2.8),(9.9,0)],
               ['armor2','armor2','armor2','glowP','armor2','armor2','armor','team','glowP'],n=16,caps=(False,False))
    for k in range(6):
        rb=box(4.9,6.3,y0+1.6,6.4,-.75,.75,lambda n,c:'armor' if n[0]>.5 else 'armor2',('-x','-y','+y')).xf(rot('y',k*60+30))
        tank=tank+rb
    tank=tank+lathe([(-.6,5.7),(.8,5.7)],['armor2'],n=16,caps=(False,False))
    TA=[(-7.3,0,-8.6),(7.3,0,-8.6),(-7.3,0,8.6),(7.3,0,8.6)]
    TK.add(tank,TA)
    # pipes: ring round the four tanks, collars glowing, two feeds to the manifold on the seam
    pz=lathe([(-3.4,1.2),(3.4,1.2)],'metal','z',8,(False,False)); TK.add(pz,[(-7.3,3.6,0),(7.3,3.6,0)])
    px=lathe([(-1.6,1.2),(1.6,1.2)],'metal','x',8,(False,False)); TK.add(px,[(0,3.6,-8.6),(0,3.6,8.6)])
    col=lathe([(-.7,1.7),(.7,1.7)],['glowP'],'z',8,(True,True)); TK.add(col,[(-7.3,3.6,0),(7.3,3.6,0)])
    mf=(5-TK.off[0],31-ty,0)
    for s in(1,-1):
        TK.add(tube([(-7.3,9.2,s*8.6),(-9.5,10.4,s*7.5),(-13,10.4,s*4.5),(-15.5,8.8,s*2.2),(mf[0]+.4,mf[1]+.6,s*.9)],1.05,'dark'))
    # ================= turret and howitzer
    T=base.child('turret',TP)
    th=[(7,12),(12.5,6),(13.5,-5),(11,-14),(5,-16.5)]; tplan=th+[(-x,z) for x,z in th[::-1]]
    def tm(n,c):
        if n[1]<-.1: return 'dark'
        if .25<n[1]<.95 and abs(n[0])>.45: return 'team'
        if abs(n[1])<.25: return 'armor2'
        return 'armor'
    T.add(stack(tplan,[(.2,2.5),(2.4,0),(7.5,0),(10.5,[3,2.5,2,2,2,2,2,2,2.5,3])],tm,caps=(False,True)))
    cheek=stack([(-15,9.5),(-4,9.5),(6.5,11),(6.5,15),(2,22.4),(-9,22.4),(-15,17)],[(5.8,.5),(6.4,0),(10.6,0),(11.4,.8)],
                lambda n,c:'team' if n[1]>.5 else ('armor' if n[0]>.5 else 'armor2'),'x')
    T.both(cheek)
    T.both(lathe([(10.6,3),(12.4,3),(12.8,2.3)],['amber','metal'],'x',12,(False,True)).xf(t=(0,BY,0)))
    T.add(block(-5.4,5.4,9.6,11.6,-15,-8,'armor2',.6))
    T.add(lathe([(0,2.2),(3.6,2.2),(3.6,1.5),(4.4,1.2)],['metal','glowP','metal'],'z',10,(True,True)).xf(rot('x',180),(0,13,-15)))   # plasma feed
    T.add(lathe([(10.4,2),(12.4,2),(12.6,1.6),(13.4,1.3)],['metal','dark','glow'],n=10,caps=(False,True)).xf(t=(-9.5,0,-9)))   # sight
    T.add(lathe([(10,.7),(12,.6),(12.2,.3),(23,.16)],['dark','metal','dark'],n=5).xf(t=(9,0,-12)))
    # ---- howitzer: armoured cradle, fat short tube, recoil cylinders on the left, slotted brake with a purple bore
    B=T.child('cannonbarrel1',(0,BY,0))
    B.add(stack([(-5.2,-5),(5.2,-5),(5.6,-2.4),(5.6,3.4),(3.6,5.4),(-3.6,5.4),(-5.6,3.4),(-5.6,-2.4)],[(-12,1.4),(-10,0),(8,0),(11,1.6)],
                lambda n,c:'team' if n[1]>.6 else 'armor2','z'))
    B.add(lathe([(8,5.6),(19,5.6),(20.5,4.5),(37,4.2)],['armor','armor','metal'],'z',14,(False,False)))
    rc=lathe([(5,1.25),(26,1.25),(26,.8),(30,.8),(30,1.3),(31.5,1.3)],['metal','metal','metal','amber','metal'],'z',8,(False,True))
    B.add(rc,[(-6.5,2.1,0),(-6.5,-2.1,0)])
    B.add(box(-8,-4,-3,3,28.6,32.6,'armor2',()))
    B.add(lathe([(13,6.1),(15.6,6.1)],['team'],'z',14,(True,True)))
    mb=stack([(-6,-5.8),(6,-5.8),(7,-3.6),(7,3.6),(6,5.8),(-6,5.8),(-7,3.6),(-7,-3.6)],[(36,.8),(37.2,0),(46,0),(47.2,.9)],
             lambda n,c:'armor2' if abs(n[0])>.6 else ('team' if n[1]>.6 else 'armor'),'z',(True,False))
    B.add(mb)
    B.add(lathe([(47.2,5),(47.2,3.6),(45.6,3.6),(45.6,0)],['armor2','dark','glowP'],'z',14,(False,False)))
    for z in(39.3,42.6): B.both(box(7,7.3,-2.6,2.6,z-.9,z+.9,'dark',('-x',)))
    B.child('cannonfirepoint1',(0,0,48))
    # ================= painted details
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    F,U=(0,0,1),(0,1,0)
    d('vent','turret',(0,11.6,-11.5),U,F,7,4,False)
    d('text','base',(14,27,-33.5),U,F,8.5,6,False,text='36')
    d('hazard','base',(42,13,-48),U,F,8,3.2)
    d('vent','base',(-8,26,-34),U,F,6,8,False)
    d('vent','cannonbarrel1',(0,5.4,-2),U,F,6,6,False)
    return dict(root=base,decals=D,name='lozluger',radius=41.823089599609375,height=32.5,mid=(0,20.,0),scale=SC,dirt_top=12)
