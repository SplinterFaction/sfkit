"""Refined Celestial Maiden sections: the observation gallery (bridge) and the communications array.
bridge: the gallery fell off its stalk and lies upright; its roof is torn away at the front, so from above you look
into a command deck (consoles under the canted windows, a command dais, two seat tiers); the canted glazing band with
white mullions runs round the rim; the antenna mast lies broken beside it, the stalk stub behind.
array: the dish lies tilted on its rim, concave white face up, with its feed horn on three struts; its yoke pedestal
stands beside it; radiator wings are bent at their hinges, one folded into the ground."""
from maiden import *
from kit import Face,Part,inset
TILT=30
PAL2=dict(PAINT,deck=((.66,.66,.64),.4,0,0),seat=((.62,.11,.07),.3,0,0),glass=((.05,.09,.12),.85,0,0),brass=((.40,.31,.17),.35,0,0),team=((.215,.235,.26),.46,0,0))     # tarnished brass; shards never take team colour
def fin(b,name): d=done(b,name); d['palette']=PAL2; return d
def flip(p,mat=None): return Part([Face(f.p[::-1],(mat(f) if callable(mat) else mat) or f.mat) for f in p.faces])
def at3(p2,y): return np.array([(x,y,z) for x,z in p2])

def bridge(name='maiden_bridge'):
    b=Piece('base',(0,0,0))
    poly=np.array([(-26,-8),(-14,-20),(14,-20),(26,-8),(26,14),(20,20),(-20,20),(-26,14)],float)
    G=5.; W=5.2; H=11.                                                         # glazing lean, wall top, rim height
    def wall(n,p):
        if p[1]>W and n[1]>.3: return 'armor' if n[2]>.5 else 'glass'        # canted glazing all round but the rear
        if 3<p[1]<4.2: return 'livery'
        return 'armor2' if p[1]<1.6 else 'armor'
    b.add(stack(poly,[(0,1.5),(1.5,0),(3,0),(4.2,0),(W,0),(H,G)],wall,'y',(False,False)))
    T=1.2; ip=inset(poly,T)                                                    # inner skin of the wall
    b.add(flip(stack(ip,[(2,0),(W,0),(H,G)],lambda n,p:'armor','y',(False,False))))
    o,i=at3(inset(poly,G),H),at3(inset(poly,G+T),H)                            # top frame between both skins
    b.add(Part([Face([o[k],o[(k+1)%8],i[(k+1)%8],i[k]][::-1],'armor2') for k in range(8)]))
    b.add(stack(ip,[(1,0),(2,0)],lambda n,p:'deck','y',(False,True)))        # deck floor
    P0,PG=at3(poly,W),at3(inset(poly,G),H)
    for k in range(8):                                                         # mullions over the glazing
        j=(k+1)%8
        for t in((0,.34,.67) if k not in(4,5) else (0,)):
            a=P0[k]+(P0[j]-P0[k])*t; c=PG[k]+(PG[j]-PG[k])*t; out=nrm((a+c)/2*[1,0,1])*.25
            b.add(beam(a+out,c+out,1.4,.9,'armor',up=(0,1,0)))
    # roof: only the rear is left, torn along a ragged line; two of its plates fell into the deck
    r=inset(poly,G-.6); rag=[(19.4,4),(15,6.5),(11,2.5),(6,5.5),(3,9.5),(-2,7),(-8,10.5),(-12,6),(-16,8.5),(-19.4,5)]
    rp=np.array(rag+[(-19.4,r[7][1]),r[6],r[5],(19.4,r[4][1])])
    b.add(stack(rp,[(H-.4,0),(H+1.2,0)],lambda n,p:'armor' if n[1]>.5 else 'armor2','y'))
    b.add(block(-15,15,H+1,H+1.7,14.5,16.5,'livery',.3,'x'))                  # livery stripe on the roof
    b.add(lathe([(H+1,3.4),(H+2,3.4),(H+3.2,2.2),(H+3.8,.8)],['armor2','brass','metal'],'y',10,(False,True),smooth=False),[(13,0,12)])   # sensor dome
    b.add(lathe([(H+1,2.6),(H+4.5,1.8),(H+5,1.2)],['armor2','dark'],'y',8,(False,True),smooth=False),[(-12,0,15)])          # mast stump
    b.add(block(-6,6,0,.9,-4,4,lambda n,p:'armor' if n[1]>.5 else 'armor2',.3,'x').xf(rot('z',24)@rot('x',-12)@rot('y',20),(-8,3.6,-2)))
    b.add(block(-4,4,0,.9,-3,3,lambda n,p:'armor' if n[1]>.5 else 'armor2',.3,'x').xf(rot('z',-16)@rot('x',22)@rot('y',-35),(13,4.2,-9)))
    # inside: consoles under the front windows, command dais, two seat tiers
    def console(L):
        return stack([(0,0),(2.6,0),(2.6,2.)],[(-L/2,0),(L/2,0)],lambda n,p:'window' if n[1]>.3 else 'metal','x')
    for x0,z0,a in((0,-16.4,0),(-17.4,-9.6,45),(17.4,-9.6,-45)):
        b.add(console(9 if a==0 else 7).xf(rot('y',a),(x0,2,z0)))
    b.add(lathe([(2,4.2),(2.6,4.2),(2.6,3.4),(3,3.4)],['brass','armor2','armor2'],'y',12,(False,True),smooth=False),[(0,0,-8)])    # dais
    seat=lambda:box(-1.1,1.1,0,1.,-1,1,'seat')+box(-1.1,1.1,0,2.4,.5,1.1,'seat')
    b.add(seat().xf(None,(0,3,-8)))
    for y,z0,z1,xs in((2.8,-3,4,(-15,-10,-5,5,10,15)),(3.6,4,12,(-15,-10,-5,0,5,10,15))):
        b.add(block(-21,21,1.8,y,z0,z1,lambda n,p:'deck' if n[1]>.5 else 'armor2',.3,'x'))
        for x in xs: b.add(seat().xf(None,(x,y,z0+3)))
        b.add(block(-17,17,y,y+1.3,z0+.6,z0+1.6,'metal',.25,'x'))              # desk in front of each tier
    # the antenna mast, fallen beside the gallery and snapped in two; the stalk stub lies behind
    m1=lathe([(0,1.6),(20,1.3)],'armor2','x',8,(True,True),smooth=False)
    m2=lathe([(0,1.3),(14,1.),(15,2.2),(18,2.2),(19,.5)],['armor2','brass','brass','metal'],'x',8,(True,True),smooth=False)
    b.add(m1.xf(rot('y',-14),(29,1.5,-16)))
    b.add(m2.xf(rot('y',8),(49.5,1.3,-11.5)))
    for t,L in((5,8),(13,6)):
        c=np.array([29,1.5,-16])+rot('y',-14)@np.array([t,0,0]); d=rot('y',-14)@np.array([0,0,1])
        b.add(beam(c-d*L/2+[0,.3,0],c+d*L/2+[0,.3,0],.7,.7,'metal'))
    b.add(stack([(-7,-7),(7,-7),(7,7),(-7,7)],[(-1.2,0),(.2,0)],'armor2','y'),[(42,0,4)])          # mast foot plate, torn off the roof
    b.add(lathe([(.2,2.2),(4,1.6)],'metal','y',8,(False,True),smooth=False),[(42,0,4)])
    st=tube([(-8,6.4),(-6.5,7.2),(-2.5,7.2),(-1,6.4),(8,6.4)],'armor2 livery armor2 armor2'.split(),n=12,caps=(True,True))
    b.add(st.xf(rot('y',28)@rot('x',-6),(-14,5.2,29)))
    return fin(b,name)

