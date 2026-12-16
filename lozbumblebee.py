"""Bumblebee, Loz Alliance tier 1 assault bomber. Tree as the original lozbumblebee.s3o.
A fat flying barrel: round head with big eyes, a deep thorax under broad paddle forewings and small hindwings, then a huge
abdomen banded in team colour with the bomb bay doors on its belly. Jet pods under the forewings, two more on the abdomen flanks,
and the red tail laser on a ball hanging under the tip of the abdomen (rest pose forward, along the belly)."""
from lzair import *
K=.3
TP=(0,2.6,-15.8)                          # tail ball moved 1.5 back so the barrel clears the belly all round
TREE=[('base',None,(0,0,0)),('bombbay','base',(0,-2.1,-5.6)),
      ('engine1','base',(11.8,3.2,-4.5)),('engine2','base',(-11.8,3.2,-4.5)),('engine3','base',(6.7,3.4,-15.1)),('engine4','base',(-6.7,3.4,-15.1)),
      ('turretball1','base',TP),('laserbarrel1','turretball1',TP),('laserfirepoint1','laserbarrel1',(0,2.7,TP[2]+3.7)),
      ('wingtipl','base',(23.0,2.0,3.8)),('wingtipr','base',(-23.0,2.0,3.8))]
BAND=lambda n,c:'dark' if n[1]<-.45 else 'team'
RING=lambda n,c:'dark' if n[1]<-.45 else 'armor2'
def build():
    A=Air(K,TREE); b='base'
    # ---------------- head
    A.add(b,A.body([(15.4,2.0,4.6,7.4),(14.2,3.6,3.6,8.8),(11.6,4.0,3.4,9.4),(10.6,3.4,3.8,8.8)],SIDE))
    A.add(b,A.eye((2.4,6.6,12.8),2.8,mat=['armor2','team','team','glow','glow'],n=10,sq=.9,yaw=30,pitch=5),both=True)
    A.add(b,A.beam((1.4,9.0,12.6),(2.6,11.6,14.0),.42,.42,'armor2')+A.beam((2.6,11.6,14.0),(4.4,10.8,17.2),.38,.38,'armor2',taper=.6),both=True)   # feelers
    # ---------------- thorax: tall and round, a light dorsal shield
    A.add(b,A.body([(11.2,4.6,2.6,9.6,.5),(9.2,6.2,1.4,11.0,.55),(3.4,6.2,1.4,11.2,.55),(1.4,4.8,2.4,9.8,.5)],SIDE))
    A.add(b,A.slab([(-3.6,11.15,8.6),(3.6,11.15,8.6),(3.6,11.25,3.8),(-3.6,11.25,3.8)],.6,.3,'armor','armor2'))
    # ---------------- abdomen: alternating team bands and dark rings, rising to a stub over the tail ball
    S=[(1.4,4.8,1.4,9.6),(-1.4,6.8,.5,10.6),(-4.6,7.4,.3,11.0),(-7.8,7.1,.8,10.8),(-10.6,5.8,2.8,10.0),(-12.8,4.0,4.4,9.0),(-14.4,2.4,5.2,8.0)]
    for k,((z0,w0,b0,t0),(z1,w1,b1,t1)) in enumerate(zip(S,S[1:])):
        A.add(b,A.body([(z0-.05,w0*.94,b0+.2,t0-.2),(z0-.45,w0,b0,t0),(z1+.45,w1,b1,t1),(z1+.05,w1*.94,b1+.2,t1-.2)],BAND if k%2 else RING))
    A.add(b,A.lathe([(-14.3,1.4),(-15.4,.9),(-16.2,.2)],['armor2','dark'],'z',8,at=(0,6.6,0),smooth=False))      # sting stub
    A.add(b,A.beam((0,5.6,-13.6),(0,4.1,-15.6),1.2,1.0,'dark'))                                                   # tail ball hanger
    # bomb bay: dark recess with two doors and a rack rail along the belly
    A.add(b,A.blk(-3.8,3.8,.05,.45,-9.4,-1.6,'dark',.15))
    A.add(b,A.blk(.25,3.4,-.15,.15,-9.0,-2.0,'armor2',.12),both=True)
    A.add(b,A.blk(-3.9,-3.5,-.25,.2,-9.6,-1.4,'amber',.08)+A.blk(3.5,3.9,-.25,.2,-9.6,-1.4,'amber',.08))
    # ---------------- wings: broad paddles forward, small pair behind
    A.add(b,A.wing([(5.6,9.8,1.2,8.6,.75),(12,9.2,.2,6.2,.6)],TOP,(True,False))+
          A.wing([(12,9.2,.2,6.2,.6),(17.6,8.0,.4,4.1,.45),(21.4,6.4,1.4,2.7,.32),(23.3,4.6,2.9,2.0,.2)],SIDE,(False,True)),both=True)
    A.add(b,A.beam((5.8,8.7,8.9),(21.6,2.9,5.9),.7,.45,'armor2'),both=True)
    A.add(b,A.beam((7.0,8.0,4.6),(19.8,3.6,2.2),.45,.35,'armor2'),both=True)
    A.add(b,A.wing([(5.6,.6,-5.2,8.4,.6),(11,-1.4,-7.4,6.7,.48),(15,-3.8,-8.8,5.7,.34),(17.0,-5.6,-8.6,5.3,.2)],SIDE),both=True)
    # jet pods under the forewings and on the abdomen flanks
    A.add(b,A.nozzle((11.8,3.2,-4.4),1.7,9.0)+A.beam((11.8,4.4,-.6),(11.8,5.8,2.6),.7,1.6,'armor2'),both=True)
    A.add(b,A.nozzle((6.7,3.4,-15.0),1.3,6.4)+A.beam((6.4,4.2,-11.4),(4.6,5.2,-10.6),.8,1.4,'armor2'),both=True)
    # ---------------- tail laser
    t='turretball1'; A.add(t,A.ball(TP,1.55))
    lb='laserbarrel1'
    A.add(lb,A.lathe([(TP[2]+1.2,.6),(TP[2]+3.0,.5),(TP[2]+3.0,.65),(TP[2]+3.9,.6),(TP[2]+3.9,.35),(TP[2]+3.7,0)],['metal','metal','dark','dark','glowR'],'z',8,at=(0,2.7,0)))
    A.decal('hazard',b,(0,-.15,-5.5),(0,-1,0),(0,0,1),5,1.2,False)
    return A.out('lozbumblebee',20.,11.8,(0,3.4,0))
