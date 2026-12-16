"""Loz Large Storage: a hive citadel. Six fat honey-pot tanks and six claws round a massive central tank;
on its neck a giant ribbed carapace honey-pot crown turns slowly."""
from loz_eco_kit import *
SC=1.15
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(hexa(122.,False),6.,top='armor2',c=1.6,foot=2.6))
    base.add(stack(hexa(62.,False),[(5.8,0),(16.,0),(18.,2.)],lambda n,p:'armor' if n[1]>.5 else 'armor2',caps=(False,True)))
    # central tank body up to the bearing
    base.add(lathe([(17.8,52.),(60.,52.),(78.,48.),(96.,36.),(104.,26.),(118.,24.),(120.,30.),(126.,30.),(128.,26.)],
        ['armor','armor','armor','armor2','dark','amber','amber','armor2'],n=12,phase=0,caps=(False,True),smooth=False))
    for p in around(6,blade([(52.,20.),(54.,50.),(50.,76.),(37.,96.)],[4.,4.,3.4,2.4],5.,'team','dark','armor2',1.)): base.add(p)
    H=honeypot(29.,104.,5.8,ribs=6,n=12)
    for p in H: base.add(p,at=[(84.*np.sin(np.radians(k*60+30)),0,84.*np.cos(np.radians(k*60+30))) for k in range(6)])
    for k in range(6):
        a=k*60+30
        for p in pipe([(0,70.,56.),(0,84.,50.),(0,96.,38.)],4.,'metal',8,(False,False),'amber'): base.add(p.xf(Y(a)))
        for p in claw(70.,126.,30.,20.,'armor','armor'): base.add(p.xf(Y(a-30)))
    # turning crown: giant carapace honey-pot with six ribs and six vents
    t=base.child('topspin',(0,130.,0))
    t.add(lathe([(-2.,28.),(4.,40.),(14.,60.),(32.,68.),(52.,64.),(62.,54.),(64.,56.),(70.,50.),(84.,40.),(100.,22.),(110.,8.)],
        ['dark','armor2','armor','armor','armor2','amber','amber','team','team','team'],n=12,phase=0,caps=(True,True),smooth=False))
    for p in around(6,blade([(47.,6.),(66.,22.),(72.,40.),(60.,60.),(44.,82.),(24.,100.),(6.,111.)],[5.,6.,6.,5.,4.6,3.6,2.],[6.,6.,6.,5.,4.4,3.6,2.4],'armor','dark','armor2',1.2)): t.add(p)
    for p in around(6,block(-6.,6.,30.,44.,62.,70.,'armor2',1.),30): t.add(p)
    for p in around(6,box(-4.,4.,32.,42.,69.9,70.6,'glow'),30): t.add(p)
    t.add(stack(hexa(10.,False),[(108.,0),(112.,0),(113.,1.)],'armor2',caps=(False,True)))
    base.child('sfxpoint1',(0,252.,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozlargestorage',radius=131.,height=260.,mid=(0,123.,0),scale=SC,dirt_top=9)
