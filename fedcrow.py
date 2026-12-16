"""Crow, Federation tier 1 assault bomber. Heavy beaked body on a broad straight wing that ends in four splayed finger
feathers, jet pods slung under the wing, a bomb-bay module at the tail between the twin tail jets, with an orange laser
ball turret on its end guarding the rear. Designed in elmos (fedair.finish scales)."""
from fedair import *
SC=.36
def build():
    base=Piece('base',(0,0,0)); D=[]
    def hm(n,c):
        if n[1]<-.4: return 'armor2'
        if c[2]>13.0: return 'armor2'
        return 'armor' if n[1]>.5 else 'armor2'
    # ---- heavy body with a thick beak
    base.add(loft([sec(17.4,(0.2,3.7),(0.3,3.1),(0.2,2.6)),sec(13.4,(1.4,5.1),(2.3,3.6),(1.5,1.5)),sec(8,(2.0,6.6),(3.3,4.0),(2.3,0.6)),
                   sec(-2,(2.2,6.8),(3.6,4.0),(2.6,0.4)),sec(-9.4,(1.6,5.0),(3.0,3.0),(2.5,0.3))],hm))
    base.add(loft([sec(12.6,(0.3,4.9),(1.2,4.55)),sec(9.6,(1.1,6.75),(1.75,6.0)),sec(6.2,(1.05,7.05),(1.8,6.5)),sec(4.6,(0.4,6.9),(1.4,6.7))],
                  lambda n,c:'metal' if n[1]>-.3 else 'dark'))                                       # canopy
    base.both(block(1.5,2.1,3.3,3.75,12.4,14.2,'glowO',.15,'z').xf(rot('y',-16),(0.3,0,0)))           # eyes
    base.add(slabon([(-1.5,6.8,-1.0),(1.5,6.8,-1.0),(1.3,6.35,-6.6),(-1.3,6.35,-6.6)],.25,.12,'team','armor2'))   # spine plate
    # ---- bomb-bay module at the tail, doors underneath
    base.add(loft([sec(-8.6,(1.9,2.6),(2.5,1.6),(2.2,0.2)),sec(-14.2,(1.8,2.0),(2.3,1.3),(2.0,0.2)),sec(-15.6,(1.3,1.8),(1.7,1.2),(1.4,0.4))],
                  lambda n,c:'armor2' if n[1]<-.4 else('armor' if n[1]>.5 else 'armor2')))
    base.both(plate([(0.15,-9.4),(1.95,-9.4),(1.85,-14.0),(0.15,-14.0)],0.13,.26,'armor2',.08))       # bay doors
    base.add(lathe([(1.9,1.45),(2.15,1.45),(2.15,1.05)],['amber','amber'],'y',16,(False,False)).xf(t=(0,0,-15.3)))
    # ---- broad wing, feathered trailing edge
    Y=3.0
    W=[(2.8,11.2),(10,9.6),(16.4,6.0),(16.4,-4.0),(14.5,-4.6),(13.3,-6.4),(12,-5.2),(10.8,-7.0),(9.5,-5.8),(8.3,-7.5),(7,-6.2),(5.6,-7.8),(2.8,-7.4)]
    base.both(plate(W,Y,1.0,topbot('team'),.4))
    base.both(slabon([(3.4,Y+.5,10.6),(10.0,Y+.5,9.1),(10.4,Y+.5,7.0),(3.4,Y+.5,8.4)],.15,.08,'armor','armor2'))
    base.both(slabon([(11.0,Y+.5,8.4),(15.8,Y+.5,5.7),(15.8,Y+.5,3.2),(11.0,Y+.5,5.6)],.15,.08,'armor','armor2'))
    # four splayed finger feathers, drooping
    tips=[(20.0,6.6),(21.4,2.9),(21.3,-0.9),(19.9,-4.6)]; roots=[4.4,1.6,-1.0,-3.4]
    for (tx,tz),zc in zip(tips,roots):
        f=plate([(15.4,zc+1.25),(tx-.8,tz+.95),(tx,tz+.42),(tx,tz-.4),(tx-1.0,tz-.85),(15.4,zc-1.25)],Y,.6,topbot('armor'),.2)
        base.both(tilt(f,-7,(16.2,Y,0)))
    dr=lambda x:Y-(x-16.2)*np.tan(np.radians(7))
    # ---- jet pods under the wing, canard blades on their noses
    base.add(nacelle(3.6,12.8,1.35,'armor2'),[(9.0,1.6,0),(-9.0,1.6,0)])
    base.both(plate([(9.9,12.3),(12.9,11.9),(12.9,11.2),(9.9,10.0)],1.6,.35,topbot('armor'),.12))
    # ---- tail jets
    base.add(nacelle(-17.6,-5.5,1.45,'armor2',inlet=False),[(7.6,2.9,0),(-7.6,2.9,0)])
    fin=stack(ccw([(-15.8,4.2),(-11.0,4.2),(-14.6,7.6),(-16.6,7.8)]),[(-.25,.08),(-.08,0),(.08,0),(.25,.08)],lambda n,c:'armor2' if abs(n[0])<.5 else 'team','x')
    base.add(tilt(fin,-12,(0,4.2,0)).xf(t=(7.6,0,0))); base.add(tilt(fin,-12,(0,4.2,0)).mirror().xf(t=(-7.6,0,0)))
    # ---- tail turret: ball, laser looking forward at rest (script turns it to the rear)
    T=base.child('turretball1',(0,2.9,-15.3))
    T.add(lathe([(-1.85,0),(-1.6,.92),(-.92,1.6),(0,1.85),(.92,1.6),(1.6,.92),(1.85,0)],['dark','armor2','armor2','team','armor2','metal'],'y',14))
    B=T.child('laserbarrel1',(0,0,0))
    B.add(block(-1.05,1.05,-.45,1.25,-0.6,2.2,topbot('armor','armor2'),.3))
    B.add(lathe([(2.0,.55),(3.6,.5),(3.6,.62),(4.6,.62),(4.6,.45),(5.4,.4),(5.25,.25)],['metal','metal','glowO','metal','dark','glowO'],'z',8,(False,True)).xf(t=(0,.3,0)))
    B.child('laserfirepoint1',(0,.3,5.0))
    for nm,x,y,z in(('bombbay',0,-1.1,-15.4),('engine1',9.0,1.6,3.4),('engine2',-9.0,1.6,3.4),('engine3',7.6,2.9,-17.85),('engine4',-7.6,2.9,-17.85),
                    ('canardlf',12.9,1.6,11.5),('canardrf',-12.9,1.6,11.5),('wingtiplr',21.4,dr(21.4),2.7),('wingtiprr',-21.4,dr(21.4),2.7)):
        base.child(nm,(x,y,z))
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    d('hazard','base',(0,0.0,-11.7),(0,-1,0),(0,0,1),3.8,4.6,False)
    finish(base,SC,D)
    return dict(root=base,decals=D,name='fedcrow',radius=20.,height=7.8,mid=(0,2.7,0),scale=SC,dirt_top=0,palette=FED)
