"""Falcon, Federation tier 3 strategic nuclear bomber, the pride of the faction. A stooping peregrine in tandem: long needle
beak, big swept fore-wings, broad pointed main wings with stepped feathers and buried root jets, a long tail with a notched
fan over two tail jets and a canted V tail. One great nuke bay in the belly under the wing roots.
Designed in elmos (fedair.finish scales). Note: engine2-4 are children of engine1, as in the original."""
from fedair import *
SC=.8
def build():
    base=Piece('base',(0,0,0)); D=[]
    def hm(n,c):
        if n[1]<-.45: return 'armor2'
        if c[2]>39: return 'armor2'
        return 'armor' if n[1]>.15 else 'armor2'
    # ---- long body
    S=[sec(45.5,(0.3,7.2),(0.45,6.5),(0.3,5.9)),sec(37,(2.8,10.0),(4.2,7.0),(2.8,4.2)),sec(22,(4.8,12.6),(7.0,7.6),(5.6,0.3)),
       sec(4,(5.4,13.4),(8.0,7.8),(6.2,0.0)),sec(-14,(5.0,12.6),(7.6,7.4),(5.8,0.0)),sec(-30,(3.2,10.6),(4.8,7.0),(3.4,2.8)),sec(-39,(1.8,9.0),(2.8,7.0),(1.8,4.8))]
    base.add(loft(S,hm))
    base.add(loft([sec(35.4,(0.6,10.3),(2.2,9.0)),sec(29.6,(2.6,13.5),(3.6,11.8)),sec(23.4,(2.4,13.9),(3.8,12.6)),sec(21.0,(0.8,13.6),(2.6,13.3))],
                  lambda n,c:'metal' if n[1]>-.3 else 'dark'))                                        # canopy
    base.both(block(2.55,3.3,6.55,7.25,37.6,39.6,'glowO',.2,'z'))             # eyes
    base.add(slabon([(-3.6,13.38,18),(3.6,13.38,18),(3.4,13.15,-10),(-3.4,13.15,-10)],.4,.2,'team','armor2'))   # spine plate
    base.add(slabon([(-2.2,13.6,15.4),(2.2,13.6,15.4),(2.1,13.5,9.4),(-2.1,13.5,9.4)],.3,.15,'armor2'))         # nuke hatch on top
    # ---- the nuke bay: two long doors in the belly and a cradle frame
    base.both(plate([(0.25,14.5),(5.4,14.5),(5.4,-11.5),(0.25,-11.5)],-0.05,.3,'armor2',.12))
    base.add(plate([(-0.25,15.5),(0.25,15.5),(0.25,-12.5),(-0.25,-12.5)],-0.15,.3,'metal',.1))
    for z in(15.0,1.5,-12.0): base.add(plate([(-5.9,z+.5),(5.9,z+.5),(5.9,z-.5),(-5.9,z-.5)],-0.15,.3,'metal',.1))
    # ---- fore wings
    FW=[(4.4,38.5),(35.8,27.6),(35.0,26.4),(31.6,26.6),(30.0,24.6),(27.6,25.6),(26.0,23.4),(23.2,24.4),(21.6,22.0),(18.4,23.0),(16.8,20.6),(6.0,20.8)]
    base.both(plate(FW,5.6,1.3,topbot('armor'),.5))
    base.both(slabon([(8,6.25,36.0),(30.5,6.25,28.4),(29.6,6.25,27.0),(8,6.25,31.6)],.3,.15,'team','armor2'))
    # ---- main wings: pointed, feathered trailing edge, stepped plates
    MW=[(6.5,17.0),(42.8,7.4),(42.2,5.6),(38.4,3.8),(36.6,0.4),(33.4,0.0),(31.4,-4.0),(28.2,-4.2),(26.0,-8.8),(22.6,-8.8),(20.4,-14.0),(16.8,-14.0),(14.8,-19.4),(6.5,-22.0)]
    Y=5.0
    base.both(plate(MW,Y,2.0,topbot('team'),.7))
    base.both(slabon([(8.0,Y+1,15.8),(40.6,Y+1,7.0),(39.4,Y+1,5.6),(8.0,Y+1,11.6)],.35,.18,'armor','armor2'))      # leading edge band
    base.both(slabon([(9.0,Y+1,8.4),(31.0,Y+1,3.2),(28.6,Y+1,-0.6),(9.0,Y+1,2.0)],.3,.15,'team','armor2'))         # stepped feather plates
    base.both(slabon([(9.0,Y+1,-1.4),(24.6,Y+1,-4.8),(21.6,Y+1,-9.6),(9.0,Y+1,-8.6)],.3,.15,'team','armor2'))
    # buried root jets, nozzles just past the trailing edge
    base.add(nacelle(-21.0,6.0,3.0,'armor2',n=14),[(16.0,3.8,0),(-16.0,3.8,0)])
    # ---- tail: notched fan over two tail jets, canted V tail
    base.add(plate([(3.0,-24),(12.6,-35),(14.4,-47.0),(9.6,-43.0),(6.6,-46.6),(3.4,-41.6),(0,-45.0),(-3.4,-41.6),(-6.6,-46.6),(-9.6,-43.0),(-14.4,-47.0),(-12.6,-35),(-3.0,-24)],
                   6.2,1.2,topbot('armor'),.45))
    base.both(slabon([(4.0,6.8,-27.0),(11.0,6.8,-35.4),(12.6,6.8,-43.2),(4.0,6.8,-33.0)],.25,.12,'team','armor2'))
    base.add(nacelle(-44.7,-30,2.5,'armor2',n=12,inlet=False),[(10.1,3.8,0),(-10.1,3.8,0)])
    fin=stack(ccw([(-38.0,9.0),(-24.0,9.0),(-34.4,19.6),(-39.6,19.8)]),[(-.5,.15),(-.18,0),(.18,0),(.5,.15)],lambda n,c:'armor2' if abs(n[0])<.5 else 'team','x')
    fin=fin+slabon([(.52,10.6,-34.6),(.52,10.6,-27.0),(.52,16.8,-34.2),(.52,17.6,-37.0)],.18,.09,'armor','armor2')
    base.add(tilt(fin,-28,(0,9.0,0)).xf(t=(2.6,0,0))); base.add(tilt(fin,-28,(0,9.0,0)).mirror().xf(t=(-2.6,0,0)))
    # ---- pieces (engine2-4 nested under engine1, offsets relative to it)
    base.child('bombbay',(0,0,0))
    E1=base.child('engine1',(16.0,3.8,-21.15))
    E1.child('engine2',(-32.0,0,0)); E1.child('engine3',(10.1-16,0,-44.95+21.15)); E1.child('engine4',(-10.1-16,0,-44.95+21.15))
    for nm,x,y,z in(('canardlf',35.6,5.6,27.2),('wingtiplf',42.6,Y,6.6),('canardrf',-35.6,5.6,27.2),('wingtiprf',-42.6,Y,6.6)):
        base.child(nm,(x,y,z))
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    U,F=(0,1,0),(0,0,1)
    d('hazard','base',(0,13.95,12.4),U,F,3.4,5.0,False)
    d('text','base',(0,13.6,-3.0),U,F,5,3.6,False,text='01')
    d('hazard','base',(2.9,-0.2,2),(0,-1,0),F,3.4,26,False); d('hazard','base',(-2.9,-0.2,2),(0,-1,0),F,3.4,26,False)
    d('vent','base',(0,10.3,-31),(0,.98,-.2),(1,0,0),3.4,5,False)
    finish(base,SC,D)
    return dict(root=base,decals=D,name='fedfalcon',radius=47.6,height=19.8,mid=(0.1,5.9,1.1),scale=SC,dirt_top=0,palette=FED)
