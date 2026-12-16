"""Fed shipyard: two talon piers with open water between. Each pier: a sand quay with a light line on the water side,
a feathered team wall on the outside stepping down to a beak point at the front (+z), three nano cranes leaning in."""
from bldkit import *
SC=.9
WL=5.                         # water surface
XI=96.5                       # quay edge (lane is |x|<95)
def hull_mat(n,p):
    if p[1]<WL+.2 and n[1]<.9: return 'dark'
    if p[1]<WL+1.6 and abs(n[1])<.7: return 'amber'
    if n[1]>.7: return 'armor'
    return 'armor2'
def wall_mat(n,p):
    if n[1]>.92: return 'armor'
    if n[0]>.3 and n[1]>.2: return 'team'
    if n[0]<-.5: return 'armor'
    return 'armor2'
def feather(z0,z1,h0,h1):
    S=lambda z,h:[(122.5,9,z),(137,9,z),(137,13,z),(126.5,h,z),(124.6,h,z),(122.5,h-3,z)]
    L=z1-z0; P=[(0,h0+1.5),(.07,h0+4),(.2,h0+2.6),(.55,(h0+h1)/2+1),(1,h1)]
    return loft([S(z0+f*L,h) for f,h in P],wall_mat)
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    for s in(1,-1):
        M=(lambda p:base.add(p)) if s>0 else (lambda p:base.add(p.mirror()))
        plan=[(XI,-100),(134,-100),(137,-95),(137,58),(129,84),(114,101),(103,97),(XI,86)]
        M(stack(ccw(plan),[(-3,1.5),(WL,0),(8.2,0),(9,.8)],hull_mat,'y'))
        for zc,H in((-76,40),(-36,36.5),(4,33),(42,29.5)):
            f=blade([(122.6,8.6),(123.4,16),(126,H*.62),(131.5,H*.88),(135.6,H)],[16.5,16,12.5,6.5,1],[3.6,3.2,2.6,2,1.2],'team','team','armor',.6)
            M(f.xf(Y(90)).xf(rot('x',-14),(0,0,zc)))
            M(block(124,136,8.5,12,zc-12,zc+12,lambda n,p:'grille' if n[0]>.5 else 'armor2',.8))
        M(blade([(64,9),(80,15),(93,18),(101,16),(106,11)],[8.5,8.5,6.5,3.6,1],[5.5,4.4,3.2,2.2,1.4],'team','armor2','amber',.6).xf(t=(119,0,-4.5)))
        M(block(118.5,119.5,15,16.4,83.5,93.5,'glow',.2,'z'))
        # quay: light line at the water edge, chevrons to the front, bollards
        M(block(XI-.3,XI+.9,7.4,8.6,-96,84,'glow',.25,'z'))
        for z in(-55,-20,15,50):
            M(plate([(100,z-7.5),(100,z-3.5),(109.5,z+5),(109.5,z+1)],8.8,9.35,'team',.2)); M(plate([(109.5,z+1),(109.5,z+5),(119,z-3.5),(119,z-7.5)],8.8,9.35,'team',.2))
        for z in(-85,-40,-5,30,65):
            M(lathe([(9,1.3),(10.6,1.3),(11,1.8),(11.6,1.8)],['dark','metal','dark'],n=8).xf(t=(99.5,0,z)))
        # control house at the back
        M(tower([(102,-99),(121,-99),(121,-86),(110,-79),(102,-84)],9,22,(1.6,0,0),top='armor',side='armor',band=(15,18)))
        M(slabon([(105,22,-96),(117.5,22,-96),(117.5,22,-88),(109,22,-83),(105,22,-86)],.8,.5,'team','armor2'))
        # piles under water
        for x in(104,128):
            for z in(-90,-45,0,45,80): M(lathe([(-56,3.2),(-2,3.2),(1,3.8)],['dark','armor2'],n=8,caps=(True,False)).xf(t=(x,0,z)))
    # nano cranes: tower on the outer wall root, boom leans in over the quay
    idx={(-1,0):1,(1,0):2,(-1,-74.6):3,(-1,74.6):4,(1,-74.6):5,(1,74.6):6}
    for (s,z),i in idx.items():
        c=base.child('crane%d'%i,(s*118,9,z))
        P=[lathe([(0,4.4),(1.4,4.4),(1.8,3.8)],['amber','armor2'],n=12,caps=(False,True)),
           block(-2.4,2.4,1.5,20,-2.4,2.4,lambda n,p:'armor' if abs(n[2])>.5 else 'armor2',.6,'y'),
           beam((1.6,17.5,0),(-15.5,23.5,0),4.2,3.4,lambda n,p:'team' if n[1]>.5 else 'armor2'),
           block(-19.5,-14,20.8,26.4,-2.6,2.6,lambda n,p:'team' if n[1]>.5 else 'armor2',.7,'x'),
           lathe([(-19.5,1.3),(-20.5,1.)],['glow'],'x',8,(False,True)),
           block(-.8,4.6,17,21.4,-2,2,'dark',.5,'x')]
        for p in P: c.add(p if s>0 else p.mirror())
        c.child('nanopoint%d'%i,(-s*20.8,23.6,0))
    base.child('pad',(0,4,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedseaplant',radius=165.9,height=42.,mid=(-.3,0,-.1),scale=SC,dirt_top=0,palette=FED)