def array(name='maiden_array'):
    b=Piece('base',(0,0,0));
    dish=lathe([(0,4),(3,10),(6.5,18),(8.5,22),(9.5,22.6),(10,22.6),(9.2,21.6),(5.5,14),(3.2,7),(2.2,3.5)],
               ['armor2','armor2','armor2','armor2','livery','livery','armor','armor','armor2'],'y',16,(True,True),smooth=False)
    hub=lathe([(-4,3.2),(0,3.2)],'metal','y',10,(True,False),smooth=False)
    horn=lathe([(19.5,1.4),(17.5,1.4),(15.2,3.2),(14.8,3.2)],['brass','brass','dark'],'y',10,(True,True),smooth=False)
    strut=[beam((np.cos(a)*21.2,9.6,np.sin(a)*21.2),(np.cos(a)*1.4,18,np.sin(a)*1.4),.8,.8,'metal') for a in np.radians([90,210,330])]
    grp=[dish,hub,horn]+strut
    R=rot('z',-6)@rot('x',TILT)
    lo=min((f.p@R.T)[:,1].min() for q in grp for f in q.faces)
    for q in grp: b.add(q.xf(R,(-8,-lo-1.5,0)))
    # yoke pedestal, still standing on its torn deck plate, one fork arm snapped off short
    Y=(19,0,12)
    b.add(stack([(-8,-7),(8,-7),(9,6),(-7,8)],[(-.8,0),(.6,0)],lambda n,p:'armor' if n[1]>.5 else 'armor2','y'),[Y])
    b.add(lathe([(.6,7),(2,7),(2.6,6),(4.4,5.6),(5.2,4.4)],['armor2','livery','armor2','armor'],'y',12,(False,True),smooth=False),[Y])
    b.add(block(-4.6,-2.6,5,13,-1.4,1.4,'armor2',.4,'y'),[Y])
    b.add(block(2.6,4.6,5,8,-1.4,1.4,'armor2',.4,'y'),[Y])
    b.add(lathe([(-5.5,1.6),(5.5,1.6)],'brass','x',8,(True,True),smooth=False).xf(rot('z',30),(Y[0]-3.6,12,Y[2])))   # axle stub hanging
    # radiator wings, bent at their hinges
    def panel(L,mid):
        return block(0,L,0,1.6,-14,14,lambda n,p:('livery' if mid else 'grille') if n[1]>.8 else 'armor2',.5,'x')
    b.add(beam((24,1.2,0),(44,1.2,0),2.2,2.2,'metal',up=(0,1,0)))
    b.add(panel(19,False).xf(rot('z',2),(25,.3,0)))
    b.add(panel(19,True).xf(rot('x',7)@rot('z',17),(44.5,.6,0)))
    b.add(beam((44,1.6,0),(62,7.2,0),2,2,'metal',up=(0,1,0)))
    b.add(panel(18,False).xf(rot('y',180)@rot('x',-9)@rot('z',-11),(-31,2.4,1)))     # folded down into the ground
    b.add(beam((-30,1.4,0),(-46,-1,2),2,2,'metal',up=(0,1,0)))
    b.add(panel(12,False).xf(rot('y',-28),(-44,-.2,-22)))                             # a loose panel, torn off
    return fin(b,name)

SECTIONS={'bridge':bridge,'array':array}
big=lambda k,**o:dict(dict(kind='land',chunks=k,hmax=70,spread=1.0,shards=10,drop=0),**o)
PIECES={'maiden_bridge':('bridge',13,big(3,hmax=55,calm=6.,maxparts=8,shards=8),1024),
        'maiden_array':('array',8,big(4,hmax=60,calm=6.,maxparts=9,shards=10),1024)}
