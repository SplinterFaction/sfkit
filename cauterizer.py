"""Cauterizer, Loz Alliance tier 2 heat-ray tank. Piece names and tree match ref/lozcauterizer.s3o.
A cross: a long narrow spine from the big front wheel to the big rear wheel, two diamond side pods with pointed ends over the
side wheels, joined by struts at the crossing, where the big heat-ray emitter dish sits on its yoke."""
from kit import *
SC=.6                                     # design units -> elmos
E=lambda *a: tuple(x/SC for x in a)
def ccw(p):
    p=[tuple(map(float,x)) for x in p]
    return p if area2(np.array(p))>0 else p[::-1]
def build():
    base=Piece('base',(0,0,0)); D=[]
    def sec(z,*h): r=[(x,y) for x,y in h]; return [(x,y,z) for x,y in r]+[(-x,y,z) for x,y in r[::-1]]
    RB,ZF,ZR=E(6.8)[0],E(0,0,23.92)[2],E(0,0,-22.33)[2]     # big centre wheels
    RS=E(4.78)[0]; SZ=[E(0,0,z)[2] for z in(-16.29,-6.39,7.97,17.9)]; SX=38.
    TZ=E(0,0,-4.44)[2]; TY=20.                         # turret pivot
    # ---------------- spine: narrow faceted keel, wider under the turret
    def hm(n,c):
        if n[1]<-.2: return 'dark'
        if abs(n[0])>.6: return 'armor2'
        if abs(n[2])>.8: return 'armor2'
        return 'armor'
    S=[sec(26.5,(7,8),(10,9.5),(10,16),(6,18.5)),sec(19,(8,6.5),(11.5,8.5),(11.5,18),(7.5,19.2)),
       sec(4,(9,6.5),(14,8.5),(14,18),(10,19.2)),sec(-19,(9,6.5),(14,8.5),(14,18),(10,19.2)),
       sec(-26,(8,6.5),(11.5,8.5),(11.5,17.5),(7.5,18.6)),sec(-29.5,(7,8),(10,9.5),(10,16),(6,17.5))]
    base.add(loft(S,hm))
    # glacis: team chevron each side of a dark spine strip
    g=lambda x,z:np.array([x,18.5+(26.5-z)/7.5*.7 if z>19 else 19.2,z])
    base.both(slabon([g(2,25.5),g(6.4,25.5),g(9.2,19.5),g(2,19.5)][::-1],.9,.45,'team','armor'))
    base.both(slabon([g(2.2,18.6),g(9.6,18.6),g(11.2,14.2),g(2.2,14.2)][::-1],.9,.45,'team','armor'))
    base.both(block(4.4,8.4,11,12.6,26.2,27.3,'glow',.35,'x'))
    # engine deck behind the turret: radiator grille and heat slits in the stern
    base.both(slabon([(2.2,18.94,-22),(8.6,18.94,-22),(8,18.6,-25.8),(2.2,18.6,-25.8)],.9,.45,'grille','armor2'))
    base.both(block(3,8,12,13.4,-30.1,-29,'heat',.3,'x'))
    # turret ring
    base.add(lathe([(19,15.4),(19.7,15.4),(20,14.6)],['metal','amber'],n=28,caps=(False,True)).xf(t=(0,0,TZ)))
    # ---------------- forks and fenders round the big centre wheels
    def fender(zc,r):
        sz=np.sign(zc); th=np.radians(np.linspace(80,196,9)) if sz>0 else np.radians(np.linspace(54,158,9))
        o=[(zc+(r+3.6)*np.cos(t),r+(r+3.6)*np.sin(t)) for t in th]; i=[(zc+(r+1.4)*np.cos(t),r+(r+1.4)*np.sin(t)) for t in th[::-1]]
        def fm(n,c):
            if n[1]<-.3: return 'dark'
            if abs(n[0])>.8: return 'armor2'
            if n[1]>.5: return 'team'
            return 'armor'
        return stack(o+i,[(-10.6,.6),(-10,0),(10,0),(10.6,.6)],fm,'x')
    for zc in(ZF,ZR):
        base.add(fender(zc,RB))
        base.both(block(7.8,10.4,3.5,18,zc-6.5,zc+6.5,lambda n,c:'dark' if n[1]<-.3 else 'armor2',1.2,'x'))
        base.both(lathe([(7.2,3.2),(8,3.2)],['amber'],'x',10,(False,True)).xf(t=(0,RB,zc)))
    # ---------------- side pods: long diamonds with pointed ends
    PP=ccw([(38,45),(43.5,30),(47.6,4),(47.6,-8),(43.5,-30),(38,-42.5),(32.5,-30),(28.4,-8),(28.4,4),(32.5,30)])
    ins=[]
    for a,b in zip(PP,PP[1:]+PP[:1]):
        mz=(a[1]+b[1])/2; ins.append(4.5 if abs(mz)>22 else 1.6)
    def pm(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.3 and abs(c[2])>19: return 'team'
        if n[1]>.3: return 'armor'
        return 'armor2'
    base.both(stack(PP,[(8.4,1.),(9.6,0),(17,0),(21.5,ins)],pm,'y'))
    # radiator fins down the middle of each pod, heat tanks either side
    base.both(slabon([(34.2,21.5,13),(41.8,21.5,13),(41.8,21.5,-16),(34.2,21.5,-16)][::-1],1.3,.6,'heatgrille','armor2'))
    for k in range(5): base.both(box(33.8,42.2,22.4,24.6,-14+k*6.2,-13+k*6.2,'armor2',('-y',)))
    tank=lathe([(-14,0),(-13,2.1),(-11.6,2.9),(10.6,2.9),(12,2.1),(13,0)],['metal','metal','heat','metal','metal'],'z',10,(False,False))
    tank=lathe([(-14,1.2),(-13,2.3),(-11.4,2.9),(-6,2.9),(-6,3.3),(-4.4,3.3),(-4.4,2.9),(4.4,2.9),(4.4,3.3),(6,3.3),(6,2.9),(11.4,2.9),(13,2.3),(14,1.2)],
               ['metal','metal','metal','amber','metal','metal','metal','amber','metal','metal','metal','metal','metal'],'z',10,(True,True))
    base.both(tank.xf(t=(31.2,21.3,-1.5)))
    # pod tips: lamps forward, heat lamps aft
    base.both(block(36,40,12.6,14.2,43.4,44.6,'glow',.3,'x'))
    base.both(block(36,40,12.6,14.2,-41.3,-40.2,'heat',.3,'x'))
    # outer skirt plates over the middle of each pod
    base.both(slabon([(47.6,11,-7),(47.6,11,3),(47.6,16,3),(47.6,16,-7)][::-1],1.,.5,'armor2'))
    xo=lambda z:43.5+(30-z)/26*4.1 if z>4 else 47.6-(-8-z)/22*4.1
    for z0,z1 in((9,25),(-26,-12)): base.both(slabon([(xo(z1),11,z1),(xo(z0),11,z0),(xo(z0),16,z0),(xo(z1),16,z1)],1.,.5,'team','armor2'))
    # ---------------- struts at the crossing
    for z in(-17,5):
        base.both(block(12,29.5,11,17.5,z-3.2,z+3.2,lambda n,c:'dark' if n[1]<-.3 else ('team' if n[1]>.6 else 'armor2'),1.,'x'))
    base.both(box(13,28.5,13.4,15.2,-6.8,-3.2,'glow',()))
    # ---------------- running gear
    def drum(r,w,n,at):
        c=lathe([(-w,r*.45),(-w,r*.72),(-w+.8,r*.9),(w-.8,r*.9),(w,r*.72),(w,r*.45)],['metal','dark','rubber','dark','metal'],'x',16,(False,False))
        hub=lathe([(w-1.4,r*.45),(w-1.4,r*.22),(w+.6,r*.17)],['dark','metal'],'x',10,(False,True))
        c=c+hub+hub.xf(rot('y',180)); c.ao=False; l=[]
        for s in(0,1):
            for k in range(n):
                a=(k+.5*s)/n*360; h=np.pi*r*.38/n; sk=1.6*r/11
                x0,x1=(.3,w-.3) if s else(-w+.3,-.3); z0,z1=(sk,-sk) if s else(-sk,sk)
                A=[(x0,r*.86,z0-h),(x1,r*.86,z1-h),(x1,r*.86,z1+h),(x0,r*.86,z0+h)]; B=[(x0+.4,r,z0-h*.7),(x1-.4,r,z1-h*.7),(x1-.4,r,z1+h*.7),(x0+.4,r,z0+h*.7)]
                p=loft([A,B],'lug',(False,True)).xf(rot('x',a)); p.ao=False; l.append(p)
        return [c]+l,at
    big=drum(RB,6.8,11,[(0,0,0)]); small=drum(RS,5,8,[(-SX,0,0),(SX,0,0)])
    for i,(nm,off,dr) in enumerate([('wheels1',(0,6.81,-22.33),big)]+[('wheels%d'%(k+2),(0,4.78,z),small) for k,z in enumerate((-16.29,-6.39,7.97,17.9))]+[('wheels6',(0,6.78,23.92),big)]):
        w=base.child(nm,E(*off))
        for p in dr[0]: w.add(p,dr[1])
    base.child('dirt',E(0,0,-29.3))
    # ================= turret: drum, crossbar, two finned yoke cheeks
    T=base.child('turret',(0,TY,TZ)); BY=15.8; BZ=3.
    T.add(lathe([(.1,14.4),(1.,14.4),(1.5,12.6)],['dark','armor'],n=20,caps=(False,True),smooth=False))
    T.add(block(-18.6,18.6,.1,1.7,-3.5,8.5,lambda n,c:'dark' if n[1]<-.3 else ('team' if n[1]>.5 else 'armor2'),.8,'x'))
    cheek=stack([(-3.5,.1),(8.5,.1),(8.5,BY+1),(6,BY+5),(0,BY+5),(-3.5,BY-2)],[(14.6,.4),(15.3,0),(17.9,0),(18.6,.7)],
                lambda n,c:'team' if n[1]>.5 else ('armor' if abs(n[0])>.5 else 'armor2'),'x')
    T.both(cheek)
    T.both(lathe([(18.4,3.6),(19.6,3.6),(20.1,2.4)],['amber','metal'],'x',12,(False,True)).xf(t=(0,BY,BZ)))
    for k in range(3): T.both(box(18.4,20.2,2+k*3.4,3.4+k*3.4,-3,1.5,'heatgrille',('-x',)))
    # ================= barrel: the big emitter dish, deep dark reflector, red core, short spike and a ring of vanes
    B=T.child('barrel1',(0,BY,BZ))
    B.add(lathe([(-8.4,5.6),(-6.8,9.8),(-4,12),(-1.4,13),(1.2,13.5),(2.8,13.5),(2.8,12.2),(1.2,11.2),(-1.4,8.6),(-3.8,5.2)],
                ['armor2','armor','glowR','team','team','armor2','glowR','dark','dark'],'z',24,(True,True),smooth=False))
    B.add(lathe([(-4.1,5),(-1.6,4.7),(1,3.4),(2.4,0)],'glowR','z',12,(False,False)))
    B.both(lathe([(12.4,2.6),(15.4,2.6)],['metal'],'x',10,(False,True)))
    B.add(block(-5,5,-5,5,-12,-7.6,lambda n,c:'heatgrille' if n[2]<-.8 else 'armor2',1.,'z'))
    B.add(lathe([(1.4,1.6),(8,1.3),(9.2,2.4),(12,2.4),(14.2,1.),(15,0)],['metal','metal','glowR','metal','glowR'],'z',8,(False,False)))
    for k in range(8):
        B.add(beam((0,12.6,2.4),(0,9.6,7.2),2.2,1.,'armor2',up=(0,0,1)).xf(rot('z',22.5+k*45)))
    B.child('firepoint1',(0,0,16))
    # ================= decals
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    F,U=(0,0,1),(0,1,0)
    d('text','base',(38,21.5,-22),U,F,7,5.5,False,text='63'); d('text','base',(-38,21.5,-22),U,F,7,5.5,False,text='63')
    d('vent','base',(0,21.3,-14.5),U,F,0,0,False) if False else None
    return dict(root=base,decals=D,name='lozcauterizer',radius=31.,height=29.5,mid=(0,13.,0),scale=SC,dirt_top=10)
