"""Diamondback, Loz Alliance tier 1 raider. Piece names and tree match the original lozdiamondback.s3o.
A rattlesnake head: kite-shaped hull in plan, sharp at nose and tail and widest at the waist, four exposed wheels
on short arms at the corners, a chain of team diamonds down the back, one long slim heat laser on a small kite turret."""
from kit import *
K=.28                                     # design units -> elmos
E=lambda *a: tuple(x/K for x in a)        # original elmo offsets -> design units
def build():
    base=Piece('base',(0,0,0)); D=[]
    NZ,WZ,TZ,WX=49.5,2.,-37.5,33.         # nose, waist and tail z, waist half width
    def w(z): return WX*(1-(z-WZ)/(NZ-WZ)) if z>WZ else WX*(1-(WZ-z)/(WZ-TZ))
    def sec(z,h,rim,bot):
        x=max(w(z),1.2); r=[(x*.35,bot),(x*.8,bot+4),(x,rim),(x*.62,h)]
        return [(a,b,z) for a,b in r]+[(-a,b,z) for a,b in r[::-1]]
    S=[sec(48.5,11,8,6.5),sec(26,20,11.5,4.5),sec(WZ,20,12.5,4.5),sec(-26,20,11.5,4.5),sec(-36.5,14.5,10,6)]
    def hm(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.97: return 'armor'
        if n[1]>.3: return 'armor' if abs(n[0])<.25 else 'armor2'
        return 'armor2'
    base.add(loft(S,hm))
    # ---------------- rattlesnake back: chain of team diamonds tip to tip, the turret is one of them
    def dia(zc,hl,hw,y,t=1.,c=.6):
        return slabon([(0,y(zc+hl),zc+hl),(-hw,y(zc),zc),(0,y(zc-hl),zc-hl),(hw,y(zc),zc)],t,c,'team','armor2')
    flat=lambda z:20.
    nose=lambda z:20-(z-26)/(48.5-26)*9
    tail=lambda z:20-(-26-z)/(36.5-26)*5.5
    base.add(dia(12,14,11.5,flat,1.2,.7))
    base.add(dia(36.5,9,5.6,nose))
    base.add(dia(-30.5,4,2.6,tail,.8,.4))
    # ---------------- waist points: fangs with lamps, scale plates on the flanks
    rim=lambda z:12.5-abs(z-WZ)/24*1.
    P=lambda z,t:np.array([.62*w(z)+t*.38*w(z),20+t*(rim(z)-20),z])
    for tri in([P(23,.12),P(3,.12),P(3,.86)],[P(1,.12),P(1,.86),P(-21,.12)]):
        base.both(slabon(tri,1.,.5,'team','armor2'))
    side=lambda z0,z1:slabon([(w(z0)*.97,12.2,z0),(w(z1)*.97,12.2,z1),(w(z1)*.66,18.6,z1),(w(z0)*.66,18.6,z0)][::-1],1.,.5,'armor2','armor2')
    base.both(side(7,19)); base.both(side(-17,-4))
    # nose lamps and a heat grille in the tail
    base.both(block(2,5,7.8,9.6,44.5,47.5,'glow',.35,'x'))
    base.add(slabon([(-6,7.5,-35.2),(6,7.5,-35.2),(4.5,12.5,-35.2),(-4.5,12.5,-35.2)][::-1],.8,.4,'heatgrille','armor2'))
    base.both(block(2,6,8.4,9.4,-35.6,-34.8,'heat',.2,'z')); base.both(block(2,6,10.4,11.4,-35.6,-34.8,'heat',.2,'z'))
    # ---------------- turret ring
    TP=(0,E(0,7.43,0)[1],E(0,0,-3.82)[2])          # (0,26.5,-13.6)
    base.add(lathe([(19.4,10.4),(20.8,10.4),(21.4,9.2)],['dark','amber'],n=20,caps=(False,True)).xf(t=(0,0,TP[2])))
    # ---------------- wheels on short arms at the corners
    FZ,RZ,WY=E(0,0,9.09)[2],E(0,0,-8.98)[2],E(0,3,0)[1]
    WR,WW,X=WY,4.6,24.6
    for z in(FZ,RZ):
        base.both(beam((w(z)*.7,8.6,z-2.5 if z>0 else z+2.5),(X-WW-.2,WY,z),3.4,3.8,'armor2'))
        base.both(lathe([(X-WW-2.4,3.1),(X-WW-.3,3.1),(X-WW-.3,2.2),(X-WW+.6,2.2)],['metal','amber','metal'],'x',10,(False,False)).xf(t=(0,WY,z)))
    def drum(r,ww,n):
        c=lathe([(-ww,r*.45),(-ww,r*.72),(-ww+.9,r*.9),(ww-.9,r*.9),(ww,r*.72),(ww,r*.45)],['metal','dark','rubber','dark','metal'],'x',16,(False,False))
        hub=lathe([(ww-1.4,r*.45),(ww-1.4,r*.22),(ww+.5,r*.17)],['dark','metal'],'x',10,(False,True))
        c=c+hub+hub.xf(rot('y',180)); c.ao=False; L=[c]
        for s in(0,1):
            for k in range(n):
                a=(k+.5*s)/n*360; h=np.pi*r*.38/n; sk=1.6*r/11
                x0,x1=(.3,ww-.3) if s else(-ww+.3,-.3); z0,z1=(sk,-sk) if s else(-sk,sk)
                A=[(x0,r*.86,z0-h),(x1,r*.86,z1-h),(x1,r*.86,z1+h),(x0,r*.86,z0+h)]; B=[(x0+.4,r,z0-h*.7),(x1-.4,r,z1-h*.7),(x1-.4,r,z1+h*.7),(x0+.4,r,z0+h*.7)]
                l=loft([A,B],'lug',(False,True)).xf(rot('x',a)); l.ao=False; L.append(l)
        return L
    dr=drum(WR,WW,9)
    for nm,z in(('rearwheels',RZ),('frontwheels',FZ)):
        wp=base.child(nm,(0,WY,z))
        for p in dr: wp.add(p,[(-X,0,0),(X,0,0)])
    base.child('dirt',E(0,0,-11.62))
    # ================= turret: small kite, team top, the next diamond in the chain
    T=base.child('turret',TP)
    half=[(0,14),(10,-1),(0,-12)]; plan=half+[(-x,z) for x,z in half[::-1][1:-1]]
    def tm(n,c):
        if n[1]<-.1: return 'dark'
        if n[1]>.95: return 'armor'
        if n[1]>.3: return 'team'
        return 'armor2'
    T.add(stack(plan,[(-4.9,3.),(-3.,0),(-1,0),(1.8,[4,4,4,4])],tm,caps=(False,True)))
    cheek=stack([(-5.5,1.5),(2.5,1.5),(4.5,4),(3.5,7.5),(-1,8.2),(-5.5,6)],[(2.6,.3),(3.1,0),(4.6,0),(5.1,.3)],lambda n,c:'armor' if n[1]>.5 else 'armor2','x')
    T.both(cheek)
    # ---- heat laser: breech block, long slim barrel, orange focusing coils and emitter head
    B=T.child('barrel1',(0,E(0,7.79-7.43,0)[1],0))
    AY=3.6                                   # barrel axis above the pivot
    B.add(stack([(-2.4,AY-2.4),(2.4,AY-2.4),(2.6,AY+.6),(1.6,AY+2.4),(-1.6,AY+2.4),(-2.6,AY+.6)],[(-6,1),(-4.8,0),(3,0),(4.4,.9)],lambda n,c:'team' if n[1]>.8 else 'armor','z'))
    B.add(lathe([(3.6,1.6),(7,1.4),(7,1.05),(30,.95),(30,1.5),(33,1.5),(33,1.1),(36,1.25),(37.6,.8)],
                ['metal','metal','dark','metal','glowO','metal','armor2','glowO'],'z',10,(False,True)).xf(t=(0,AY,0)))
    coil=lathe([(0,1.1),(0,1.75),(1.4,1.75),(1.4,1.1)],['metal','glowO','metal'],'z',10,(False,False))
    B.add(coil.xf(t=(0,AY,0)),[(0,0,z) for z in(11,17,23)])
    B.add(box(-.5,.5,AY-2.6,AY-1.2,4,26,'dark',('-z','+z')))
    B.child('firepoint1',(0,AY,38.2))
    # ================= decals
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    F,U=(0,0,1),(0,1,0)
    for x in(13.5,-13.5): d('text','base',(x,20,-1),U,F,7,5,False,text='44')
    return dict(root=base,decals=D,name='lozdiamondback',radius=18.765979766845703,height=9.,mid=(-0.0,3.9000000953674316,0.0),scale=K,dirt_top=7)
