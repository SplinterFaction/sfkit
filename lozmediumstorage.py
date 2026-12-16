"""Loz Medium Storage: a tall central honey-pot tower, three fat honey-pots and three slim silos round it on a hex pad,
held by claws; a ribbed ring turns on the tower's neck."""
from loz_eco_kit import *
SC=.6
def silo(r,h,y=0.):
    """slim silo with a carapace cap and an amber band"""
    out=[tankp(r,h*.86,y,'armor','amber',10,'armor2')]
    out.append(dome(r*.86,h*.16,6,y+h*.84,('team','team'),2,'armor2',0))
    return out
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(hexa(57.,False),3.4,top='armor2',c=.9,foot=1.4))
    base.add(stack(hexa(26.,False),[(3.3,0),(7.,0),(8.,1.)],lambda n,p:'armor' if n[1]>.5 else 'armor2',caps=(False,True)))
    for p in honeypot(20.,96.,7.8,ribs=6,band='armor2',n=12): base.add(p)
    H=honeypot(16.,58.,3.3,ribs=6,n=12); S=silo(8.6,76.,3.3); P=lambda r,a0:[(r*np.sin(np.radians(a)),0,r*np.cos(np.radians(a))) for a in(a0,a0+120,a0+240)]
    for p in H: base.add(p,at=P(38.,0))
    for p in S: base.add(p,at=P(36.,60))
    for a in(0,120,240):
        pass
        for p in pipe([(0,44.,25.),(0,50.,20.6),(0,56.,17.)],2.,'metal',8,(False,False),'amber'): base.add(p.xf(Y(a)))
    for a in(60,180,300):
        base.add(beam((0,62.,28.),(0,66.,17.6),2.4,2.4,'armor2',up=(0,0,1)).xf(Y(a)))
        for p in claw(40.,60.,22.,10.,'armor','armor'): base.add(p.xf(Y(a)))
    r=base.child('ring1',(0,80.,0))                                                     # neck ring, turns
    r.add(collar(14.2,18.8,-1.6,1.6,'armor2',12,.5,top='amber'))
    for p in around(6,block(-1.6,1.6,-1.3,1.3,18.2,21.4,'armor',.4)): r.add(p)
    base.child('sfxpoint1',(0,104.,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozmediumstorage',radius=84.,height=110.,mid=(0,52.,0),scale=SC,dirt_top=14)
