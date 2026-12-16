"""Leviathan, Loz battleship and flagship: a sea monster in three bodies. A long armoured centre hull with a jaw bow,
segmented by ribs, two lightning cannons and two glowing reactor groups on its back; two free claw barges float beside it,
open water between, tied only by energy couplers that face each other across the gap. Green laser mounts on the barges."""
from shipkit import *
SC=.7; WL=1.2
GX=42.3                       # barge centre line

def hullx(st,WL,boot='armor2',deck='armor',side='armor',c=.7,stripe=.9):
    """hull() with a per-station centre x: stations (z, xc, deck half beam, wl half beam, keel half beam, deck y, keel y)"""
    R=[]
    for z,xc,db,wb,kb,dy,ky in st:
        w=WL+stripe; f=(w-WL)/max(dy-c-WL,.01); sb=wb+(db-wb)*f
        h=[(kb,ky),(wb,WL),(sb,w),(db,dy-c),(max(db-c,.02),dy)]
        R.append([(xc+a,b,z) for a,b in h]+[(xc-a,b,z) for a,b in h[::-1]])
    def m(n,p):
        if p[1]<WL+.02: return 'dark'
        if p[1]<WL+stripe+.02 and abs(n[1])<.8: return boot
        if n[1]>.75: return m_(deck,n,p)
        return m_(side,n,p)
    return loft(R,m)

def rib(z,w,y0,y1,xin,mat,t=2.4,crest=1.4):
    """armour hoop round a hull side (right half, x<0 is mirrored by caller): from the waterline zone up over the deck edge"""
    o=[(-w,y0),(-w+1.,y0-.4),(-w+1.4,y1-1.),(-xin,y1),(-xin,y1+crest*.6),(-w+2.,y1+crest),(-w,y1-.6)]
    return stack([(-a,b) for a,b in o],[(z-t,.35),(z-t+.4,0),(z+t-.4,0),(z+t,.35)],lambda n,c:mat if n[1]>.3 else('armor' if abs(n[0])>.5 else 'armor2'),'z')

def tankgroup(z0,y0):
    """reactor: six glowing tanks in an armoured cradle"""
    out=[plate([(-6.4,z0-10.6),(6.4,z0-10.6),(7.2,z0-8),(7.2,z0+8),(6.4,z0+10.6),(-6.4,z0+10.6),(-7.2,z0+8),(-7.2,z0-8)],y0-.5,y0+1.4,'armor2',.5)]
    tk=lathe([(y0+1.2,2.5),(y0+2.4,2.5),(y0+2.5,2.1),(y0+6.4,2.1),(y0+6.5,2.5),(y0+7.4,2.5),(y0+8.,1.6),(y0+8.4,.8)],['armor2','dark','glowO','dark','armor2','armor2','metal'],'y',12)
    out.append((tk,[(x,0,z0+z) for x in(-3.3,3.3) for z in(-7,0,7)]))
    for z in(-3.5,3.5):                                   # manifolds between the rows
        out.append(block(-4.6,4.6,y0+3.8,y0+5.,z0+z-.6,z0+z+.6,'metal',.25,'x'))
    out.append(block(-.7,.7,y0+1.2,y0+7.6,z0-9.5,z0+9.5,'armor2',.3))          # central spine
    out.append(block(-.45,.45,y0+7.6,y0+8.,z0-9,z0+9,'glowO',.15))
    return out

def hoop(z,y0,top,w=10.8,t=.8):
    """arch over the deck, apex at top"""
    pts=[]; n=9
    for i in range(n+1):
        a=np.pi*i/n; pts.append((-np.cos(a)*w,y0+np.sin(a)*(top-y0)))
    inner=[(x*.86,y0+(y-y0)*.82) for x,y in pts]
    ring_=pts+inner[::-1]
    return stack(ring_,[(z-t,.0),(z+t,0)],lambda n,c:'team' if n[1]>.5 else 'armor2','z')

def tusk(sec):
    """horn: diamond sections (z, x, y, half width, half height) from root to tip"""
    R=[[(x-a,y,z),(x,y+b,z),(x+a,y,z),(x,y-b,z)] for z,x,y,a,b in sec]
    return loft(R,lambda n,p:'team' if n[1]>.45 else 'armor2' if n[1]<-.2 else 'armor')

