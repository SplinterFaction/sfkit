"""The Celestial Maiden: an old Ateran cruiser refitted for exploration, destroyed in orbit over Nu-Gua.
Sections of the ship are built here; maidenmake.py tears them into wreck pieces that become map features.
x side, y up, z forward; design units, scale S elmos each."""
from kit import *
S=2.6
Z=lambda a:rot('z',a)
# her own colours: no team colour on a feature. White hull, slate belts, dark red livery, brass fittings
PAINT={'livery':((.50,.09,.07),.30,0,0),'brass':((.42,.32,.17),.38,0,0),'window':((.05,.07,.09),.7,0,0),'armor':((.62,.63,.63),.4,0,0)}
def tube(prof,mats,n=16,caps=(False,False)): return lathe(prof,mats,'z',n,caps,smooth=False)
def done(b,name): return dict(root=b,decals=[],name=name,radius=100,height=50,mid=(0,0,0),scale=S,dirt_top=0,palette=PAINT)
def decks(b,r,z0,z1,ys,mat='armor2'):
    """deck floors and cross walls inside a hull of radius r: what shows when it is torn open"""
    for y in ys:
        w=(r*r-y*y)**.5-1.5; b.add(box(-w,w,y-.6,y+.6,z0,z1,lambda n,p:'grille' if n[1]>.5 else mat))
    for z in np.arange(z0+8,z1-4,18.):
        b.add(lathe([(z,r-1.5),(z+1.2,r-1.5)],'armor2','z',16,(True,True),smooth=False))
def hull(name='maiden_hull'):
    """mid hull: armour belts, a livery band, window rows, ribs, a docking port; three decks inside"""
    b=Piece('base',(0,0,0)); r=40
    b.add(tube([(-52,r),(-50,r+1.6),(-44,r+1.6),(-42,r),(-20,r),(-19,r+.8),(-11,r+.8),(-10,r),(8,r),(9,r+1.2),(22,r+1.2),(23,r),(42,r),(44,r+1.6),(50,r+1.6),(52,r)],
        'armor2 armor2 armor2 armor armor2 livery armor2 armor armor2 armor armor2 armor armor2 armor2 armor2'.split(),n=16))
    for a in range(0,360,45): b.add(block(-2.2,2.2,r-.5,r+3.2,-41,41,'armor2',1.).xf(Z(a+11.25)))          # ribs along the hull
    for a in (33.75,146.25,213.75,326.25):                                                          # window rows
        for z in range(-36,40,6): b.add(block(-1.6,1.6,r-.4,r+.9,z,z+3.6,lambda n,p:'window' if n[1]>.8 else 'armor2',.3).xf(Z(a-90)))
    b.add(lathe([(r-1,7),(r+5,7),(r+6,5.4),(r+6,4.2),(r+3,4.2)],['armor2','brass','brass','dark'],'x',10,(False,True),smooth=False))   # docking port
    for a in (90,270): b.add(block(-5,5,r-.5,r+4.5,-6,18,lambda n,p:'grille' if n[1]>.8 else 'armor2',1.2).xf(Z(a)))
    decks(b,r,-50,50,(-18,0,18))
    for x in(-22,22): b.add(lathe([(-50,2.2),(50,2.2)],'brass','z',6,(False,False),smooth=False),[(x,-12,0)])   # pipes
    return done(b,name)
def engine(name='maiden_engine'):
    """stern: thrust frame with three great engine bells, fuel lines and radiator fins"""
    b=Piece('base',(0,0,0)); r=40
    b.add(tube([(10,r),(12,r+1.6),(20,r+1.6),(22,r),(40,r),(41,r+1),(47,r+1),(48,r)],'armor2 armor2 armor2 armor armor2 livery armor2'.split()))
    b.add(tube([(10,r),(-2,r-10),(-4,r-10)],['armor2','dark'],caps=(True,False)))
    bell=lathe([(-4,6),(-10,7),(-34,17),(-36,17),(-36,15.6),(-12,6.2),(-8,2)],['metal','armor2','brass','dark','dark','dark'],'z',12,(False,False),smooth=False)
    for a in (90,210,330): b.add(bell,[(19*np.cos(np.radians(a)),19*np.sin(np.radians(a)),0)])
    for a in (30,150,270): b.add(lathe([(-2,3),(-20,3),(-22,4.6),(-24,4.6)],['brass','brass','metal'],'z',8,(False,True),smooth=False),[(30*np.cos(np.radians(a)),30*np.sin(np.radians(a)),0)])
    for a in range(0,360,60): b.add(stack([(12,r),(14,r+16),(34,r+16),(44,r)],[(-1,.5),(-.5,0),(.5,0),(1,.5)],lambda n,p:'grille' if abs(n[0])>.8 else 'armor2','x').xf(Z(a)))
    decks(b,r,12,48,(-16,6)); return done(b,name)
