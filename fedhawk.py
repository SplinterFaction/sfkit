"""Hawk, Federation tier 2 strike interceptor. A stooping raptor: M-shaped wing (inner wing swept forward to the wrist
jets, outer wing raked back and bent up), hooked beak over a purple missile pod on a chin ball, notched tail fan between
two tall raked fins on the tail jets. Designed in elmos (fedair.finish scales)."""
from fedair import *
SC=.5
def build():
    base=Piece('base',(0,0,0)); D=[]
    def hm(n,c):
        if n[1]<-.4: return 'armor2'
        if c[2]>15.5: return 'armor2'
        return 'armor' if n[1]>.5 else 'armor2'
    # ---- body, hooked beak above the chin turret
    base.add(loft([sec(21.0,(0.3,6.6),(0.4,6.1),(0.3,5.7)),sec(16,(2.0,8.6),(3.2,6.6),(2.0,5.2)),sec(8,(3.0,10.2),(4.6,6.6),(3.2,2.6)),
                   sec(-2,(3.2,10.0),(5.0,6.6),(3.4,2.2)),sec(-11,(2.4,9.0),(4.4,7.0),(3.0,3.6)),sec(-16,(1.2,8.2),(2.4,7.4),(1.6,5.6))],hm))
    base.add(loft([sec(14.8,(0.4,8.8),(1.6,8.0)),sec(10.6,(1.4,10.9),(2.2,10.0)),sec(5.6,(1.3,11.0),(2.3,10.3)),sec(3.8,(0.4,10.6),(1.6,10.4))],
                  lambda n,c:'metal' if n[1]>-.3 else 'dark'))                                        # canopy
    base.both(block(1.9,2.6,6.4,6.9,15.2,17.6,'glowP',.15,'z').xf(rot('y',-18),(0.6,0,0)))            # eyes
    base.add(slabon([(-2.2,10.05,2.6),(2.2,10.05,2.6),(1.9,9.4,-9.4),(-1.9,9.4,-9.4)],.3,.15,'team','armor2'))   # spine
    base.add(loft([sec(15.2,(1.6,5.4),(2.0,3.8),(1.2,2.6)),sec(11,(2.6,4.6),(3.0,3.0),(2.0,1.8)),sec(6,(2.6,4.0),(2.8,3.0),(2.0,2.2))],
                  topbot('armor2','armor2')))                                                      # chin housing
    # ---- M wing: inner wing swept forward to the wrist, outer wing raked back and bent up
    Y=3.0; t=1.2
    inner=[(4.4,8.6),(16.2,16.2),(16.2,-1.0),(14.4,-2.2),(13.2,-0.6),(11.6,-2.6),(10.2,-1.0),(8.6,-3.2),(7.0,-1.8),(4.4,-4.0)]
    outer=[(15.4,16.0),(17.8,14.6),(31.8,-10.2),(31.4,-12.0),(28.6,-9.6),(27.2,-6.8),(25.9,-8.6),(24.5,-5.7),(23.1,-7.4),(21.7,-4.5),(20.2,-5.9),(18.6,-3.0),(15.4,-1.6)]
    base.both(plate(inner,Y,t,topbot('team'),.45))
    UP=16.; piv=(15.8,Y,0)
    base.both(tilt(plate(outer,Y,t*.85,topbot('armor'),.4),UP,piv))
    base.both(tilt(slabon([(18.6,Y+.51,12.8),(19.8,Y+.51,12.4),(29.4,Y+.51,-8.0),(28.6,Y+.51,-8.4)],.2,.1,'team','armor2'),UP,piv))
    base.both(tilt(slabon([(17.2,Y+.51,3.0),(21.0,Y+.51,1.4),(21.6,Y+.51,-2.6),(17.2,Y+.51,-0.6)],.2,.1,'armor2'),UP,piv))
    up=lambda x:Y+(x-15.8)*np.tan(np.radians(UP))
    # wrist jets on top of the wing, canard blades on their noses
    base.add(nacelle(1.3,15.4,1.7,'armor2'),[(14.8,4.7,0),(-14.8,4.7,0)])
    base.both(plate([(16.0,15.8),(20.6,14.6),(20.6,13.8),(16.0,12.8)],4.7,.45,topbot('armor'),.15))
    # ---- tail jets, tall raked fins, notched tail fan
    base.add(nacelle(-15.0,-4.0,1.9,'armor2'),[(7.7,7.9,0),(-7.7,7.9,0)])
    base.add(plate([(3.4,-6.0),(9.8,-12.2),(9.0,-18.4),(4.2,-15.2),(0,-17.6),(-4.2,-15.2),(-9.0,-18.4),(-9.8,-12.2),(-3.4,-6.0)],7.2,.6,topbot('team'),.25))
    fin=stack(ccw([(-15.4,9.3),(-6.6,9.3),(-13.6,23.0),(-16.6,23.3)]),[(-.35,.1),(-.12,0),(.12,0),(.35,.1)],lambda n,c:'armor2' if abs(n[0])<.5 else 'team','x')
    fin=fin+slabon([(.36,10.6,-13.4),(.36,10.6,-8.6),(.36,19.6,-13.4),(.36,20.4,-15.0)],.12,.06,'armor','armor2')
    base.add(tilt(fin,-10,(0,9.3,0)).xf(t=(7.7,0,0))); base.add(tilt(fin,-10,(0,9.3,0)).mirror().xf(t=(-7.7,0,0)))
    # ---- chin ball and missile pod
    T=base.child('turretball1',(0,2.8,17.6))
    T.add(lathe([(-2.5,0),(-2.2,1.25),(-1.25,2.2),(0,2.5),(1.25,2.2),(2.2,1.25),(2.5,0)],['dark','armor2','armor2','armor2','armor2','metal'],'y',14))
    B=T.child('laserbarrel1',(0,0,0))
    B.add(stack([(-1.5,-.8),(1.5,-.8),(1.5,1.2),(.9,1.75),(-.9,1.75),(-1.5,1.2)],[(0.8,.2),(1.3,0),(5.6,0),(6.4,.3)],topbot('team','armor2'),'z'))
    tube=lathe([(6.6,.38),(6.0,.38),(6.0,.28),(6.75,.2),(7.0,0)],['dark','dark','glowP','glowP'],'z',8,(False,False))
    B.add(tube,[(.68,.12,0),(-.68,.12,0),(.68,1.0,0),(-.68,1.0,0)])
    B.add(box(-1.2,1.2,-.6,1.5,6.1,6.45,'dark'))
    B.child('laserfirepoint1',(0,.1,6.8))
    for nm,x,y,z in(('engine1',14.8,4.7,1.0),('engine2',-14.8,4.7,1.0),('engine3',7.7,7.9,-15.25),('engine4',-7.7,7.9,-15.25),
                    ('canardlf',20.5,4.7,14.2),('canardrf',-20.5,4.7,14.2),('wingtiplr',31.6,up(31.6),-11.1),('wingtiprr',-31.6,up(31.6),-11.1)):
        base.child(nm,(x,y,z))
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    d('text','base',(9.4,Y+.6,4.6),(0,1,0),(0,0,1),4.4,3.2,False,text='21')
    d('vent','base',(0,8.25,-13.0),(0,.99,-.16),(1,0,0),2.6,3.2,False)
    finish(base,SC,D)
    return dict(root=base,decals=D,name='fedhawk',radius=28.,height=23.3,mid=(0,10.,0),scale=SC,dirt_top=0,palette=FED)
