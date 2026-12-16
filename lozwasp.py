"""Wasp, Loz Alliance tier 1 interceptor. Tree as the original lozwasp.s3o.
Long and mean: an armoured head with mandibles over a red chin laser ball, a short thorax carrying forward-raked forewings and
straight hindwings with a jet pod in the notch between them, a pinched waist, then a big team-striped abdomen with a violet
railgun ball on its back, two jets either side, and a stinger running out behind."""
from lzair import *
K=.3
TREE=[('base',None,(0,4.6,0)),
      ('engine1','base',(11.1,3.8,5.0)),('engine2','base',(-11.1,3.8,5.0)),('engine3','base',(5.0,4.0,-16.4)),('engine4','base',(-5.0,4.0,-16.4)),
      ('turretball1','base',(0,3.9,11.7)),('laserbarrel1','turretball1',(0,3.9,11.7)),('laserfirepoint1','laserbarrel1',(0,4.05,17.9)),
      ('turretball2','base',(0,9.1,-8.4)),('railgunbarrel2','turretball2',(0,9.1,-8.4)),('railgunfirepoint2','railgunbarrel2',(0,9.1,-3.4)),
      ('canardlf','base',(16.0,3.9,8.8)),('wingtipl','canardlf',(16.6,3.9,-0.7)),
      ('canardrf','base',(-16.0,3.9,8.8)),('wingtipr','canardrf',(-16.6,3.9,-0.6))]
def build():
    A=Air(K,TREE); b='base'
    # ---------------- head: wedge with a brow ridge, compound eyes on the cheeks, mandibles forward
    A.add(b,A.body([(15.6,1.0,5.8,7.0),(14.6,2.4,5.4,8.2),(11.8,3.4,5.3,9.0),(8.8,2.9,5.6,8.6)],SIDE))
    A.add(b,A.eye((2.2,7.2,12.4),2.1,mat=['armor2','team','team','glow','glow'],n=10,sq=.9,yaw=30,pitch=10),both=True)
    A.add(b,A.beam((1.4,6.1,14.6),(2.6,6.0,17.2),.9,.7,'armor2',taper=.7)+A.beam((2.6,6.0,17.2),(1.0,5.9,18.9),.7,.5,'dark',taper=.4),both=True)   # mandibles
    A.add(b,A.blk(-3.2,3.2,5.0,6.0,9.0,14.4,'dark',.3))                                                              # chin mount
    # ---------------- thorax: wide armoured box the wings plug into
    A.add(b,A.body([(9.2,2.4,4.4,8.2,.5),(7.4,4.2,3.4,9.4,.5),(1.0,4.2,3.4,9.2,.5),(-1.6,2.6,4.2,8.0,.5)],TOP))
    A.add(b,A.slab([(-1.6,9.3,6.8),(1.6,9.3,6.8),(1.6,9.2,1.6),(-1.6,9.2,1.6)],.5,.25,'armor2'))
    # waist: a thin dark stalk
    A.add(b,A.lathe([(-1.2,1.5),(-4.4,1.1)],['dark'],'z',10,(False,False),at=(0,5.8,0)))
    # ---------------- abdomen: three fat segments, team bands on top, then the stinger
    segs=[(-3.6,2.8,3.6,7.6),(-7.4,4.2,2.5,8.0),(-11.0,4.0,2.7,7.6),(-14.2,3.0,3.3,7.0),(-17.0,1.8,4.0,6.2)]
    for k,((z0,w0,b0,t0),(z1,w1,b1,t1)) in enumerate(zip(segs,segs[1:])):
        m=z0+(z1-z0)*.8
        A.add(b,A.body([(z0-.1,w0*.8,b0+.4,t0-.4),(z0-.5,w0,b0,t0),(m,w1*1.03,b1,t1),(z1+.05,w1*.85,b1+.3,t1-.4)],TOP if k<3 else SIDE))
    A.add(b,A.lathe([(-16.8,1.1),(-18.6,.75),(-21.0,.1)],['armor2','dark'],'z',8,at=(0,5.1,0),smooth=False))
    # ---------------- forewings: raked forward to the canard tips
    A.add(b,A.wing([(3.4,6.6,1.8,6.4,.6),(9.2,8.4,3.9,4.9,.46)],TOP,(True,False))+A.wing([(9.2,8.4,3.9,4.9,.46),(14,9.9,6.4,4.1,.32),(16.6,9.6,8.1,3.9,.18)],SIDE,(False,True)),both=True)
    A.add(b,A.beam((3.8,7.0,6.2),(15.8,4.15,9.4),.5,.38,'armor2'),both=True)
    # hindwings: straight out to the rear tips
    A.add(b,A.wing([(3.4,.6,-2.6,6.0,.5),(9.2,.6,-2.6,4.8,.42)],TOP,(True,False))+A.wing([(9.2,.6,-2.6,4.8,.42),(14.4,.4,-1.9,4.1,.3),(17.0,-.2,-1.2,3.9,.18)],SIDE,(False,True)),both=True)
    # jet pods in the notch between the wing pairs
    A.add(b,A.nozzle((11.1,3.8,5.1),1.35,6.2),both=True)
    # rear jets hugging the abdomen
    A.add(b,A.nozzle((5.0,4.0,-16.3),1.25,7.0)+A.beam((4.6,4.4,-12.0),(3.0,5.0,-11.0),.8,1.2,'armor2'),both=True)
    # ---------------- chin laser: ball with a long red-tipped barrel
    t1='turretball1'; A.add(t1,A.ball((0,3.9,11.7),2.3))
    lb='laserbarrel1'
    A.add(lb,A.lathe([(13.4,.75),(16.2,.6),(16.2,.8),(17.6,.75),(17.6,.45),(17.4,0)],['metal','metal','dark','dark','glowR'],'z',8,(True,True),at=(0,4.05,0)))
    A.add(lb,A.blk(-.9,.9,3.0,3.6,13.0,15.4,'armor2',.15))
    # ---------------- back railgun: ball with twin rails and a violet core
    t2='turretball2'; A.add(t2,A.ball((0,9.1,-8.4),1.8))
    rb='railgunbarrel2'
    A.add(rb,A.blk(.45,1.15,8.4,9.8,-7.0,-3.0,'metal',.15),both=True)
    A.add(rb,A.blk(-.45,.45,8.75,9.45,-6.8,-3.3,'glowP',.12))
    A.add(rb,A.blk(-1.35,1.35,8.25,10.0,-7.4,-6.0,'armor2',.2)+A.blk(-1.35,1.35,8.3,9.9,-4.6,-4.0,'armor2',.15))
    return A.out('lozwasp',18.,11.,(0,2.5,0))
