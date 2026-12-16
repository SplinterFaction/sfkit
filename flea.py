"""Flea, Loz Alliance tier 1 scout. Piece names and tree match the original lozflea2.s3o (Scripts/lozflea_lus.lua).
A tiny two-wheeled bike: two fat wheels in line, a slim dart body slung between them, swept team cowl wings,
and one wide radar blade spinning slowly on top (emitter)."""
from kit import *
K=.18                                     # design units -> elmos
E=lambda *a: tuple(x/K for x in a)        # original elmo offsets -> design units
def build():
    base=Piece('base',(0,0,0)); D=[]
    def sec(z,*h): r=[(x,y) for x,y in h]; return [(x,y,z) for x,y in r]+[(-x,y,z) for x,y in r[::-1]]
    FZ,WY=E(0,2.04,6.02)[2],E(0,2.04,6.02)[1]      # wheel centres z = +-33.4, y = 11.3
    R=WY; W=8.                            # wheel radius (touches y=0), half width
    # ---------------- body: slim dart between the wheels
    S=[sec(-21,(3.5,9),(5.5,11),(5.5,16.5),(3,19)),
       sec(-9,(5,5),(9,8),(9.5,16),(5,21.5)),
       sec(7,(5,5),(9,8),(9.5,16),(5,21.5)),
       sec(20,(3.5,8),(6,10.5),(6,18),(3.5,21))]
    def hm(n,c):
        if n[1]<-.2: return 'dark'
        if abs(n[0])>.6: return 'armor2'
        return 'armor'
    base.add(loft(S,hm))
    # dark saddle spine along the top
    base.add(slabon([(-2.2,21.5,-8),(2.2,21.5,-8),(2.2,21.5,-17.5),(-2.2,21.5,-17.5)][::-1],.8,.4,'dark'))
    # ---------------- swept cowl wings, team on top
    def wing(z,xo,yt):
        return [(5.5,yt-4.5,z),(xo,yt-3.2,z),(xo+.6,yt-1.6,z),(xo-1,yt,z),(5.5,yt+1.2,z)]
    WG=[wing(18,6.6,17.4),wing(10,11,17.2),wing(0,15.5,16.8),wing(-8,18,16.2),wing(-13,17.4,15.8),wing(-16.5,12,15.4),wing(-18.5,7,15.2)]
    def wm(n,c):
        if n[0]>.5 and c[0]>15 and -12<c[2]<1 and c[1]>12.5: return 'glow'
        if n[1]<-.3: return 'dark'
        if n[1]>.6: return 'team'
        return 'armor2'
    base.both(loft(WG,wm))
    # side lamp bars on the wing tips
    # ---------------- headlight fairing over the front wheel, on top of the fork
    HF=[sec(16,(4.5,18),(7.5,20),(6.5,25),(3,26.5)),
        sec(24,(4.2,23.6),(6.2,24.4),(5.4,27.2),(2.6,28.2)),
        sec(31.5,(1.8,24.4),(2.8,24.8),(2.5,26.6),(1.2,27))]
    def fm(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.6 and c[2]<29: return 'team'
        if n[2]>.6: return 'glow'
        return 'armor2'
    base.add(loft(HF,fm))
    # ---------------- tail: rises over the rear wheel, heat light at the end
    TL=[sec(-17,(4,14),(6,16),(5.5,20.5),(3,21.5)),
        sec(-28,(3.5,23.2),(5,23.8),(4.6,26.6),(2.4,27.2)),
        sec(-34,(2,24.4),(3,24.8),(2.8,26.6),(1.6,27))]
    def tm(n,c):
        if n[1]<-.3: return 'dark'
        if n[2]<-.6: return 'heat'
        if n[1]>.6: return 'armor'
        return 'armor2'
    base.add(loft(TL,tm))
    # ---------------- forks: front fork up to the fairing, rear swing arm to the body
    fork=beam((W+1.8,WY,FZ),(6.4,20.5,19),3.2,3.8,'armor2'); base.both(fork)
    swing=beam((W+1.8,WY,-FZ),(6.6,11.5,-16),2.6,3.4,'armor2'); base.both(swing)
    hubc=lathe([(W+.4,3.2),(W+3,3.2),(W+3.4,2.4)],['metal','metal'],'x',10,(False,True))
    base.both(hubc.xf(t=(0,WY,FZ))); base.both(hubc.xf(t=(0,WY,-FZ)))
    # ---------------- radar base ring on top
    EY=E(0,4,0)[1]
    base.add(lathe([(20.6,5.2),(21.6,5.2),(22.2,4.4)],['dark','amber'],n=16,caps=(False,True)))
    # ---------------- wheels: one fat lugged drum each, front and rear share texture
    def drum(r,w,n):
        c=lathe([(-w,r*.45),(-w,r*.72),(-w+1,r*.9),(w-1,r*.9),(w,r*.72),(w,r*.45)],['metal','dark','rubber','dark','metal'],'x',16,(False,False))
        hub=lathe([(w-1.6,r*.45),(w-1.6,r*.22)],['dark'],'x',10,(False,True))
        c=c+hub+hub.xf(rot('y',180)); c.ao=False; L=[c]
        for s in(0,1):
            for k in range(n):
                a=(k+.5*s)/n*360; h=np.pi*r*.4/n; sk=1.8*r/11
                x0,x1=(.3,w-.3) if s else(-w+.3,-.3); z0,z1=(sk,-sk) if s else(-sk,sk)
                A=[(x0,r*.86,z0-h),(x1,r*.86,z1-h),(x1,r*.86,z1+h),(x0,r*.86,z0+h)]; B=[(x0+.4,r,z0-h*.7),(x1-.4,r,z1-h*.7),(x1-.4,r,z1+h*.7),(x0+.4,r,z0+h*.7)]
                l=loft([A,B],'lug',(False,True)).xf(rot('x',a)); l.ao=False; L.append(l)
        return L
    dr=drum(R,W,9)
    for nm,z in(('frontwheels',FZ),('rearwheels',-FZ)):
        w=base.child(nm,(0,WY,z))
        for p in dr: w.add(p)
    base.child('dirt',E(0,0,-8))
    # ================= radar: mast, hub and one wide curved blade, balanced about the spin axis
    Em=base.child('emitter',(0,EY,0))
    Em.add(lathe([(-.4,2.2),(4.5,1.8),(4.5,3.4),(6.2,3.4),(7,2.4)],['metal','metal','amber','armor2'],n=10,caps=(False,True)))
    def blade(x,s,t):
        # (x,y,z) ring of the dish blade at side position x: concave team face forward, armoured back
        return [(x,8.5-3.2*s,-1.4*t),(x,8.5+3.2*s,-1.4*t),(x,8.5+3.4*s,1.6*t),(x,8.5,.3*t),(x,8.5-3.4*s,1.6*t)]
    BL=[blade(-15,.45,.6),blade(-9,.9,.9),blade(0,1.,1.),blade(9,.9,.9),blade(15,.45,.6)]
    def bm(n,c):
        if n[2]>.3: return 'team'
        return 'armor2'
    Em.add(loft(BL,bm))
    Em.add(box(-11,11,7.9,9.1,.1,.9,'glow',('-z',)))
    Em.child('emitterfirepoint1',(0,E(0,6.72-4,0)[1],0))
    # ================= decals
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    F,U=(0,0,1),(0,1,0)
    for x in(11.5,-11.5): d('text','base',(x,17.2,-4),U,F,7,5,False,text='12')
    return dict(root=base,decals=D,name='lozflea2',radius=8.25,height=5.2,mid=(-0.006105259992182255,3.3461296558380127,0.07184798270463943),scale=K,dirt_top=7)
