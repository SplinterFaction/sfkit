"""Loz Inferno, heavy microwave beam tower: a tall eight-sided abdomen with glowing heat ribs on four claws,
a heavy carapace head and a long finned beam projector hinged at its back, ending in a flared orange horn."""
from loz_def_kit import *
SC=.6
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(ngon(8,15.4,22.5),2.8,top='armor2',c=.6,foot=.8))
    for a in(45,135,225,315):
        for p in claw(9.,19.6,12.,4.4,'armor','team'): base.add(p.xf(Y(a)))
    rs=(11.6,10.7,9.9,9.2,8.6); ys=(2.4,11.6,20.6,29.4,38.2,46.6)
    for p in column(rs,ys,n=8,a0=22.5,flare=.9): base.add(p)
    base.add(stack(ngon(8,9.0,22.5),[(46.,1.2),(46.8,0),(50.,0),(51.,.7)],lambda n,p:'dark' if n[1]<-.3 else('amber' if n[1]>.5 else 'armor2'),'y',(False,True)))
    for a in(0,90,180,270):                                                              # heat ribs on the faces
        rib=lambda n,p:'heatgrille' if n[2]>.8 else('dark' if n[1]<-.3 else 'armor2')
        base.add(beam((0,4.,11.9),(0,44.5,9.4),2.6,2.4,rib,up=(0,0,1)).xf(Y(a)))
        for y,r in((3.,12.8),(44.,10.3)): base.add(block(-2.,2.,y,y+2.,r-2.4,r+.4,lambda n,p:'team' if n[1]>.5 else 'armor2',.4).xf(Y(a)))
    T=base.child('turret1',(0,51.8,0))
    T.add(lathe([(-.8,9.),(0,9.),(.5,8.5)],['dark','armor2'],n=16,caps=(False,True)))
    head=[(-6.,-17.),(6.,-17.),(8.8,-11.),(8.8,1.5),(5.6,8.4),(-5.6,8.4),(-8.8,1.5),(-8.8,-11.)]
    T.add(gunhouse(head,0,9.6,top='team',side='armor',c=1.,sl=1.6))
    T.both(block(5.6,7.8,6.,16.4,-14.6,-5.6,'armor2',.6))                                    # hinge cheeks
    T.both(block(8.4,9.6,1.,7.,-12.,.5,'armor2',.5))                                        # side plates
    for z in(-15.2,-13.2): T.add(block(-4.,4.,8.8,9.9,z,z+1.,'heat',.2))
    B=T.child('barrel1',(0,13.7,-10.))
    B.add(lathe([(-6.4,2.6),(6.4,2.6)],['metal'],'x',10))
    sec=[(-4.4,-3.),(4.4,-3.),(5.,-.5),(4.,2.8),(-4.,2.8),(-5.,-.5)]
    B.add(stack(sec,[(-4.2,.8),(-3.,0),(29.,0)],lambda n,p:'team' if n[1]>.6 else('dark' if n[1]<-.5 else 'armor'),'z',(True,False)))
    B.add(stack(sec,[(29.,0),(30.,-.3),(41.6,-1.8),(42.8,-1.8)],lambda n,p:'armor2','z',(False,False)))   # the horn
    B.add(stack([(x*1.24,y*1.24) for x,y in sec],[(42.6,.5),(42.2,1.6)],'glowO','z',(False,True)))       # mouth, sunk in
    for z in range(3,24,4):                                                                 # radiator fins on the back
        B.add(block(-3.4,3.4,2.6,4.8,z,z+1.3,lambda n,p:'team' if n[1]>.5 else 'armor2',.3,'x'))
    B.add(box(-3.,3.,2.6,3.2,2.4,24.6,'glowO',('-y',)))
    B.both(block(4.6,5.8,-2.4,1.6,4.,26.,'armor2',.4))                                       # waveguides along the flanks
    for z in(31.,35.5): B.add(stack(sec,[(z,-.4),(z+1.6,-.6)],lambda n,p:'amber' if n[1]>-.5 else 'dark','z',(False,False)))
    B.child('flare1',(0,0,43.2))
    widen(base,(1.9, 1, 1.9)); widen(T,(1.6, 1.1, 1.15),True)                         # footprint cells are 16 elmos
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozinferno',radius=48.4,height=83.,mid=(0,37.,0),scale=SC,dirt_top=17)
