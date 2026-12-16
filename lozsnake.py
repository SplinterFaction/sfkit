"""Snake, Loz corvette: a sea serpent. Wedge viper head with torpedo tubes for fangs, a back of overlapping armour scales
that shrink towards the tail, three pairs of swept fins and a dorsal crest."""
from shipkit import *
SC=.36; WL=1.2

def arch(w,yb,yt):
    """cross section of a scale: flat bottom, sloped flanks, rounded crown (x,y)"""
    h=yt-yb
    return [(-w,yb),(w,yb),(w,yb+h*.35),(w*.78,yb+h*.75),(w*.36,yt-.25),(0,yt+.25),(-w*.36,yt-.25),(-w*.78,yb+h*.75),(-w,yb+h*.35)]

def scale_seg(z0,z1,w,yb,yt,top,tuck=1.3,chev=4.2):
    """one armour scale from z0 (rear, full) to z1 (front, tucked in so it slides under the scale ahead); chevron swept back at the spine"""
    L=z1-z0; a=np.array(arch(w,yb,yt))
    R=[]
    for z,i in((z0,.35),(z0+.4,0),(z1-L*.35,0),(z1,tuck)):
        q=inset(a,i) if i else a
        R.append([(x,y,z-chev*max(0,1-abs(x)/w)) for x,y in q])
    return loft(R,lambda n,p:'dark' if n[1]<-.5 else(m_(top,n,p) if n[1]>.55 else('armor' if n[1]>.2 else 'armor2')))

def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    # core hull, low and narrow: the scales and the head make the shape
    base.add(hull([(-24.2,2.,1.7,.9,4.,1.4),(-19,4.,3.6,2.2,4.6,.4),(-8,5.4,4.9,3.2,5.2,0),(6,5.6,5.,3.2,5.4,0),(11,4.4,3.9,2.4,5.4,0),
                   (17,5.,4.3,2.6,5.2,.2),(23.6,1.2,.6,.3,4.6,1.3)],WL,deck='armor2',side='armor2',boot='armor2'))
    # head: a flat viper wedge, wide behind the eyes, sharp snout
    def hs(z,w,yb,yt): return [(x,y,z) for x,y in [(-w*.6,yb),(w*.6,yb),(w,yb+(yt-yb)*.4),(w*.72,yt-.5),(w*.25,yt),(-w*.25,yt),(-w*.72,yt-.5),(-w,yb+(yt-yb)*.4)]]
    H=[hs(10.,4.2,3.6,7.),hs(12.8,8.2,3.4,8.2),hs(16.6,7.6,3.,8.4),hs(20.6,4.6,2.4,7.6),hs(25.,.7,2.2,5.6)]
    base.add(loft(H,lambda n,p:'dark' if n[1]<-.4 else('team' if n[1]>.5 else 'armor')))
    # brow plates over the eyes, eyes, crest
    base.both(slabon([(1.8,8.4,13.),(5.9,8.05,13.4),(4.4,8.15,17.4),(1.6,8.4,16.8)],.5,.25,'armor','armor2'))
    base.both(slabon([(6.6,7.3,13.4),(7.6,6.4,13.4),(7.,6.3,16.4),(6.2,7.5,16.8)],.18,.08,'glowR','dark'))
    base.both(slabon([(1.,7.6,22.6),(2.2,7.2,22.6),(1.6,6.7,24.),(.6,6.9,24.)],.25,.1,'dark'))
    base.both(beam((7.65,5.05,12.6),(2.95,3.75,22.2),.4,.5,'dark'))
    # torpedo tubes: fangs under the head, mouths forward
    tube=lathe([(6.,1.25),(19.,1.25),(19.,1.45),(21.2,1.45),(21.2,.95),(20.,.8)],['armor2','dark','dark','metal','glowO'],'z',10,(True,True))
    base.add(tube,[(5.,2.7,0),(-5.,2.7,0)])
    for z in(9.,13.5): base.add(lathe([(z,1.55),(z+1.2,1.55)],['metal'],'z',10),[(5.,2.7,0),(-5.,2.7,0)])
    # scales: overlapping from head to tail, team every other one
    for z0,z1,w,yt,m in((6.,12.4,4.6,8.,'armor'),(0.,8.,6.,8.9,'team'),(-6.6,1.8,6.2,8.9,'armor'),(-13.,-4.6,5.2,8.3,'team'),
                        (-19.,-10.8,3.9,7.4,'armor'),(-24.4,-16.6,2.5,6.4,'team')):
        base.add(scale_seg(z0,z1,w,4.3,yt,m))
        # dorsal crest: one swept blade per scale
        b=z0-3.6; base.add(stack([(b,yt-.3),(b+4.,yt-.3),(b+1.2,yt+1.4),(b-.4,yt+1.5)],[(-.35,0),(.35,0)],lambda n,p:'dark','x'))
    # three pairs of swept fins
    for zf,tip,ln in((7.,14.5,7.),(-3.,13.8,6.6),(-13.,12.,5.6)):
        fin=[(4.6,zf),(6.2,zf+.6),(tip,zf-ln-2.4),(tip-.6,zf-ln-3.4),(4.6,zf-ln)]
        base.both(plate(fin,3.4,4.3,'armor2',.35,side='armor2'))
        base.both(plate([(6.2,zf-.6),(tip-1.2,zf-ln-2.),(tip-1.9,zf-ln-1.8),(6.,zf-2.1)],4.3,4.55,'team',.12))
    # stern: tail nozzle
    base.add(waterjet(0,2.8,-26.2,1.7,2.4))
    base.child('flare1',(0,-.8,0)); base.child('wake',(0,-4,-22))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozsnake',radius=26.041715621948242,height=11.,mid=(0,0,0),scale=SC,dirt_top=0)
