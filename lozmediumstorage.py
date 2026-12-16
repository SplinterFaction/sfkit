"""Loz Medium Storage: a tall central honey-pot tower, three fat honey-pots and three slim silos round it on a hex pad,
held by claws; a ribbed ring turns on the tower's neck."""
from loz_eco_kit import *
SC=.6
def silo(r,h,y=0.):
    """slim silo with a carapace cap and an amber band"""
    out=[tank(r,h*.86,y,'armor','amber',10,'armor2')]
    out.append(dome(r*.86,h*.16,6,y+h*.84,('team','team'),2,'armor2',0))
    return out
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(hexa(57.,False),3.4,top='armor2',c=.9,foot=1.4))
    base.add(stack(hexa(26.,False),[(3.3,0),(7.,0),(8.,1.)],lambda n,p:'armor' if n[1]>.5 else 'armor2',caps=(False,True)))
    for p in honeypot(20.,96.,7.8,ribs=6,band='armor2',n=12): base.add(p)
    H=honeypot(13.5,52.,3.3,ribs=6,n=12); S=silo(7.4,74.,3.3)
    for a in(0,120,240):
        for p in H: base.add(p.xf(t=(0,0,36.)).xf(Y(a)))
        for p in pipe([(0,40.,24.),(0,46.,19.6),(0,52.,17.)],2.,'metal',8,(False,False),'amber'): base.add(p.xf(Y(a)))
    for a in(60,180,300):
        for p in S: base.add(p.xf(t=(0,0,33.)).xf(Y(a)))
        base.add(beam((0,60.,26.),(0,64.,17.6),2.4,2.4,'armor2',up=(0,0,1)).xf(Y(a)))
        for p in claw(42.,58.,13.,7.,'armor','armor'): base.add(p.xf(Y(a)))
    r=base.child('ring1',(0,85.,0))                                                     # neck ring, turns
    r.add(collar(14.2,18.8,-1.6,1.6,'armor2',12,.5,top='amber'))
    for p in around(6,block(-1.6,1.6,-1.3,1.3,18.2,21.4,'armor',.4)): r.add(p)
    base.child('sfxpoint1',(0,104.,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozmediumstorage',radius=84.,height=110.,mid=(0,52.,0),scale=SC,dirt_top=14)
