"""Loz Condenser: storage on a geothermal vent. Six finned condensing cells stand round an open vent shaft and its tall collector
chimney; three claws hold the pad, a fan turns slowly on top of the chimney."""
from loz_eco_kit import *
SC=.42
def cell(r,h,y=0.):
    """condensing cell: upright tank with cooling fins and a cyan condensate window"""
    out=[tankp(r,h,y,'armor','glowC',10,'armor2')]
    out.append(dome(r*.8,4.,5,y+h-1.,('team','team'),2,'armor2',.5))
    for f in(.18,.64,.74,.84): out.append(collar(r*.9,r*1.2,y+h*f-.5,y+h*f+.5,'armor',10,.25,top='armor2'))
    return out
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(hexa(44.,False),3.,top='armor2',c=.7))
    # vent pit: dark hex well with a hot glow, grille bars
    base.add(stack(hexa(15.,False),[(2.9,0),(6.,0),(6.8,.8)],lambda n,p:'armor2' if n[1]>-.5 else 'dark',caps=(False,False)))
    base.add(stack(hexa(13.,False)[::-1],[(6.8,0),(2.,0)],'dark',caps=(False,True)))
    base.add(stack(hexa(13.,False),[(2.2,0),(2.6,0)],'glowO',caps=(False,True)))
    # collector chimney on three legs over the vent
    base.add(lathe([(14.,9.),(18.,10.),(46.,7.),(48.,8.6),(54.,8.6),(56.,6.4),(60.,6.4)],['armor','armor','armor2','glowC','armor2','armor2'],n=8,phase=0,caps=(True,True),smooth=False))
    for k in range(3): base.add(blade([(12.6,6.),(10.6,14.6),(8.6,22.)],[2.,1.8,1.4],2.,'armor','dark','armor2',.4).xf(Y(k*120+60)))
    C=cell(6.8,46.,2.9); at=[(29.*np.sin(np.radians(k*60)),0,29.*np.cos(np.radians(k*60))) for k in range(6)]
    for p in C: base.add(p,at=at)                                                      # round cells: instances share texture space
    for k in range(6):
        a=k*60
        for p in pipe([(0,30.,22.4),(0,33.,14.),(0,36.,9.)],1.3,'metal',6,(False,False),'amber'): base.add(p.xf(Y(a)))
    for a in(30,150,270):
        for p in claw(30.,45.5,10.,5.,'armor','armor'): base.add(p.xf(Y(a)))
    f=base.child('fan',(0,60.,0))                                                       # condenser fan, turns
    f.add(lathe([(0,3.),(2.,3.),(3.,1.4)],['amber','armor2'],n=8,phase=0,caps=(True,True),smooth=False))
    for p in around(3,blade([(2.4,1.),(9.6,1.6),(12.,1.)],[2.4,3.,1.6],.8,'team','dark','armor',.3)): f.add(p)
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozcondenser',radius=43.,height=61.,mid=(0,16.7,0),scale=SC,dirt_top=12)
