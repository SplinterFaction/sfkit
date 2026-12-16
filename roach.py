"""Roach, Loz Alliance tier 1 main battle tank. Piece names and tree match the original lozroach.s3o.
A beetle: narrow armoured head between four big exposed front wheels, a wide split carapace (two team elytra) behind,
one oversized railgun on a low round turret at the waist."""
from kit import *
K=.28                                     # design units -> elmos
E=lambda *a: tuple(x/K for x in a)        # original elmo offsets -> design units
def build():
    base=Piece('base',(0,0,0)); D=[]
    def sec(z,*h): r=[(x,y) for x,y in h]; return [(x,y,z) for x,y in r]+[(-x,y,z) for x,y in r[::-1]]
    TY=E(0,4.72,-.78)                     # turret pivot (0,16.9,-2.8)
    # ---------------- hull: narrow keel from the nose to the tail; head part shows between the wheels
    S=[sec(37.5,(6,6.5),(10,8.5),(10.5,11.5),(5.5,13.5)),
       sec(31.5,(9,4.5),(13,6.5),(13.5,13.5),(7.5,17.5)),
       sec(18,(10,4),(14.5,6),(15,17.5),(8.5,21)),
       sec(-38,(10,4),(14.5,6),(15,17.5),(8.5,20.5)),
       sec(-44,(8,7),(12,8.5),(12.5,16.5),(6.5,18.5))]
    def hm(n,c):
        if n[1]<-.2: return 'dark'
        if n[2]<-.8: return 'armor2'
        if abs(n[0])>.6: return 'armor2'
        return 'armor'
    base.add(loft(S,hm))
    # glacis: two plates either side of a raised spine, lamps in the nose
    g=lambda x,z:np.array([x,(17.5+(31.5-z)/13.5*3.5) if z<31.5 else 17.5-(z-31.5)/6*4.,z])
    base.both(slabon([g(2,30),g(2,19.5),g(7.8,19.5),g(6.8,30)][::-1],1.2,.6,'armor2','armor2'))
    base.add(block(-1.4,1.4,19,22.6,14,31,'dark',.5))
    base.both(block(4,8.6,9.6,11.6,37.1,38.3,'glow',.35,'x'))
    # tail: engine grille between the elytra tips, heat slits low
    base.add(slabon([(-7,9,-44.2),(7,9,-44.2),(5.5,16.2,-44.2),(-5.5,16.2,-44.2)][::-1],1.,.5,'heatgrille','armor2'))
    # seam lights along the spine, visible in the gap between the elytra
    base.add(box(-1.3,1.3,19.5,23.6,-41.5,-17,'line',('-y','-z')))
    # ---------------- turret ring on the deck
    base.add(lathe([(19.2,13),(20.6,13),(21.1,12.2)],['dark','amber'],n=24,caps=(False,True)).xf(t=(0,0,TY[2])))
    # ---------------- elytra: two wing shells, split by the seam, cut round the turret at the front
    def ely(z,xi,xo,yt):
        cx=xi+(xo-xi)*.42
        return [(xi,19,z),(xi,yt-1.6,z),(cx,yt,z),(xo-3.5,yt-4.2,z),(xo,yt-9.5,z),(xo-1.6,12.5,z),(15.5,16,z)]
    EL=[ely(-4.2,14.2,26,24.5),ely(-8,13.4,31.5,26.5),ely(-12,11.4,34.5,27.4),ely(-15.5,6.4,35.2,27.6),ely(-18,2,35.2,27.6),
        ely(-31,2,33.5,26.4),ely(-39,2.3,26.5,23.8),ely(-43.6,4.8,16,20.4)]
    def em(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.75: return 'team'
        if abs(n[2])>.75: return 'armor2'
        if n[0]<-.5: return 'armor2'          # seam side
        return 'armor'
    base.both(loft(EL,em))
    # flank plate with a light bar, and a hub housing over the rear wheel
    base.both(slabon([(34.6,15.5,-30),(34.6,15.5,-17),(35.2,20.5,-17),(34.2,20.5,-30)],1.,.5,'armor2'))
    base.both(box(35.3,36,17.2,18.6,-28.5,-18.5,'glow',('-x',)))
    base.both(block(14.5,20.5,3.5,12.6,-36.5,-27.5,'dark',.8,'x'))
    # axle housings to the front wheels
    for z in(E(0,0,2.4)[2],E(0,0,8.76)[2]):
        base.both(lathe([(14,3.4),(19.6,3.4),(19.6,2.2),(20.6,2.2)],['dark','metal','metal'],'x',10,(False,False)).xf(t=(0,11.39,z)))
    # ---------------- running gear: big lugged drums, both sides in each wheel piece
    def drum(r,w,n,X):
        c=lathe([(-w,r*.45),(-w,r*.72),(-w+.8,r*.9),(w-.8,r*.9),(w,r*.72),(w,r*.45)],['metal','dark','rubber','dark','metal'],'x',16,(False,False))
        hub=lathe([(w-1.4,r*.45),(w-1.4,r*.22),(w+.6,r*.17)],['dark','metal'],'x',10,(False,True))
        c=c+hub+hub.xf(rot('y',180)); c.ao=False
        l=[]
        for s in(0,1):
            for k in range(n):
                a=(k+.5*s)/n*360; h=np.pi*r*.38/n; sk=1.6*r/11
                x0,x1=(.3,w-.3) if s else(-w+.3,-.3); z0,z1=(sk,-sk) if s else(-sk,sk)
                A=[(x0,r*.86,z0-h),(x1,r*.86,z1-h),(x1,r*.86,z1+h),(x0,r*.86,z0+h)]; B=[(x0+.4,r,z0-h*.7),(x1-.4,r,z1-h*.7),(x1-.4,r,z1+h*.7),(x0+.4,r,z0+h*.7)]
                p=loft([A,B],'lug',(False,True)).xf(rot('x',a)); p.ao=False; l.append(p)
        return [c]+l,[(-X,0,0),(X,0,0)]
    big=drum(11.35,5.6,9,26.2); small=drum(5.71,3.6,6,24.6)
    for nm,off,dr in(('middlewheels',(0,3.19,2.4),big),('frontwheels',(0,3.19,8.76),big),('rearwheels',(0,1.6,-8.97),small)):
        w=base.child(nm,E(*off))
        for p in dr[0]: w.add(p,dr[1])
    base.child('dirt',E(0,0,-12))
    # ================= turret: low rounded shield, the gun rides high between two cheeks
    T=base.child('turret',E(0,4.72,-.78))
    half=[(5,11.2),(10.4,6),(12,-2),(9.6,-8),(4,-11.4)]; plan=half+[(-x,z) for x,z in half[::-1]]
    def tm(n,c):
        if n[1]<-.1: return 'dark'
        if .25<n[1]<.95 and abs(n[0])>.5: return 'team'
        return 'armor'
    T.add(stack(plan,[(4.4,2),(5.6,0),(9,0),(12.2,3.2)],tm,caps=(False,True)))
    cheek=stack([(-6.5,9),(-1,9),(6.5,13.5),(6.5,17.5),(2,21.5),(-4,21.5),(-6.5,18)],[(5.1,.5),(5.7,0),(8.8,0),(9.4,.5)],lambda n,c:'armor2' if abs(n[0])>.5 else 'armor','x')
    T.both(cheek)
    T.add(block(-4.4,4.4,11.6,13.4,-10.2,-5,'armor2',.6))
    T.add(lathe([(12,1.7),(14.2,1.7),(14.6,1.2),(15.4,1.2)],['metal','metal','glow'],n=8,caps=(False,True)).xf(t=(-6,0,-6.5)))
    T.add(lathe([(12,.5),(24,.25)],['dark'],n=4).xf(t=(7.2,0,-7.5)))
    # ---- railgun: armoured breech, twin rails, glowing core, three coil rings
    B=T.child('barrel1',E(0,4.77,-.8))
    B.add(stack([(-4.2,-4),(4.2,-4),(4.6,-1.5),(4.6,2.8),(3,4.6),(-3,4.6),(-4.6,2.8),(-4.6,-1.5)],[(-9,1.4),(-7,0),(5,0),(9,1.6)],'armor2','z'))
    B.both(stack([(1.4,-3.2),(4.1,-3.2),(4.6,-1.8),(4.6,1.8),(3.6,3.4),(1.4,3.4)],[(8,0),(43,[0,.35,.6,.6,.35,0])],'metal','z',(False,False)))
    B.add(box(-1.4,1.4,-1.3,1.6,7,46,'rail',('-z','+z'))); B.add(box(-2,2,-3.6,-1.2,7,43,'dark',('-z','+y')))
    cl=stack([(-5,-4.4),(5,-4.4),(6,-2.6),(6,2.6),(4.6,4.8),(-4.6,4.8),(-6,2.6),(-6,-2.6)],[(0,.6),(.6,0),(3.2,0),(3.8,.6)],lambda n,c:'team' if n[1]>.2 else 'armor2','z')
    B.add(cl,[(0,0,z) for z in(12,21,30)])
    mz=stack([(1.5,-3.4),(4.8,-3.4),(5.8,-2),(5.8,2.2),(4.6,3.8),(1.5,3.8)],[(39,.5),(40.5,0),(43.5,0),(44.7,0),(48.5,[0,1,1.6,1.5,1.2,0])],lambda n,c:'armor2' if c[2]>44.6 else 'amber' if c[2]>43.4 else 'armor','z')
    B.both(mz)
    B.child('firepoint1',(0,0,49))
    # ================= decals: kind, piece, centre, normal, up, width, height, mirrored?
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    F,U=(0,0,1),(0,1,0)
    d('vent','barrel1',(0,4.6,-1),U,F,6,5,False)
    d('text','base',(12,26,-29),U,F,10,7,False,text='31'); d('text','base',(-12,26,-29),U,F,10,7,False,text='31')
    return dict(root=base,decals=D,name='lozroach',radius=14.2852783203125,height=10.8,mid=(0.015334103256464005,3.4589009284973145,0.23045006394386292),scale=K)
