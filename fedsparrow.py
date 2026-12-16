"""Sparrow, Federation tier 1 interceptor. Twin-boom dart: a short beaked pod in the middle, two gun booms with blue gatlings
on ball mounts up front and jets at the back, swept knife wings outboard with forward-swept canard blades, a notched sparrow tail.
Designed in elmos (fedair.finish scales)."""
from fedair import *
SC=.33
def build():
    base=Piece('base',(0,0,0)); D=[]
    def hm(n,c):
        if n[1]<-.4: return 'armor2'
        if c[2]>8.6: return 'armor2'
        return 'armor' if n[1]>.3 else 'armor2'
    # ---- central pod
    base.add(loft([sec(11.6,(0.15,2.6),(0.2,2.25),(0.15,1.9)),sec(8.2,(1.0,3.5),(1.6,2.5),(1.0,1.2)),sec(3,(1.5,4.5),(2.4,2.8),(1.6,0.8)),
                   sec(-3,(1.5,4.3),(2.4,2.8),(1.6,0.9)),sec(-7.6,(0.9,3.5),(1.5,2.7),(0.9,1.7))],hm))
    base.add(loft([sec(8.0,(0.25,3.45),(0.9,3.1)),sec(5,(0.75,4.75),(1.3,4.15)),sec(0.6,(0.7,4.95),(1.25,4.4)),sec(-1,(0.2,4.6),(0.8,4.4))],
                  lambda n,c:'metal' if n[1]>-.3 else 'dark'))                                       # canopy
    base.both(block(0.95,1.4,2.55,2.9,8.0,9.3,'glowB',.12,'z').xf(rot('y',-14),(0.2,0,0)))           # eyes
    # notched sparrow tail
    base.add(plate([(2.6,-4.6),(4.4,-12.0),(0,-9.2),(-4.4,-12.0),(-2.6,-4.6)],3.0,.5,topbot('team'),.2))
    # ---- inner wing to the booms
    base.both(plate([(1.8,8.6),(9.2,4.0),(9.2,-7.4),(1.8,-3.6)],2.0,.6,topbot('team'),.25))
    # ---- gun booms
    X=10.; Y=1.9
    boom=loft([sec(8.0,(0.75,Y+.75),(1.05,Y),(0.75,Y-.75)),sec(6.4,(1.1,Y+1.35),(1.6,Y),(1.0,Y-1.2)),sec(-4,(1.05,Y+1.5),(1.55,Y),(1.0,Y-1.2)),
               sec(-9.4,(0.9,Y+1.25),(1.3,Y),(0.9,Y-1.05))],topbot('armor','armor2'))
    base.add(boom,[(X,0,0),(-X,0,0)])
    base.add(lathe([(7.9,1.0),(8.15,1.0),(8.15,0.75)],['amber','amber'],'z',14,(False,False)),[(X,Y,0),(-X,Y,0)])
    base.add(eng_noz(1.2,1.6),[(X,Y,-10.9),(-X,Y,-10.9)])
    # canted fins on the boom tails
    fin=tilt(stack(ccw([(-9.2,2.6),(-5.0,2.6),(-8.6,6.4),(-10.4,6.6)]),[(-.22,.08),(-.08,0),(.08,0),(.22,.08)],lambda n,c:'armor2' if abs(n[0])<.5 else 'team','x'),-16,(0,2.6,0))
    base.add(fin.xf(t=(X+.9,0,0))); base.add(fin.mirror().xf(t=(-X-.9,0,0)))
    # ---- outer knife wings with feathered trailing edge
    OW=[(10.6,4.4),(12.4,3.6),(19.0,-9.2),(19.0,-11.0),(17.6,-10.4),(16.8,-8.4),(15.9,-9.9),(15.0,-7.9),(14.1,-9.4),(13.2,-7.6),(12.0,-9.0),(10.6,-8.4)]
    base.both(plate(OW,1.8,.6,topbot('armor'),.25))
    base.both(slabon([(11.4,2.1,2.4),(12.6,2.1,2.2),(17.6,2.1,-7.6),(16.9,2.1,-8.0)],.14,.07,'team','armor2'))
    base.add(nacelle(-4.6,2.4,0.85,'armor2'),[(12.6,0.85,0),(-12.6,0.85,0)])
    # forward-swept canard blades off the booms
    base.both(plate([(11.0,7.4),(16.5,5.6),(16.3,4.6),(11.0,3.8)],2.2,.4,topbot('armor'),.15))
    # ---- gun balls and gatlings
    ball=lathe([(-1.3,0),(-1.15,.6),(-.65,1.12),(0,1.3),(.65,1.12),(1.15,.6),(1.3,0)],['dark','armor2','armor2','armor2','armor2','metal'],'z',12)
    hub=lathe([(.9,.82),(1.9,.82),(2.1,.62),(4.0,.55),(4.15,.72),(4.5,.72),(4.6,.4)],['metal','metal','dark','metal','metal','dark'],'z',10,(True,True))
    brl=lathe([(1.6,.2),(4.9,.2),(5.15,.17)],['dark','glowB'],'z',6,(False,True))
    for i,s in((1,1),(2,-1)):
        T=base.child('turretball%d'%i,(s*X,Y,9.2)); T.add(ball)
        G=T.child('gatlingspins%d'%i,(0,0,0)); G.add(hub); G.add(brl,[(.42,0,0),(-.42,0,0),(0,.42,0),(0,-.42,0)])
        G.child('gatlingfirepoint%d'%i,(0,0,5.2))
    for nm,x,y,z in(('engine1',12.6,0.85,-4.8),('engine2',-12.6,0.85,-4.8),('engine3',X,Y,-11.1),('engine4',-X,Y,-11.1),
                    ('canardlf',16.4,2.2,5.1),('canardlr',-16.4,2.2,5.1),('wingtiplr',19.0,1.8,-10.8),('wingtiprr',-19.0,1.8,-10.8)):
        base.child(nm,(x,y,z))
    finish(base,SC,D)
    return dict(root=base,decals=D,name='fedsparrow',radius=19.,height=6.6,mid=(0,1.9,0),scale=SC,dirt_top=0,palette=FED)
