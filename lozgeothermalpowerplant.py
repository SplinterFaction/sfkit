"""Loz Geothermal Generator: three pump towers stand over a glowing hexagonal vent like the legs of a tripod insect,
each with a steam dome on top and a piston collar pumping up and down; three small capped cells sit between them."""
from loz_power_kit import *
SC=.6
TR=23.                                                                                 # tower axis radius
def build():
    base=Piece('base',(0,0,0)); D=[]
    base.add(plinth(hexa(33,False),3.6,top='armor2',c=.8))
    # the vent: hex well with hot floor and grille bars
    base.add(stack(hexa(13.5,True),[(3.5,0),(8.5,0),(9.5,1),(9.5,3.2),(6.5,3.2)],lambda n,p:'armor' if n[1]>.5 else('dark' if p[1]<8.6 and np.hypot(p[0],p[2])<11 else 'armor2'),caps=(False,False)))
    base.add(stack(hexa(10.4,True),[(5.4,0),(6.5,0)],'heat',caps=(False,True)))
    for x in(-6,-2,2,6): base.add(block(x-.7,x+.7,6.4,7.6,-np.sqrt(max(80-x*x,1)),np.sqrt(max(80-x*x,1)),'heatgrille',.25))
    for a in(0,120,240):
        T=lambda parts:put(base,[p.xf(t=(0,0,TR)) for p in(parts if isinstance(parts,list) else [parts])],a)
        T(stack(hexa(9,False),[(3.5,0),(10,0),(11,1.2)],lambda n,p:'armor' if n[1]>.5 else 'armor2',caps=(False,True)))      # foot
        T(lathe([(10.8,3.4),(64,3.4)],['metal'],n=8,caps=(False,False)))                                                     # pump rod
        for k in range(3): T(block(-1.4,1.4,10.5,63,5.4,8.2,lambda n,p:'team' if n[1]>.5 or p[2]*1>7.9 else 'armor2',.5).xf(Y(k*120)))  # posts
        T(stack(hexa(8.6,False),[(16,0),(18,0),(18,2.4)],'armor2',caps=(False,True)))                                         # lower brace
        T(stack(hexa(9.4,False),[(62,.8),(63,0),(67,0),(68,.6)],lambda n,p:'armor2' if abs(n[1])<.5 else 'armor',caps=(True,True)))   # head
        T(lathe([(67.8,7.4),(70,7.8),(74,7),(77.5,4.8),(79,2.6)],['heatgrille','team','team','armor'],n=12,caps=(False,True),smooth=False))  # steam dome
        T(lathe([(69.8,7.85),(70.6,7.85)],['glowO'],n=12,caps=(False,False)))
        T(lathe([(78.8,1.6),(84,1.3),(84,.9)],['armor2','glowO'],n=6,caps=(False,True)))                                     # steam nozzle
        HP=[(17,60),(13.5,70),(8.5,74),(4.2,70.5)]; HW=[4.4,4,2.8,1]; HT=[3.2,2.8,2.2,1.4]
        put(base,mandible(HP,HW,HT,'team','dark','armor2',.5),a); put(base,cuffs(HP,HW,HT,(.35,),'amber',.7,1.),a)
        put(base,pipe([(0,8.5,11.5),(0,13.5,12.8),(0,17,15.2)],1.7,'metal',8,(False,False),'amber'),a)                          # hot pipe to the pump
        pc=base.child('pump%d'%(a//120+1),(np.sin(np.radians(a))*TR,34,np.cos(np.radians(a))*TR))
        pc.add(stack(hexa(5.3,True),[(-4,.6),(-3.2,0),(3.2,0),(4,.6)],lambda n,p:'amber' if abs(n[1])<.5 else 'armor',caps=(True,True)).xf(Y(a)))
        pc.add(lathe([(-1.2,5.45),(1.2,5.45)],['glowO'],n=6,phase=0,caps=(False,False)).xf(Y(a)))
    for a in(60,180,300):                                                              # open heat cells between the towers
        put(base,[p.xf(t=(0,0,23)) for p in opencell(9,10,'glowO',3,3.5)],a)
    for k in range(6): put(base,claw(26.5,35,9,4.4,'armor','armor2'),30+k*60)
    base.child('sfxpoint1',(0,47.8,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozgeothermalpowerplant',radius=44.,height=84.,mid=(0,36.,0),scale=SC,dirt_top=17)
