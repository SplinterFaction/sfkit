"""Swift, Federation tier 1 air scout (unarmed). A swallow: long scythe wings with a forward wrist, deeply forked tail
straddling the twin jets, a saucer sensor dish on the spine and cyan eyes on the beak. Designed in elmos (fedair.finish scales)."""
from fedair import *
SC=.35
def build():
    base=Piece('base',(0,0,0)); D=[]
    def hm(n,c):
        if n[1]<-.4: return 'armor2'
        if c[2]>7.4: return 'armor2'
        if n[1]>.8: return 'team'
        return 'armor'
    # ---- fuselage: beak nose, fat over the jets
    base.add(loft([sec(10.6,(0.12,2.3),(0.2,2.0),(0.12,1.7)),sec(7.6,(0.8,3.0),(1.4,2.2),(0.8,1.2)),sec(4,(1.3,4.0),(2.3,2.6),(1.4,0.8)),
                   sec(0,(1.5,4.35),(2.7,2.7),(1.7,0.6)),sec(-4,(1.6,4.1),(3.4,2.8),(2.3,0.9)),sec(-8,(1.3,3.6),(3.5,2.7),(2.4,1.5))],hm))
    base.both(block(0.95,1.35,2.45,2.8,5.6,7.0,'glowC',.12,'z').xf(rot('y',-12),(0.15,0,0)))          # eyes
    # ---- sensor dish on the spine
    base.add(lathe([(4.1,0.55),(4.9,0.5),(5.0,1.9),(5.35,2.25),(5.7,2.0),(5.75,1.0)],['metal','metal','armor2','armor','armor'],'y',16,(False,True)).xf(t=(0,0,-1.5)))
    base.add(lathe([(5.76,1.0),(5.9,0.55),(5.95,0)],['glowC','glowC'],'y',12,(False,False)).xf(t=(0,0,-1.5)))
    # ---- wings: inner arm (team, feathered trailing edge) and long sand scythe hand, stepped up a hair
    Y=1.7; DI=3.
    arm=[(1.8,5.0),(5,5.4),(8.5,5.0),(11.6,3.8),(12.2,-1.8),(11,-2.9),(10,-1.6),(9,-3.0),(8,-1.6),(7,-2.9),(6,-1.5),(5,-2.6),(3.8,-1.4),(1.8,-1.2)]
    hand=[(10.6,4.1),(11.6,3.8),(13.8,1.2),(15.8,-2.5),(17.2,-6.5),(18,-11.5),(16.6,-8),(15,-4.8),(13.2,-2.6),(11.8,-1.9),(10.6,0)]
    piv=(1.8,Y,0)
    base.both(tilt(plate(arm,Y,.7,topbot('team'),.3),DI,piv))
    base.both(tilt(plate(hand,Y+.18,.6,topbot('armor'),.25),DI,piv))
    base.both(tilt(slabon([(13.6,Y+.48,0.6),(14.3,Y+.48,0.9),(16.6,Y+.48,-5.2),(16.2,Y+.48,-5.6)],.12,.06,'armor2'),DI,piv))
    yat=lambda x,y:y+(x-1.8)*np.tan(np.radians(DI))
    # wing jets
    base.both(tilt(nacelle(-2.8,3.6,1.0,'armor2').xf(t=(9.9,Y,0)),DI,piv))
    # ---- tail: twin jets and the fork
    base.add(nacelle(-10,-3,1.25,'armor2',inlet=False),[(2.2,2.5,0),(-2.2,2.5,0)])
    fork=[(2.4,-4.6),(3.9,-3.6),(5.4,-6.8),(9.4,-13.6),(8.2,-13.8),(4.3,-9.6),(2.4,-8.6)]
    base.both(plate(fork,2.7,.6,topbot('team'),.25))
    base.add(block(-0.5,0.5,2.4,4.0,-9.4,-6,'armor2',.2))                                         # keel between the jets
    for nm,x,y,z in(('engine1',9.9,yat(9.9,Y),-3.05),('engine2',-9.9,yat(9.9,Y),-3.05),('engine3',2.2,2.5,-10.25),('engine4',-2.2,2.5,-10.25),
                    ('canardlf',11.6,yat(11.6,Y+.18),3.8),('canardrf',-11.6,yat(11.6,Y+.18),3.8),('wingtiplr',18,yat(18,Y+.18),-11.5),('wingtiprr',-18,yat(18,Y+.18),-11.5)):
        base.child(nm,(x,y,z))
    finish(base,SC,D)
    return dict(root=base,decals=D,name='fedswift',radius=18.8,height=6.,mid=(0,3.1,0),scale=SC,dirt_top=0,palette=FED)
