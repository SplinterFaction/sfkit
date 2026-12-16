"""Loz Geothermal Metal Maker: a hexagonal crucible of molten metal on the vent. Three blue energy cells feed it,
three chutes pour hot ingots; a three-clawed rotor turns round the crucible while it works."""
from loz_power_kit import *
SC=.6
def build():
    base=Piece('base',(0,0,0)); D=[]
    base.add(plinth(hexa(27,True),3.4,top='armor2',c=.7))
    # crucible
    base.add(stack(hexa(11.5,False),[(3.3,0),(18,0),(21,-1.2),(26,-1.2),(27,-.2),(27,1.6),(25.2,1.6)],lambda n,p:'team' if p[1]>20.5 and n[1]<.8 and abs(n[1])>.15 else('armor' if n[1]>.5 else 'armor2'),caps=(False,False)))
    base.add(stack(hexa(11.5,False),[(25,1.6),(25.3,1.6)],'heat',caps=(False,True)))
    for a in range(0,360,60): put(base,block(-.9,.9,7,15,9.6,10.45,'glowO',.25),a+30)          # glowing slots
    for a in(30,150,270):                                                                  # energy cells
        put(base,[p.xf(t=(0,0,18)) for p in capcell(6.6,11,5.4,'glowB',3.3,cap=('armor','team','glowB'))],a)
        put(base,pipe([(0,8,11),(0,8,13.2)],1.4,'metal',6,(False,False)),a)
    for a in(90,210,330):                                                                  # chutes and ingot trays
        put(base,beam((0,19.5,11.2),(0,10,18),3.6,1.2,'armor2'),a); put(base,beam((0,20.1,11.4),(0,10.6,18),2.4,.3,'glowO'),a)
        put(base,stack([(-5,14.5),(5,14.5),(6,23.5),(-6,23.5)],[(3.3,0),(8,0),(8.8,.6)],lambda n,p:'armor' if n[1]>.5 else 'armor2',caps=(False,True)),a)
        for x in(-3,0,3): put(base,block(x-1.1,x+1.1,8.4,10,16.5,21.5,'glowO' if x==0 else 'heat',.3),a)
    for k in range(6): put(base,claw(19.5,27.6,7.5,4,'armor','armor2'),k*60)
    # the rotor: hub ring and three pincers
    r=base.child('rotor',(0,28.5,0)); r.add(collar(12.2,16,-1.6,1.6,'armor2',6,.4,phase=0,top='team'))
    P=[(20,0),(22.4,7),(21,14.5),(15.8,20),(11,21.6)]; W=[2.6,2.8,2.4,1.8,.8]; T=[2.8,2.6,2.2,1.8,1.2]
    for a in(0,120,240):
        put(r,block(-3,3,-2.2,2.4,14.5,23.2,lambda n,p:'armor' if n[1]>.5 else 'armor2',.6),a); put(r,block(-1.6,1.6,2.2,2.9,15.5,19.5,'amber',.3),a)
        put(r,mandible(P,W,T,'team','dark','armor2',.4),a); put(r,cuffs(P,W,T,(.4,),'amber',.7,1.2),a)
    base.child('sfxpoint1',(0,45.2,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozgeometalmaker',radius=61.2,height=71.,mid=(-1.,31.,0),scale=SC,dirt_top=17)