def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    # ---------------- centre hull ----------------
    DY=12.
    base.add(hull([(-64.5,10.5,10,6.5,11.,1.2),(-61,13.4,12.8,8.6,11.6,.2),(-44,14.4,13.6,9.4,DY,0),(30,14.4,13.6,9.4,DY,0),(44,12.8,11.8,8,DY,0),(53,10.4,9.4,6.2,DY,.3)],WL,deck='armor',side='armor',boot='armor2'))
    # jaw: two mandibles round the bow slot, rising to fangs at the tip
    for s in(1,-1):
        P=[(49,8.4,4.8,12.1,.3),(55,8.8,4.6,12.8,.3),(59.5,8.,3.8,13.4,.8),(62.8,5.8,2.4,13.8,1.8),(65.,3.4,.4,14.,3.4)]
        st=[]
        for z,xc,w,dy,ky in P:
            c=min(1.,w*.5); r=[(w*.5,ky),(w*.86,WL),(w*.92,WL+.9),(w,dy-c),(w-c,dy)]
            st.append([(s*xc+a,b,z) for a,b in r]+[(s*xc-a,b,z) for a,b in r[::-1]])
        base.add(loft(st,lambda n,p:'dark' if p[1]<WL+.02 else('armor2' if p[1]<WL+.9 and abs(n[1])<.8 else('team' if n[1]>.4 else 'armor'))))
    # fangs: hooked crests on the mandibles (beyond the gun sweep)
    base.both(tusk([(51.,9.,12.4,2.4,2.4),(56.,8.8,14.2,2.1,2.5),(60.,7.6,16.6,1.6,2.),(63.4,5.8,19.,1.,1.3),(66.,4.,20.6,.12,.12)]))
    # throat: glowing maw between the mandibles
    base.add(block(-4.2,4.2,2.,10.4,51.,53.6,'armor2',.6)); base.add(block(-3.,3.,4.,8.,53.4,54.,'glow',.3))
    # deck: raised team spine plates between the guns, slate walkway
    base.both(slabon([(1.6,DY,-27.),(7.5,DY,-27.),(9.,DY,-5.6),(1.6,DY,-5.6)][::-1],.5,.3,'team','armor2'))
    base.both(slabon([(1.6,DY,30.),(8.,DY,30.),(9.,DY,52.),(1.6,DY,52.)][::-1],.5,.3,'team','armor2'))
    base.both(slabon([(1.6,DY,-61.),(9.,DY,-61.),(10.,DY,-49.6),(1.6,DY,-49.6)][::-1],.5,.3,'team','armor2'))
    # ribs: armour hoops round the hull sides, alternating team crest
    for i,z in enumerate((-56.,-46.5,-37.,-27.5,-18.,-8.5,1.,10.5,20.,29.5,39.)):
        base.both(rib(z,15.4 if -50<z<34 else 14.6,3.4,DY+.8,10.6,'team' if i%2==0 else 'armor2'))
    # reactors (fixed geometry) and the arches over them
    for z0 in(-15.4,42.3):
        for p in tankgroup(z0,DY):
            if isinstance(p,tuple): base.add(*p)
            else: base.add(p)
    for z in(-24.6,-6.2,33.4):
        base.add(hoop(z,DY+.2,21.2))
    # bridge: armoured head between the front gun and the after reactor
    base.add(tower([(-6.,-4.),(6.,-4.),(7.6,1.),(5.6,7.4),(-5.6,7.4),(-7.6,1.)],DY,18.6,(1.4,-.6,0),top='team',side='armor',band=(15.6,16.9),c=.6))
    base.add(block(-3.,3.,18.4,19.4,-2.5,3.5,'armor2',.4))
    for q in dish(0,19.2,-1.,1.4,30): base.add(q)
    # stern: drive block and three jets
    base.add(tower([(-9.5,-63.),(9.5,-63.),(10.5,-58.),(10.5,-50.),(-10.5,-50.),(-10.5,-58.)],DY-.4,15.4,(1.,.3,0),top='armor2',side='armor2'))
    base.both(slabon([(1.,15.45,-60.6),(6.6,15.45,-60.6),(7.,15.45,-52.4),(1.,15.45,-52.4)],.3,.12,'heatgrille'))
    base.both(waterjet(6.,4.4,-66.,2.4)); base.add(waterjet(0,5.2,-66.,2.))
    # couplers: emitters on the hull sides facing the barges' emitters, open water between
    cp=lathe([(0,3.4),(1.4,3.4),(1.4,2.6),(2.4,2.6),(2.4,3.2),(3.4,3.2),(3.4,2.4),(3.,1.2)],['armor2','dark','armor','glow','armor','dark','glow'],'x',14,(True,True))
    base.both(cp.mirror().xf(t=(-14.8,7.,-4.)))
    base.both(block(-15.6,-13.2,3.,11.,-8.,0.,'armor2',.6))
    # ---------------- barges (left built, right mirrored) ----------------
    # hull hooks inward at the bow like a claw
    bs=[(-32.,0,8.6,8.,5.,9.,.9),(-28.,0,11.4,10.8,7.,9.6,0),(16.,0,11.4,10.8,7.,9.8,0),(24.,-1.,10.4,9.4,6.,9.8,.2),(30.,-4.,7.4,6.4,3.6,9.9,.6),(34.5,-8.,3.6,2.8,1.4,10.,1.4),(37.,-11.,.4,.2,.1,10.,2.6)]
    B=[hullx([(z,GX-xc,db,wb,kb,dy,ky) for z,xc,db,wb,kb,dy,ky in bs],WL,deck='team')]
    # citadel carrying the two laser mounts
    B.append(stack(ccw([(GX-7.6,-19.),(GX+7.6,-19.),(GX+8.6,-15.),(GX+8.6,15.),(GX+7.6,19.),(GX-7.6,19.),(GX-8.6,15.),(GX-8.6,-15.)]),[(9.,0),(12.2,0),(15.8,1.5),(16.4,2.1)],lambda n,c:'armor' if n[1]>.8 else 'armor2','y',(False,True)))
    for z in(-19.6,19.6):
        B.append(slabon([(GX-4.6,16.4,z*.46),(GX+4.6,16.4,z*.46),(GX+4.6,16.4,z*.82),(GX-4.6,16.4,z*.82)][::(1 if z>0 else -1)],.3,.2,'team','armor2'))
    B.append(slabon([(GX-5.,16.4,-3.4),(GX+5.,16.4,-3.4),(GX+5.,16.4,3.6),(GX-5.,16.4,3.6)],.4,.25,'team','armor2'))
    # barge ribs both sides
    for i,z in enumerate((-25.5,-17.,-8.5,0.,8.5,17.)):
        r=rib(z,12.4,3.4,10.6,8.8,'team' if i%2 else 'armor2',2.,1.)
        B.append(r.xf(t=(GX,0,0))); B.append(r.mirror().xf(t=(GX,0,0)))

    # stern drive house, mast and dish (outside every sweep)
    B.append(tower([(GX-7.,-31.),(GX+7.,-31.),(GX+8.,-28.),(GX+8.,-23.4),(GX-8.,-23.4),(GX-8.,-28.)],9.4,14.6,(.8,.3,0),top='armor2',side='armor2',band=(12.,13.),c=.5))
    B.append(slabon([(GX-4.5,14.65,-29.6),(GX+4.5,14.65,-29.6),(GX+4.5,14.65,-26.),(GX-4.5,14.65,-26.)],.3,.12,'heatgrille'))
    B+=mast(GX+5.,14.6,-24.6,10.,((.6,2.6),(.84,1.6)))
    B+=dish(GX-4.4,14.6,-24.6,1.3,30,-30)
    B.append(waterjet(GX-4.,4.,-34.5,1.8)); B.append(waterjet(GX+4.,4.,-34.5,1.8))
    # coupler on the inboard side, facing the hull's
    B.append(cp.mirror().xf(t=(GX-12.,7.,-4.))); B.append(block(GX-13.,GX-10.2,3.,11.,-8.,0.,'armor2',.6))
    for p in B: base.both(p)
    # ---------------- 1, 2: heavy lightning cannons ----------------
    gh=gunhouse([(-5.,-8.6),(5.,-8.6),(8.4,-4.),(8.6,2.),(5.,8.),(-5.,8.),(-8.6,2.),(-8.4,-4.)],.9,8.,top='team',side='armor',c=1.,sl=1.6)
    cheek=stack([(-6.,7.),(4.,7.),(5.,10.),(3.4,15.4),(-3.,15.4),(-6.,12.)],[(3.4,.3),(3.9,0),(5.4,0),(5.9,.3)],lambda n,c:'team' if n[1]>.5 else 'armor2','x')
    back=block(-3.,3.,7.,10.6,-8.2,-4.,'armor2',.6)
    tr=lathe([(-3.6,2.),(3.6,2.)],['metal'],'x',12)
    brc=stack([(-2.8,-2.4),(2.8,-2.4),(3.2,0),(2.4,2.8),(-2.4,2.8),(-3.2,0)],[(-8.,.8),(-7.,0),(6.,0),(7.4,.7)],'armor2','z')
    L=37.
    jk=lathe([(4.,2.4),(11.,2.4),(11.6,1.6),(L-3.6,1.6)],['armor2','armor2','metal'],'z',14,(True,False))
    coil=lathe([(0,2.35),(1.,2.35)],['glowO'],'z',14,(False,False))
    spc=lathe([(0,2.1),(.5,2.1)],['dark'],'z',14,(False,False))
    head=lathe([(L-3.8,1.6),(L-3.8,2.5),(L-1.6,2.5),(L-1.6,1.7),(L-1.6,.9),(L-2.4,.6)],['dark','armor2','dark','metal','glowO'],'z',14,(False,True))
    prong=stack([(-.55,1.4),(.55,1.4),(.45,3.),(-.45,3.)],[(L-2.,0),(L+.2,.2)],'armor2','z')
    collar=stack([(-2.6,-2.6),(2.6,-2.6),(3.,0),(2.4,2.6),(-2.4,2.6),(-3.,0)],[(0,.25),(.3,0),(1.6,0),(1.9,.25)],lambda n,c:'team' if n[1]>.3 else 'armor2','z')
    under=box(-.6,.6,-2.2,-1.2,11.,L-4.,'dark',('-z','+z'))
    for N,Z in((1,19.2),(2,-38.5)):
        base.add(ring(9.,.7,n=24).xf(t=(0,DY,Z)))
        T=base.child('turret%d'%N,(0,11.7,Z))
        T.add(gh); T.both(cheek); T.add(back)
        T.add(slabon([(-3.6,8.,1.),(3.6,8.,1.),(3.6,8.,6.4),(-3.6,8.,6.4)],.3,.2,'heatgrille'))
        Bp=T.child('barrel%d'%N,(0,13.3,0)); Bp.add(tr); Bp.add(brc)
        S=Bp.child('slide%d'%N,(0,0,0)); S.add(jk); S.add(head); S.add(under)
        S.add(coil,[(0,0,z) for z in(13.,16.6,20.2,23.8,27.4,31.)]); S.add(spc,[(0,0,z) for z in(14.8,18.4,22.,25.6,29.2)])
        S.add(collar,[(0,0,7.4)])
        for a in(0,120,240): S.add(prong.xf(rot('z',a)))
        S.child('flare%d'%N,(0,0,L+.5))
    # ---------------- 3-6: green laser mounts on the barges ----------------
    lh=gunhouse([(-2.6,-3.4),(2.6,-3.4),(3.6,-1.),(3.6,1.6),(2.4,3.4),(-2.4,3.4),(-3.6,1.6),(-3.6,-1.)],.4,2.6,top='armor',side='armor',c=.5,sl=.5)
    lc=block(-3.4,-2.2,2.,5.,-2.4,1.6,'armor2',.4)
    ltr=lathe([(-2.3,1.1),(2.3,1.1)],['metal'],'x',10)
    lm=block(-1.8,1.8,-1.3,1.5,-2.4,2.6,'armor',.4)
    lb=lathe([(2.4,1.),(4.,1.),(4.,.65),(8.,.65),(8.,.95),(9.,.95),(9.,.55),(8.4,.4)],['armor2','armor2','metal','dark','dark','metal','glowG'],'z',10,(False,True))
    lcoil=lathe([(0,.95),(.6,.95)],['glowG'],'z',10,(False,False))
    for N,x,z in((3,-GX,12.8),(4,-GX,-12.2),(5,GX,12.8),(6,GX,-12.2)):
        base.add(ring(4.2,.6).xf(t=(x,16.4,z)))
        T=base.child('turret%d'%N,(x,17.,z)); T.add(lh); T.add(lc); T.add(lc.mirror())
        Bp=T.child('barrel%d'%N,(0,3.,.4)); Bp.add(ltr); Bp.add(lm); Bp.add(lb); Bp.add(lcoil,[(0,0,z) for z in(4.8,6.4)])
        Bp.child('flare%d'%N,(0,0,9.4))
    base.child('wake1',(42.1,3.,-34.))
    base.child('wake2',(-42.1,3.,-34.))
    for x in(GX-1.,-GX+1.): d('text','base',(x,9.8,22.6),(0,1,0),(0,0,1),5.,3.6,False,text='L7')
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozleviathan',radius=128.78018188476562,height=0.0,mid=(-0.0,2.161105155944824,0.0),scale=SC,dirt_top=0,
                palette={'glowG':((.35,1,.35),.2,.12,1)})
