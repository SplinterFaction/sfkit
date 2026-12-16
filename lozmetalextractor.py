"""Loz Metal Extractor: a hive drill. Octagonal body on four claws, a glowing orange drill shaft, a three-mandible drill head that spins.
Upgrades: tier1..tier4 each add one pump cell (hex cell, carapace dome, hot ore band) on a diagonal, so the count of cells reads the stage."""
from bldkit import *
SC=.42
O8=lambda r:ngon(8,r,22.5)
def cell():
    """one pump cell towards +z, standing on the ground at distance 27"""
    z=27.; out=[]
    out.append(stack(hexa(8.6,False),[(0,-.6),(1.2,0),(5.2,0),(6.4,0),(9.6,0),(10.6,.9)],
        lambda n,p:'armor2' if n[1]<.5 and (p[1]<5 or p[1]>6.6) else('glowO' if n[1]<.5 else 'armor2'),caps=(False,True)).xf(t=(0,0,z)))
    out.append(dome(7.4,8.,6,10.5,('armor','team','team'),3,'amber',0).xf(t=(0,0,z)))
    out.append(stack(hexa(2.,False),[(17.4,0),(18.6,0),(19.,.4)],'glowO',caps=(False,True)).xf(t=(0,0,z)))
    out+=pipe([(0,7.5,z-7.),(0,9.5,z-11.),(0,13.,z-13.4)],1.3,'metal',8,(False,False),'amber')
    out.append(block(-1.6,1.6,1.,5.,z+7.6,z+9.6,'dark',.4))                        # foot lug at the outer corner
    return out
def build():
    import os; NT=int(os.environ.get('LOZT','4')); base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(O8(22.5),3.,top='armor2',c=.7))
    # hive body: low octagon, team slopes, deck
    base.add(stack(O8(17.5),[(2.9,0),(11.,0),(12.,1.),(16.5,5.2),(17.2,6.)],lambda n,p:'team' if .3<n[1]<.95 else('armor2' if n[1]>=.95 else 'armor'),caps=(False,True)))
    for a in(45,135,225,315):                                                          # side hatches on the diagonals, glowing ore slits
        base.add(block(-4.,4.,4.,9.5,15.2,17.4,'armor2',.6).xf(Y(a))); base.add(box(-2.8,2.8,5.,8.4,17.3,17.8,'glowO').xf(Y(a)))
    # derrick: drill shaft in a cage
    for p in core(5.4,24.,16.5,'glowO',8,'armor2',4,.75): base.add(p)
    base.add(stack(O8(8.4),[(16.2,0),(18.6,0),(19.4,.8)],'armor2',caps=(False,True)))
    base.add(lathe([(39.6,5.2),(40.6,7.4),(43.4,7.4),(44.,6.6)],['armor2','armor','armor2'],n=8,phase=0,caps=(False,True),smooth=False))
    for a in(0,90,180,270):                                                            # four claw legs on the axes, braces to the shaft
        for p in claw(14.,35.5,12.,6.2,'armor','armor'): base.add(p.xf(Y(a)))
        base.add(beam((0,17.,7.),(0,38.,5.2),1.6,1.6,'dark',up=(0,0,1)).xf(Y(a+45)))
    # tiers: one pump cell per diagonal
    for k,a in enumerate((45,225,135,315)):
        if k>=NT: continue
        t=base.child('tier%d'%(k+1),(0,0,0))
        for p in cell(): t.add(p.xf(Y(a)))
    # drill head: hub, amber ring, three tall mandibles
    s=base.child('spinner',(0,46.,0))
    s.add(lathe([(-1.6,5.4),(-1.6,8.6),(.6,9.6),(2.6,9.),(4.2,6.),(6.,3.2),(7.,0)],['dark','armor2','amber','team','team','armor2'],n=12,phase=0,caps=(True,False),smooth=False))
    for p in around(3,blade([(7.,1.),(13.6,3.8),(18.8,9.),(20.6,15.4),(19.,21.4),(14.6,25.)],[4.6,5.,4.4,3.4,2.2,.8],[3.,2.8,2.6,2.2,1.7,1.1],'team','armor2','armor',.5)): s.add(p)
    for p in around(3,block(-1.5,1.5,-1.2,1.6,8.6,12.2,'armor2',.4),60): s.add(p)
    s.add(stack(hexa(2.2,False),[(5.,0),(6.6,0),(7.3,.7)],'glowO',caps=(False,True)))
    base.child('sfxpoint1',(0,56.,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozmetalextractor'+('' if NT==4 else '_t%d'%NT),radius=45.,height=77.,mid=(0,37.,0),scale=SC,dirt_top=14)
