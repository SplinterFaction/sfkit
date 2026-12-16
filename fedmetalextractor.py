"""Fed Metal Extractor: a nest of four talons clutching a spinning drill head over a glowing ore bore.
Upgrade stages add a drill rig on one diagonal each (tier1..tier4): 1 to 4 rigs, counted from above."""
from bldkit import *
SC=.55
FREE=20.6                                                                  # spinner swing radius

def rig():
    """one corner drill rig, modelled towards +z (put on a diagonal)"""
    P=[]; z=37.5
    P.append(plinth(ngon(8,9.6,22.5),3.4,c=.6,foot=.9).xf(t=(0,0,z)))
    P.append(lathe([(3.2,5.4),(5,5.4),(5.6,4.6),(13,4.2),(13,4.9),(15.4,4.9),(15.4,3.6),(19.6,3.2),(20.6,2.2)],
                   ['armor2','armor2','metal','amber','amber','amber','metal','armor2'],n=10,caps=(False,True)).xf(t=(0,0,z+1.5)))
    P.append(lathe([(19.9,2.25),(21.6,1.6)],['glowO'],n=10,caps=(False,True)).xf(t=(0,0,z+1.5)))
    # feathered wing arching over the rig: team outside
    P.append(blade([(25.5,4.2),(28.5,12.5),(33.5,19.5),(40.5,22.5),(46,21)],[4.2,7.6,8.6,6.4,1.8],[2.,1.9,1.7,1.4,.8],'team','armor2','armor',.5))
    for s in(1,-1):
        P.append(blade([(27,3.6),(30,9.6),(35,13.6)],[3,3.4,1.2],[1.6,1.4,.8],'armor','armor2','armor2',.4).xf(Y(s*24)).xf(t=(0,0,4)))
    P.append(block(-2.6,2.6,3.,7.4,44.4,47.6,lambda n,p:'glowO' if n[1]>.8 else 'armor2',.5))           # ore hopper, hot load
    P+=pipe([(0,6.2,21.5),(0,6.2,25),(0,4.6,29)],1.4,'metal',8,(True,False),'amber')
    return P

def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(4,27.5,21.5,27),4.2,c=.8))
    base.add(lathe([(4.1,17.2),(5.8,17.2),(6.4,16.2)],['armor2','armor2'],n=24,caps=(False,True)))
    base.add(lathe([(6.2,16.3),(6.2,9.6)],['glowO'],n=24,caps=(False,False)))                            # hot bore
    for p in around(8,box(-.8,.8,6.2,7.6,9.4,16.6,'dark',('-y',)),22.5): base.add(p)                          # grate over it
    # drill derrick column
    base.add(lathe([(6,9.6),(9,9.6),(10,8.4),(20,8),(20,9.4),(23.5,9.4),(23.5,8),(36,6.6),(40,6.6),(41.2,5.6)],
                   ['armor2','armor2','metal','amber','amber','amber','metal','armor2','armor2'],n=12,caps=(False,True)))
    # four talons clutching the head, team outside
    tal=blade([(29.5,3.8),(31.6,14),(30.8,27),(27.8,38.5),(24.6,47),(23.6,54.5),(21.8,61),(18.6,64.5)],
              [6.6,7.4,7.2,6,4.6,3.6,2.4,1.],[2.6,2.4,2.3,2.1,1.9,1.7,1.3,.8],'team','armor2','armor',.5)
    side=blade([(26,3.8),(27.6,11),(26.4,20),(23.6,25.5)],[3.4,3.8,3,1.],[1.8,1.6,1.4,.8],'armor','armor2','armor2',.4)
    for a in(0,90,180,270):
        R=lambda p:base.add(p.xf(Y(a)))
        R(tal)
        for s in(1,-1): R(side.xf(Y(s*17)))
        R(box(-3.6,3.6,4,8.4,25.6,29.8,'armor2',('-y',))); R(box(-2.6,2.6,5.2,7.2,29.6,30.3,'glowO',('-y','-z')))
        for p in pipe([(0,28,6.4),(0,28.4,18),(0,29,29.4)],1.3,'metal',8,(False,False),'amber'): R(p)
    for a in(45,135,225,315):                                                                               # rig sockets: capped on the bare base
        base.add(box(-3,3,4,7.4,18.4,23.4,'armor2',('-y','-z')).xf(Y(a))); base.add(lathe([(21.4,1.9),(22.2,1.9)],['amber'],'z',8).xf(Y(a),(0,6.2,0)))
    # spinning drill head
    sp=base.child('spinner',(0,50,0))
    sp.add(lathe([(-9.4,4.6),(-6,7.2),(-4,8.4)],['metal','armor2'],n=12,caps=(True,False)))
    sp.add(collar(5.4,19.8,-4,1.6,'amber',16,.7,top='armor2'))
    sp.add(lathe([(-3.9,5.5),(-1.,5.5)],['dark'],n=12,caps=(False,False)))
    sp.add(lathe([(-.6,5.4),(-.6,.01)],['glowO'],n=12,caps=(False,False)))
    sp.add(lathe([(1.5,5.4),(3.6,5.4),(4.4,4.4)],['armor','armor'],n=12,caps=(False,False)))
    pet=blade([(5.6,2.4),(10,4.6),(15,4.6),(19,2.4)],[2.6,5.6,6.4,3.6],[1.5,1.5,1.3,1.],'team','dark','armor',.45).xf(rot('z',-14))
    for p in around(4,pet,45): sp.add(p)
    for k,a in enumerate((45,225,135,315)):
        t=base.child('tier%d'%(k+1),(0,0,0))
        for p in rig(): t.add(p.xf(Y(a)))
    base.child('sfxpoint1',(0,53,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedmetalextractor',radius=45.,height=77.,mid=(0,37.,0),scale=SC,dirt_top=18,palette=FED)