def bow(name='maiden_bow'):
    """prow: armoured nose with the sensor boom and deflector plates"""
    b=Piece('base',(0,0,0)); r=40
    b.add(tube([(-40,r),(-38,r+1.6),(-32,r+1.6),(-30,r),(-12,r-2),(-11,r-1),(-5,r-2.4),(-4,r-4),(16,r-16),(17,r-15),(22,r-19),(23,r-21),(36,8),(40,6)],
        'armor2 armor2 armor2 armor armor2 livery armor2 armor armor2 brass armor2 armor2 dark'.split(),caps=(False,True)))
    b.add(lathe([(40,2.4),(66,1.6),(67,3),(71,3),(72,1)],['metal','brass','brass','brass'],'z',8,(False,True),smooth=False))
    for a in range(0,360,90): b.add(stack([(-28,r-1),(-24,r+7),(2,r+4),(20,r-17)],[(-1.6,.6),(-1,0),(1,0),(1.6,.6)],'armor2','x').xf(Z(a+45)))
    for a in range(0,360,90): b.add(block(-7,7,r-7,r-3,-2,13,lambda n,p:'window' if n[1]>.8 else 'armor2',1.).xf(Z(a)).xf(rot('x',0)))
    decks(b,r-3,-38,-6,(-14,8)); return done(b,name)
def bridge(name='maiden_bridge'):
    """the observation deck: a windowed gallery on a stalk above the hull, with the antenna mast"""
    b=Piece('base',(0,0,0))
    b.add(stack([(-34,-12),(34,-12),(40,0),(34,12),(-34,12),(-40,0)],[(0,2),(2,0),(9,0),(11,3)],lambda n,p:'armor' if n[1]>.5 else 'armor2','y'))    # hull roof slab it stood on
    b.add(block(-12,12,10,26,-9,9,'armor2',2.,'y'))
    b.add(stack([(-30,-14),(-22,-22),(22,-22),(30,-14),(30,14),(22,22),(-22,22),(-30,14)],[(26,3),(28,0),(31,0),(31.5,1),(37.5,1),(38,0),(41,0),(44,5)],
        lambda n,p:'window' if abs(n[1])<.3 and 31.4<p[1]<37.6 else ('livery' if 28<p[1]<31 and abs(n[1])<.3 else ('armor' if n[1]>.5 else 'armor2')),'y'))
    b.add(lathe([(44,3),(70,1.4),(71,2.6),(74,2.6),(75,.6)],['metal','brass','brass','brass'],'y',8,(False,True),smooth=False),[(-10,0,-6)])
    b.add(lathe([(44,9),(46,9),(50,2),(52,2)],['armor2','brass','metal'],'y',10,(False,True),smooth=False),[(12,0,6)])
    for x in(-26,26): b.add(beam((x*.5,10,0),(x,27,0),3,3,'armor2',up=(0,0,1)))
    b.add(box(-27,27,31.4,32.2,-19,19,'grille')); return done(b,name)
