"""Celestial Maiden refinements: the torn-off stern (engine) and three scatter pieces (scrap) laid out as they lie.
Design units as in maiden.py (S=2.6 elmos each); y up."""
from maiden import *
from kit import Face,Part,pnormal

def _orient(p,hint):
    p=np.asarray(p,float); return p if pnormal(p)@np.asarray(hint,float)>=0 else p[::-1]
def plate(w,l,sag,mat,under='metal',t=.9,k=5,rag=0.,seed=0,band=()):
    """bent hull plate: width w across (x), length l (z), arched up by sag; ends ragged by rag (each ridge line its own length)"""
    r=np.random.RandomState(seed); xs=np.linspace(-w/2,w/2,k); ys=sag*(1-(2*xs/w)**2)
    z0=-l/2+r.uniform(0,rag,k); z1=l/2-r.uniform(0,rag,k); F=[]
    top=lambda i,z:(xs[i],ys[i],z); bot=lambda i,z:(xs[i],ys[i]-t,z)
    for i in range(k-1):
        j=i+1; up=np.array([-(ys[j]-ys[i]),xs[j]-xs[i],0.])
        F.append(Face(_orient([top(i,z0[i]),top(j,z0[j]),top(j,z1[j]),top(i,z1[i])],up),'livery' if i in band else mat))
        F.append(Face(_orient([bot(i,z0[i]),bot(j,z0[j]),bot(j,z1[j]),bot(i,z1[i])],-up),under))
        for zz,s in((z0,-1),(z1,1)): F.append(Face(_orient([top(i,zz[i]),top(j,zz[j]),bot(j,zz[j]),bot(i,zz[i])],(0,0,s)),under))
    for i,s in((0,-1),(k-1,1)): F.append(Face(_orient([top(i,z0[i]),top(i,z1[i]),bot(i,z1[i]),bot(i,z0[i])],(s,0,0)),under))
    return Part(F)
def put(b,part,x,z,yaw=0,y=0,tilt=0,roll=0,sc=None):
    R=rot('y',yaw)@rot('x',tilt)@rot('z',roll)
    if sc is not None: R=R@np.diag(sc)
    b.add(part.xf(R,(x,y,z)))
def pipe(L,r,mat='metal',n=6): return lathe([(-L/2,r*1.3),(-L/2+1.4,r*1.3),(-L/2+1.4,r),(L/2,r)],['brass','brass',mat],'z',n,(True,True),smooth=False)
def girder(L,w=2.4,h=2.4,mat='armor2'):
    """two rails with cross ties: a bit of the keel truss"""
    p=beam((-w,0,-L/2),(-w,0,L/2),1.4,h,mat)+beam((w,0,-L/2),(w,0,L/2),1.4,h,mat)
    for z in np.arange(-L/2+2,L/2-1,5.): p=p+beam((-w,0,z),(w,0,z+2.5),1,1,'metal',up=(0,1,0))
    return p
def hatch(r=6): return lathe([(0,r),(1.2,r),(1.6,r*.8),(1.6,0)],['armor2','brass','armor'],'y',10,(True,False),smooth=False)
def lump(x0,x1,z0,z1,h,mat='armor2'): return block(x0,x1,0,h,z0,z1,mat,1.,'z')

