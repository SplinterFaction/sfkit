"""Gnat, Loz Alliance tier 1 air scout (unarmed). Replaces the shared airscout on the Loz side; same tree.
A tiny sensor drone: a head that is mostly two faceted compound eyes, long feelers, a short thorax and a slim segmented tail,
two pairs of slim wings (short forward-raked front pair, long swept rear pair) with a jet pod on each."""
from lzair import *
K=.3
TREE=[('base',None,(0,0,0)),
      ('engine1','base',(9.9,1.8,1.5)),('engine2','base',(-9.9,1.8,1.5)),('engine3','base',(6.2,3.0,-10.2)),('engine4','base',(-6.2,3.0,-10.2)),
      ('canardlf','base',(14.0,1.8,4.8)),('canardrf','base',(-14.0,1.8,4.8)),('wingtiplr','base',(16.0,3.0,-9.0)),('wingtiprr','base',(-16.0,3.0,-9.0))]
def build():
    A=Air(K,TREE); b='base'
    # ---------------- hull: head, thorax, tail as separate segments with dark necks between
    A.add(b,A.body([(11.2,1.4,3.3,5.4),(10.2,2.6,2.4,6.6),(7.6,3.3,2.0,7.4),(5.4,2.7,2.4,6.8)],SIDE))                 # head
    A.add(b,A.body([(5.8,1.8,2.8,6.0),(-1.6,1.8,2.8,6.0)],'dark',(False,False)))                                       # neck
    A.add(b,A.body([(4.6,3.0,1.6,6.9,.4),(2.6,4.0,1.0,7.9,.4),(-1.4,4.0,1.0,7.7,.4),(-3.6,2.8,1.8,6.6,.4)],TOP))         # thorax
    segs=[(-3.0,2.5,2.4,6.2),(-5.8,2.1,2.6,6.0),(-8.4,1.6,2.9,5.6),(-10.6,1.0,3.3,5.0)]
    for (z0,w0,b0,t0),(z1,w1,b1,t1) in zip(segs,segs[1:]):                                                             # segmented tail
        m=z0+(z1-z0)*.85
        A.add(b,A.body([(z0-.15,w0*.82,b0+.3,t0-.35),(z0-.6,w0,b0,t0),(m,w1*1.04,b1,t1),(z1+.05,w1*.82,b1+.3,t1-.35)],SIDE))
    A.add(b,A.lathe([(-10.5,.7),(-12.4,.18)],['armor2'],'z',6,at=(0,4.1,0)))                                          # sting
    # compound eyes: two big faceted domes on the head sides plus a small sensor eye on the brow
    A.add(b,A.eye((1.6,4.7,9.4),2.7,mat=['armor2','team','team','glow','glow'],n=10,sq=.9,yaw=35,pitch=10),both=True)
    A.add(b,A.lathe([(10.4,.8),(11.0,.6),(11.3,0)],['glowR','glowR'],'z',8,(False,False),at=(0,5.6,0),smooth=False))
    # feelers: long and swept forward-out from the brow
    A.add(b,A.beam((.9,6.6,8.6),(3.2,7.8,12.4),.34,.34,'armor2')+A.beam((3.2,7.8,12.4),(5.6,6.2,16.2),.3,.3,'armor2',taper=.5),both=True)
    # ---------------- front wings: short, raked forward, a jet pod under each
    A.add(b,A.wing([(3.2,6.4,2.4,4.6,.55),(8.2,6.6,3.4,3.3,.48)],TOP,(True,False))+A.wing([(8.2,6.6,3.4,3.3,.48),(12.2,6.8,4.0,2.3,.34),(14.2,6.1,4.5,1.9,.24),(15.3,5.2,4.7,1.8,.14)],SIDE,(False,True)),both=True)
    A.add(b,A.beam((3.6,4.95,6.1),(13.4,2.25,5.9),.45,.35,'armor2'),both=True)                                          # leading spar
    A.add(b,A.nozzle((9.9,1.8,1.6),1.15,5.8),both=True)
    # ---------------- rear wings: long, swept back to the trailing tips
    A.add(b,A.wing([(3.6,1.2,-3.6,5.2,.55),(9.6,-2.6,-6.7,4.3,.45)],TOP,(True,False))+A.wing([(9.6,-2.6,-6.7,4.3,.45),(14,-6.2,-8.7,3.4,.32),(16.3,-8.2,-9.7,3.0,.2)],SIDE,(False,True)),both=True)
    A.add(b,A.beam((3.8,5.65,.8),(15.4,3.3,-8.4),.5,.38,'armor2'),both=True)
    A.add(b,A.nozzle((6.2,3.0,-10.1),1.0,5.6)+A.beam((6.2,3.6,-6.6),(5.4,4.9,-4.2),.6,1.0,'armor2'),both=True)
    # belly: dark keel with a sensor blister
    A.add(b,A.lathe([(-1.5,0),(-1.2,1.1),(1.6,1.4),(3.6,.9),(4.2,0)],['dark','armor2','dark','dark'],'z',10,at=(0,1.6,0)))
    return A.out('lozgnat',18.8,8.,(0,3.1,0))
