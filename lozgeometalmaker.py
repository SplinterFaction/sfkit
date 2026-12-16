"""Loz Geothermal Metal Maker: a hexagonal crucible of molten metal on the vent. Three blue energy cells feed it,
three chutes pour hot ingots; a three-clawed rotor turns round the crucible while it works."""
from loz_power_kit import *
SC=.6
def build():
    base=Piece('base',(0,0,0)); D=[]
    base.add(plinth(hexa(50,True),3.6,top='armor2',c=.9,foot=1.4))
    # crucible
    base.add(stack(hexa(20,False),[(3.5,0),(24,0),(28,-2),(33,-2),(34,-.4),(34,2.8),(32.2,2.8)],lambda n,p:'team' if p[1]>27.5 and n[1]<.8 and abs(n[1])>.15 else('armor' if n[1]>.5 else 'armor2'),caps=(False,False)))
    base.add(stack(hexa(20,False),[(32,2.8),(32.3,2.8)],'heat',caps=(False,True)))
    for a in range(0,360,60): put(base,block(-1.1,1.1,7,21,16.9,17.8,'glowO',.3),a+30)          # glowing slots
    for a in(30,150,270):                                                                  # energy cells, fed from an outer cell
        put(base,[p.xf(t=(0,0,31)) for p in capcell(11,13,8,'glowB',3.5,cap=('armor','team','glowB'))],a)
        put(base,pipe([(0,9,18.5),(0,9,22)],2.2,'metal',6,(False,False)),a)
        put(base,[p.xf(t=(0,0,44)) for p in capcell(5.4,8,4.5,'glowB',3.5,cap=('armor','team','glowB'),vent=False)],a)
        put(base,pipe([(0,6.5,38),(0,6.5,40)],1.6,'metal',6,(False,False),'amber'),a)
    for a in(90,210,330):                                                                  # chutes and ingot trays
        put(base,beam((0,26,19.5),(0,10,31),6,2,'armor2'),a); put(base,beam((0,27.2,19.6),(0,11.1,31),4,.4,'glowO'),a)
        put(base,stack([(-9,26),(9,26),(10.5,41),(-10.5,41)],[(3.5,0),(8.4,0),(9.4,.8)],lambda n,p:'armor' if n[1]>.5 else 'armor2',caps=(False,True)),a)
        for x in(-5,0,5): put(base,block(x-1.8,x+1.8,9,11,29,38,'glowO' if x==0 else 'heat',.4),a)
    for k in range(6): put(base,claw(35,51,10,6,'armor','armor2'),k*60)
    # the rotor: hub ring and three pincers
    r=base.child('rotor',(0,36,0)); r.add(collar(24.5,30,-1.8,1.8,'armor2',6,.5,phase=0,top='team'))
    P=[(37,0),(42,9),(40,18),(30,24.5),(20,26.5)]; W=[6.5,7,6,4.4,1.8]; T=[5.5,5,4.4,3.4,2.2]
    for a in(0,120,240):
        put(r,block(-5,5,-2.4,2.8,28,40,lambda n,p:'armor' if n[1]>.5 else 'armor2',.8),a); put(r,block(-2.6,2.6,2.6,3.6,30,36,'amber',.3),a)
        put(r,mandible(P,W,T,'team','dark','armor2',.6),a); put(r,cuffs(P,W,T,(.4,),'amber',1.,1.8),a)
    base.child('sfxpoint1',(0,45.2,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozgeometalmaker',radius=61.2,height=71.,mid=(-1.,31.,0),scale=SC,dirt_top=17)