BELL=[(4,5.5),(8,7),(11,8.4),(18,11),(19,11.4),(21,12.3),(31,16.5),(33,16.5),(33,15.2),(11,7.4),(7,2)]   # built pointing +z (lathe faces outward that way), turned round below
BM=['armor2','brass','armor','livery','armor','metal','brass','dark','dark','dark']
# ---------------------------------------------------------------- engine: the stern, torn off, lying on its side
def engine2(name='maiden_engine'):
    """stern hull (white, slate belts, wide red band) torn off ahead of the band, thrust plate, two bells still on the frame,
    the third bell crushed and thrown aside, fuel lines and pumps over the top"""
    b=Piece('base',(0,0,0)); r=34
    hl=tube([(4,r-4),(8,r),(10,r+1.4),(14,r+1.4),(16,r),(26,r),(27,r+.8),(35,r+.8),(36,r),(46,r),(47,r+1.2),(52,r+1.2),(53,r)],
        'armor2 armor2 armor2 armor2 armor armor2 livery armor2 armor armor2 armor2 armor2'.split(),n=16)
    rng=np.random.RandomState(3)
    def keep(f):
        c=f.p.mean(0); a=np.degrees(np.arctan2(c[1],c[0]))
        if not -35<a<215: return False                                    # the underside is gone: it lies on the ground open
        return not(c[2]>46 and rng.rand()<.45)                            # ragged front where it tore off
    hl.faces=[f for f in hl.faces if keep(f)]; b.add(hl)
    for a in (60,120): b.add(block(-2,2,r-.5,r+2.6,16,46,'armor2',.8).xf(Z(a-90)))     # two ribs over the top
    for a in (35,145):                                                    # window rows
        for z in range(18,46,6): b.add(block(-1.4,1.4,r-.4,r+.8,z,z+3.4,lambda n,p:'window' if n[1]>.8 else 'armor2',.3).xf(Z(a-90)))
    for y in(-2,15):                                                      # decks inside, seen through the tears
        w=(r*r-y*y)**.5-1.5; b.add(box(-w,w,y-.6,y+.6,8,50,lambda n,p:'grille' if n[1]>.5 else 'armor2'))
    # thrust frame: a slate plate with a brass ring, struts out to the bell mounts
    b.add(stack([(-30,-8),(30,-8),(30,14),(18,26),(-18,26),(-30,14)],[(0,1),(1,0),(4,0),(5,1)],lambda n,p:'armor2' if abs(n[2])>.5 else 'metal','z'))
    b.add(lathe([(-1,9),(.5,9),(.5,7),(-1,7)],'brass','z',12,(False,False),smooth=False),[(0,9,0)])
    for x in(-19,19):
        b.add(beam((x*.3,20,4),(x,8,-6),2,2,'metal',up=(0,1,0))); b.add(beam((x*.3,-6,4),(x,4,-6),2,2,'metal',up=(0,1,0)))
    bell=lathe(BELL,BM,'z',12,(False,False),smooth=False).xf(rot('y',180))
    for x in(-19,19): b.add(bell.xf(rot('x',38),(x,6,0)))          # the frame bent: mouths raised
    for x in(-19,19):                                                     # gimbal collars and turbopumps
        b.add(lathe([(-4,6.6),(0,6.6)],'armor2','z',10,(False,True),smooth=False),[(x,6,0)])
        b.add(block(x-3,x+3,14,20,-10,-2,'armor2',1.))
        b.add(lathe([(-9,2.4),(-3,2.4)],'brass','z',8,(True,True),smooth=False),[(x*1.25,16,0)])
    for x in(-12,-6,6,12):                                                # fuel lines from the tanks forward, over the frame
        b.add(beam((x,r-3,22),(x*1.1,28,6),1.6,1.6,'brass')); b.add(beam((x*1.1,28,6),(x*1.5,17,-2),1.6,1.6,'brass'))
    # the third bell, torn away, crushed and lying on its side
    crushed=lathe(BELL,BM,'z',12,(False,False),smooth=False).xf(rot('y',180))
    b.add(crushed.xf(rot('y',-70)@rot('x',-8)@rot('z',30)@np.array([[1,0,0],[.12,.42,.18],[0,0,1]]),(42,2,-26)))
    b.add(beam((40,0,-16),(36,0,-2),1.6,1.6,'brass'))                      # its torn fuel line
    return done(b,name)

# ---------------------------------------------------------------- scrap: dense low scatter, every bit 6-20 units (15-50 elmos)
def scrap_plates(name='maiden_scrap1'):
    """bent hull plates and broken ribs"""
    b=Piece('base',(0,0,0))
    L=[(0,0,20,24,3.,'armor',20,1),(-22,10,14,18,2.5,'armor',-35,2),(20,-14,16,14,2,'livery',60,3),(-8,-22,12,16,2,'armor',100,4),
       (24,16,12,10,1.6,'armor2',15,5),(-26,-10,10,12,2,'armor',150,6),(6,26,10,13,1.8,'armor',-70,7),(-14,28,8,9,1.4,'livery',30,8),
       (30,2,8,10,1.5,'armor',80,9),(-30,22,8,8,1.2,'armor2',-10,10),(12,-30,9,8,1.4,'armor',45,11)]
    for x,z,w,l,s,m,yw,sd in L: put(b,plate(w,l,s,m,rag=l*.25,seed=sd),x,z,yw,y=.8,tilt=4*np.sin(sd),roll=5*np.cos(sd*1.7))
    for x0,z0,x1,z1,y in((-14,4,12,14,3.4),(4,-30,26,-22,1.2),(-34,-2,-24,18,1.2),(14,6,34,10,1.4)):    # ribs, some resting on plates
        b.add(beam((x0,y,z0),(x1,y+.3,z1),2.2,2.4,'armor2'))
    b.add(beam((-4,4.5,-6),(6,3.4,10),1.4,1.4,'metal'))
    return done(b,name)
