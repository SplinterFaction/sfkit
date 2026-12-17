"""Neutral missiles x1 to x4, used by both sides. They grow in size AND change shape, so each is told apart in flight:
x1 dart, x2 twin-winged hunter, x3 cruise missile with four boosters, x4 fat siege warhead with a ring tail.
Along +z, centred on the origin of 'base'. Length, width and the offset of 'base' are those of the originals."""
from kit import *
Z=lambda a:rot('z',a)
X=(45,135,225,315)
# projectiles are drawn by the engine's plain shader, where reflectivity darkens the paint: lighter and much less shiny than units
PAINT={'armor':((.74,.755,.77),.12,0,0),'armor2':((.33,.35,.38),.12,0,0),'team':((.05,.05,.06),.10,.95,.16),'dark':((.14,.145,.155),.08,0,0),
 'metal':((.46,.47,.48),.2,0,0),'amber':((.98,.64,.10),.08,0,0)}
def fin(poly,t,mat='team',edge='armor2',c=.5):
    """flat fin standing up from the body: poly [(z,r)], thickness t"""
    return stack(poly,[(-t/2,c),(-t/2+c*.6,0),(t/2-c*.6,0),(t/2,c)],lambda n,p:mat if abs(n[0])>.8 else edge,'x')
def fins(pc,poly,t,angles=X,**k):
    f=fin(poly,t,**k)
    for a in angles: pc.add(f.xf(Z(a)))
def body(prof,mats,n=8,caps=(False,False)): return lathe(prof,mats,'z',n,caps,smooth=False)
def nozzle(z,r,d,n=8):
    """engine bell opening backwards at z, glowing inside"""
    return lathe([(z+d,r*.8),(z,r),(z,r*.8),(z+d*.5,r*.62),(z+d*.55,0)],['metal','dark','heat','heat'],'z',n,(False,False),smooth=False)
def done(b,name,sc,radius,height): return dict(root=b,decals=[],name=name,radius=radius,height=height,mid=(0,0,0),scale=sc,dirt_top=0,palette=PAINT)

def x1():
    """dart: needle nose, four swept tail fins. 64 long, 34 wide in design units"""
    s=.2488; b=Piece('base',(0,0,7/s)); e=32
    b.add(body([(-28,5.4),(-25,6.6),(-14,6.6),(-13,7.4),(-10,7.4),(-9,6.6),(8,6.6),(9,7.2),(13,7.2),(14,6.2),(24,3.4),(e,.5)],['dark','armor2','armor2','amber','armor2','armor','armor2','team','armor2','armor','heat'],caps=(False,True)))
    b.add(nozzle(-e,5.2,6))
    fins(b,[(-31.5,11),(-30,21),(-22,21),(-6,6),(-25,6)],2.4)
    return done(b,'neutralmissilex1',s,9.632,4.9)
def x2():
    """hunter: long strakes ending in big tail fins, canards at the nose, seeker eye"""
    s=.4; b=Piece('base',(0,0,14/s)); e=39.8
    b.add(body([(-35,5.6),(-32,7.4),(-20,7.4),(-19,8.2),(-15,8.2),(-14,7.4),(2,7.4),(3,6.6),(5,6.6),(6,7.4),(19,7.4),(20,6.8),(22,6.8),(23,7.2),(31,4.8),(36,2.6),(e,1.2)],
        ['dark','armor2','armor2','amber','armor2','armor','dark','heat','dark','armor','dark','armor2','armor2','armor','dark','heat'],caps=(False,True)))
    b.add(nozzle(-e,5.6,6.5))
    fins(b,[(-39,12),(-37.5,21),(-29,21),(-17,12),(4,9.4),(8,6.4),(-30,6.4)],2.2)
    fins(b,[(13,6.4),(11.5,15),(15.5,15),(25,6)],1.8,mat='armor2',edge='armor')
    for a in(0,90,180,270): b.add(block(-1.5,1.5,6.6,8.8,-12,0,'armor2',.6).xf(Z(a)))
    return done(b,'neutralmissilex2',s,16.912,9.)
