"""Loz Geothermal Generator: three pump towers stand over a glowing hexagonal vent like the legs of a tripod insect,
each with a steam dome on top and a piston collar pumping up and down; three small capped cells sit between them."""
from loz_power_kit import *
SC=.6
TR=40.                                                                                 # tower axis radius
def build():
    base=Piece('base',(0,0,0)); D=[]
    base.add(plinth(hexa(62,False),4,top='armor2',c=1.,foot=1.5))
    # the vent: hex well with hot floor and grille bars
    base.add(stack(hexa(23,True),[(3.9,0),(8.5,0),(9.8,1.4),(9.8,4.8),(6.6,4.8)],lambda n,p:'armor' if n[1]>.5 else('dark' if p[1]<8.6 and np.hypot(p[0],p[2])<19 else 'armor2'),caps=(False,False)))
    base.add(stack(hexa(18.4,True),[(5.4,0),(6.6,0)],'heat',caps=(False,True)))
    for x in(-12,-6,0,6,12): base.add(block(x-1.1,x+1.1,6.4,8,-np.sqrt(240-x*x),np.sqrt(240-x*x),'heatgrille',.35))
    for a in(0,120,240):
        T=lambda parts:put(base,[p.xf(t=(0,0,TR)) for p in(parts if isinstance(parts,list) else [parts])],a)
        T(stack(hexa(15,False),[(3.9,0),(10,0),(11.5,1.8)],lambda n,p:'armor' if n[1]>.5 else 'armor2',caps=(False,True)))      # foot
        T(lathe([(11,5.4),(64,5.4)],['metal'],n=8,caps=(False,False)))                                                        # pump rod
        for k in range(3): T(block(-2.2,2.2,11,63,9.2,13.6,lambda n,p:'team' if n[1]>.5 or p[2]>13.3 else 'armor2',.7).xf(Y(k*120)))  # posts
        T(stack(hexa(14.5,False),[(15.6,0),(18,0),(18,3.6)],'armor2',caps=(False,True)))                                     # lower brace
        T(stack(hexa(16,False),[(61.6,1.2),(62.8,0),(67,0),(68,.9)],lambda n,p:'armor2' if abs(n[1])<.5 else 'armor',caps=(True,True)))   # head
        T(lathe([(67.8,12.6),(70,13.3),(74,12),(77.5,8.2),(79,4.4)],['heatgrille','team','team','armor'],n=12,caps=(False,True),smooth=False))  # steam dome
        T(lathe([(69.8,13.35),(70.8,13.35)],['glowO'],n=12,caps=(False,False)))
        T(lathe([(78.8,2.6),(84,2.2),(84,1.5)],['armor2','glowO'],n=6,caps=(False,True)))                                     # steam nozzle
        HP=[(28,60),(22,70),(13,75),(6.5,71)]; HW=[7,6.4,4.4,1.6]; HT=[5,4.4,3.4,2]
        put(base,mandible(HP,HW,HT,'team','dark','armor2',.8),a); put(base,cuffs(HP,HW,HT,(.35,),'amber',1.,1.6),a)
        put(base,pipe([(0,8.5,19),(0,13.5,21.5),(0,17,27.5)],2.8,'metal',8,(False,False),'amber'),a)                          # hot pipe to the pump
        pc=base.child('pump%d'%(a//120+1),(np.sin(np.radians(a))*TR,34,np.cos(np.radians(a))*TR))
        pc.add(stack(hexa(8.8,True),[(-4.4,.8),(-3.4,0),(3.4,0),(4.4,.8)],lambda n,p:'amber' if abs(n[1])<.5 else 'armor',caps=(True,True)).xf(Y(a)))
        pc.add(lathe([(-1.4,8.95),(1.4,8.95)],['glowO'],n=6,phase=0,caps=(False,False)).xf(Y(a)))
    for a in(60,180,300):                                                              # open heat cells between the towers
        put(base,[p.xf(t=(0,0,40)) for p in opencell(15,12,'glowO',4,3.9)],a)
    for k in range(6):                                                                 # outer ring: small capped cells, claws behind them
        a=30+k*60
        put(base,[p.xf(t=(0,0,46)) for p in capcell(8,9,6,'glowO',3.9)],a)
        put(base,claw(49,62.5,12,6,'armor','armor2'),a)
    base.child('sfxpoint1',(0,47.8,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozgeothermalpowerplant',radius=70.,height=84.,mid=(0,36.,0),scale=SC,dirt_top=17)