def scrap_machinery(name='maiden_scrap2'):
    """pipes, a girder, a hatch and machinery lumps"""
    b=Piece('base',(0,0,0))
    put(b,girder(30),-6,2,yaw=25,y=1.2); put(b,girder(18),22,-18,yaw=-60,y=1.2)
    put(b,hatch(7),18,14); put(b,hatch(5),-26,-20,tilt=10)
    for x,z,yw,L,r in((-24,8,70,26,1.8),(-20,12,62,22,1.3),(16,-30,80,20,1.6),(28,6,-20,14,2.2),(-8,26,95,18,1.4),(10,22,40,12,1.2)):
        put(b,pipe(L,r),x,z,yw,y=r)
    put(b,lump(-6,6,-5,5,6),6,-6,yaw=20); put(b,lump(-4,4,-6,6,5,'metal'),-20,-6,yaw=-15)
    put(b,lump(-5,5,-3,3,4),-2,18,yaw=70)
    b.add(lathe([(0,4),(5,4),(6,3)],['armor2','brass'],'y',10,(False,True),smooth=False),[(-4,0,-28)])          # pump drum
    b.add(lathe([(0,3.2),(7,3.2)],'metal','z',8,(True,True),smooth=False).xf(rot('y',-30),(-30,3,-30)))
    for x,z,w,l,s,yw,sd in((26,-4,10,10,1.2,30,21),(-30,18,9,9,1.,-40,22),(0,30,10,8,1.,10,23)): put(b,plate(w,l,s,'armor',rag=2.5,seed=sd),x,z,yw,y=.8)
    return done(b,name)
def scrap_mixed(name='maiden_scrap3'):
    """one big torn plate with the red band, bits of rib, pipe and plating around it"""
    b=Piece('base',(0,0,0))
    put(b,plate(34,30,4.5,'armor',rag=8,k=7,seed=31,band=(2,)),0,0,yaw=12,y=.9,tilt=3)
    for x,z,w,l,s,m,yw,sd in((-30,-16,12,14,2,'armor',-30,32),(28,-20,12,10,1.6,'armor2',50,33),(-24,26,10,12,1.6,'livery',75,34),
                              (30,22,10,9,1.4,'armor',-20,35),(4,-32,9,10,1.4,'armor',20,36)):
        put(b,plate(w,l,s,m,rag=3,seed=sd),x,z,yw,y=.8)
    b.add(beam((-34,1.2,4),(-22,1.2,16),2.4,2.4,'armor2')); b.add(beam((18,1.2,-30),(34,1.2,-8),2.2,2.2,'armor2'))
    put(b,pipe(22,1.6),12,30,-75,y=1.6); put(b,hatch(5),-10,-30)
    put(b,lump(-4,4,-5,5,4.5),34,6,yaw=30)
    return done(b,name)

SECTIONS={'engine2':engine2,'scrap_plates':scrap_plates,'scrap_machinery':scrap_machinery,'scrap_mixed':scrap_mixed}
cfg=lambda k,**o:dict(dict(kind='land',chunks=k,hmax=70,spread=1.0,shards=0,drop=0),**o)
PIECES={'maiden_engine':('engine2',2,cfg(2,hmax=90,calm=4.,maxparts=6),2048),
 'maiden_scrap1':('scrap_plates',1,cfg(3,hmax=18,calm=6.,spread=1.05),512),
 'maiden_scrap2':('scrap_machinery',2,cfg(3,hmax=18,calm=6.,spread=1.05),512),
 'maiden_scrap3':('scrap_mixed',3,cfg(3,hmax=18,calm=6.,spread=1.05),512)}

