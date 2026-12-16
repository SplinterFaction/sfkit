"""Loz Small Storage: one fat honey-pot tank with three small pots round it on a hex pad, gripped by three claws; a ring turns on the neck."""
from loz_eco_kit import *
SC=.42
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(hexa(20.5,False),2.4,top='armor2',c=.6,foot=.9))
    for p in honeypot(9.4,24.,2.3,ribs=6,band='armor2'): base.add(p)
    S=honeypot(5.,13.,2.3,ribs=0)
    for p in S: base.add(p,at=[(14.2*np.sin(np.radians(a)),0,14.2*np.cos(np.radians(a))) for a in(60,180,300)])
    for a in(60,180,300):
        for p in pipe([(0,9.,10.),(0,11.,7.4),(0,12.4,6.)],1.,'metal',6,(False,False),'amber'): base.add(p.xf(Y(a)))
    for a in(0,120,240):
        for p in claw(8.8,22.,8.6,4.4,'armor','armor'): base.add(p.xf(Y(a)))
    r=base.child('ring1',(0,20.3,0))                                                   # neck ring, turns
    r.add(collar(7.2,9.2,-.9,.9,'armor2',12,.35,top='amber'))
    for p in around(3,block(-.9,.9,-.7,.7,8.8,10.4,'armor',.25)): r.add(p)
    base.child('sfxpoint1',(0,29.,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozsmallstorage',radius=24.,height=30.,mid=(0,13.,0),scale=SC,dirt_top=8)