def spine(name='maiden_spine'):
    """keel truss between the hull and the engines, with cable trunks and two tank cradles"""
    b=Piece('base',(0,0,0)); L=70; w=13
    for x,y in((-w,-w),(w,-w),(w,w),(-w,w)): b.add(beam((x,y,-L),(x,y,L),3.4,3.4,'armor2',up=(1,0,0)))
    for z in np.arange(-L,L+1,20.):
        b.add(lathe([(z-1.4,w*1.45),(z+1.4,w*1.45)],'armor','z',4,(True,True),phase=.5,smooth=False))
    for i,z in enumerate(np.arange(-L,L-1,20.)):
        for a in range(4):
            p=[(-w,-w),(w,-w),(w,w),(-w,w)]; q=p[a],p[(a+1)%4]; s=i%2
            b.add(beam((q[s][0],q[s][1],z),(q[1-s][0],q[1-s][1],z+20),2,2,'metal',up=(.3,.9,.2)))
    b.add(lathe([(-L,4),(L,4)],'brass','z',8,(False,False),smooth=False)); b.add(lathe([(-L,2),(L,2)],'livery','z',6,(False,False),smooth=False),[(6,5,0)])
    return done(b,name)
def tank(name='maiden_tank'):
    """reaction mass tanks: two domed cylinders in a cradle, one split open"""
    b=Piece('base',(0,0,0))
    t=lathe([(-30,0),(-29,8),(-24,15),(-20,16.5),(-19,17.6),(-15,17.6),(-14,16.5),(14,16.5),(15,17.6),(19,17.6),(20,16.5),(24,15),(29,8),(30,0)],
        'armor armor armor armor2 livery armor2 armor armor2 brass armor2 armor armor armor'.split(),'z',12,(False,False),smooth=False)
    b.add(t,[(-19,0,0),(19,0,0)])
    for z in(-17,17): b.add(block(-40,40,-3,3,z-2.5,z+2.5,'armor2',1.))
    b.add(lathe([(-30,3),(-40,3),(-41,4.4),(-44,4.4)],['brass','brass','metal'],'z',8,(False,True),smooth=False),[(-19,0,0),(19,0,0)])
    return done(b,name)
def array(name='maiden_array'):
    """communications dish on its mount, and a radiator panel wing"""
    b=Piece('base',(0,0,0))
    b.add(lathe([(0,3),(4,8),(9,26),(10,27.5),(11,27.5),(10.4,26),(5.5,8.6),(4,3),(16,1),(17,2),(19,2)],['armor2','armor','armor2','armor2','window','window','dark','metal','brass','brass'],'y',14,(True,True),smooth=False),[(0,6,0)])
    b.add(block(-5,5,0,7,-5,5,'armor2',1.5,'y'))
    for s in(-1,1):
        for k in range(3): b.add(block(s*(8+k*22),s*(28+k*22),1,3,-16,16,lambda n,p:'livery' if abs(n[1])>.8 and k==1 else ('grille' if abs(n[1])>.8 else 'armor2'),.6))
        b.add(beam((s*5,2,0),(s*74,2,0),2.4,2.4,'metal',up=(0,0,1)))
    return done(b,name)
def scrap(name='maiden_scrap'):
    """loose wreckage: hull plates, a rib, pipes and a hatch, for scattering between the big pieces"""
    b=Piece('base',(0,0,0)); r=40
    for a,z,m in((0,0,'armor'),(40,26,'livery'),(-45,-24,'armor2'),(85,-6,'armor')):
        f=np.radians(np.linspace(a-14,a+14,5)+90); b.add(loft([[(np.cos(t)*rr,np.sin(t)*rr-r,z+dz) for t in f]+[(np.cos(t)*(rr-1.5),np.sin(t)*(rr-1.5)-r,z+dz) for t in f[::-1]] for dz,rr in((-9,r),(9,r))],lambda n,p,m=m:m if n[1]>.2 else 'metal'),[(a*.5,0,0)])
    b.add(beam((-30,2,34),(26,2,40),3,3,'armor2')); b.add(lathe([(-26,2),(22,2)],'brass','z',6,(True,True),smooth=False),[(-34,2,-30)])
    b.add(lathe([(0,7),(2,7),(3,5.5),(3,0)],['armor2','brass','dark'],'y',10,(True,False),smooth=False),[(30,0,-34)])
    b.add(block(-6,6,0,5,-4,4,'armor2',1.2),[(-10,0,-44)])
    return done(b,name)