def x3():
    """cruise: shouldered hull, two broad swept wings, tail cross, four strapped-on boosters"""
    s=.5; b=Piece('base',(0,0,21/s)); e=47.8
    b.add(body([(-40,7),(-36,9),(-12,9),(-11,10.4),(-6,10.4),(-5,9.6),(16,9.6),(17,8.6),(19.5,8.6),(20.5,9.8),(27,9.8),(28,8.8),(37,6),(43,3),(e,1)],
        ['dark','armor2','armor2','amber','armor2','armor','dark','heat','dark','team','armor2','armor','armor2','heat'],caps=(False,True)))
    b.add(nozzle(-e,7,9))
    # boosters in the corners
    bo=lathe([(-41,2.6),(-39,3.8),(-16,3.8),(-15,4.3),(-13,4.3),(-12,3.8),(-7,2.4),(-4,.8)],['dark','armor','amber','amber','amber','armor2','armor2'],'z',8,(False,True),smooth=False)
    at=[(x*9.2,y*9.2,0) for x in(-1,1) for y in(-1,1)]
    b.add(bo,at); b.add(nozzle(-44.5,3.2,5),at)
    # wings left and right, tail fins up and down
    fins(b,[(-24,9),(-22,25.2),(-14,25.2),(12,9)],2.4,(90,270))
    fins(b,[(-45,12),(-43.5,20),(-36,20),(-20,8),(-38,8)],2.2,(0,180))
    fins(b,[(-45,14),(-43.5,20),(-38,20),(-30,12),(-38,10)],2.2,(90,270),mat='armor2',edge='armor')
    for a in(0,180): b.add(block(-2.4,2.4,8.6,11.4,-3,13,lambda n,p:'armor2' if n[1]<.8 else 'grille',.8).xf(Z(a)))
    fins(b,[(28,8),(26.5,14),(30,14),(37,5.4)],1.8,mat='armor2',edge='armor')
    return done(b,'neutralmissilex3',s,25.367,13.)
def x4():
    """siege warhead: fat armoured body with ribs and a hot seam, blunt stepped nose, ring tail on four fins"""
    s=.6; b=Piece('base',(0,0,29/s)); e=53.1
    b.add(body([(-46,7),(-40,10),(-28,12),(-20,16.4),(-17,17.6),(8,17.6),(9,15.8),(13,15.8),(14,17.6),(24,17.6),(33,14.4),(34,12.6),(37,12.6),(38,13),(45,8.6),(46,4.6),(e,3.4)],
        ['dark','armor2','armor2','armor2','armor','dark','heat','dark','team','armor','dark','heat','armor2','armor2','dark','metal'],n=8,caps=(False,True)))
    b.add(nozzle(-e,8,10))
    # armour ribs over the hot seam
    for a in range(0,360,45): b.add(block(-2.6,2.6,15.4,19.6,-14,22,lambda n,p:'armor2',1.).xf(Z(a+22.5)))
    # ring tail
    b.add(lathe([(-50,25.6),(-49,27),(-36,27),(-34,25.6),(-34,24),(-50,24),(-50,25.6)],['armor2','team','armor2','armor2','dark','armor2'],'z',16,(False,False),smooth=False))
    fins(b,[(-48,8),(-48,24.6),(-36,24.6),(-14,16),(-20,10)],3.,mat='armor',edge='armor2')
    return done(b,'neutralmissilex4',s,33.84,18.)
def nuke():
    """strategic missile: tall three-stage rocket, swollen warhead with a hot containment seam and hazard teeth, four engine bells, delta fins.
    Not fired by anything at the moment (enuke.s3o is only named by the commanders' death explosions)"""
    s=.8; b=Piece('base',(0,0,34.47/s)); e=59.36
    # stages, from the tail up: skirt, first stage, waist, second stage, collar, swollen warhead, stepped nose
    b.add(body([(-50,10.4),(-47,12.6),(-40,12.6),(-38.5,11.2),(-16,11.2),(-15,12.2),(-11,12.2),(-10,11.2),(-8,9.4),(-5,9.4),(-3.5,10.4),(13,10.4),(14,11.4),(17,11.4),(18,8.6),(21,8.6),(25,13),(31,14.2),(32,13),(34.5,13),(35.5,14.2),(39,13.6),(47,9.6),(48,8),(50,8),(50.6,8.4),(56,3.6),(e,1.2)],
        'dark armor2 armor2 armor armor2 amber armor2 dark dark armor2 armor armor2 team dark dark armor2 team dark heat dark armor armor dark heat armor2 armor2 metal'.split(),n=12,caps=(True,True)))
    # cluster of four bells around a small one
    for a in X: b.add(nozzle(-e,5.,11,10).xf(Z(a),(0,0,0)),[(5.6*np.cos(np.radians(a)),5.6*np.sin(np.radians(a)),0)])
    # delta fins, with steering vanes higher up between them
    fins(b,[(-57,21),(-55,29.2),(-45,29.2),(-19,11),(-44,11)],3.)
    fins(b,[(-4,9),(-5.5,16),(0,16),(8,9.6)],2.,angles=(0,90,180,270),mat='armor2',edge='armor')
    # cable ducts along the stages, and the cage that holds the warhead
    for a in(0,90,180,270):
        b.add(block(-1.9,1.9,10.,13.2,-37,-18,lambda n,p:'armor2' if n[1]<.8 else 'grille',.7).xf(Z(a)))
    for a in range(0,360,60): b.add(block(-1.5,1.5,12.,15.8,24,40.5,'armor2',.8).xf(Z(a)))
    # hazard teeth around the first stage ring
    for a in range(0,360,30): b.add(block(-1.5,1.5,11.4,12.5,-15.,-11.,'dark',.2).xf(Z(a)))
    d=done(b,'enuke',s,46.,20.); d['mid']=(0,0,34.); return d
