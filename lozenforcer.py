"""Enforcer, Loz frigate: an armoured water beetle. Two pincer bows with open water between them, a ribbed back,
long railgun on the stern turret that shoots past a small double-barrelled lightning mount."""
from shipkit import *
SC=.36; WL=1.2
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    def top(n,p): return 'armor'
    # main body, broad and blunt
    base.add(hull([(-32,9.5,8.8,6,8.6,1),(-29,12.2,11.4,8,9.4,.2),(-12,13,12.2,8.5,10,0),(3,12.2,11.4,8,10,0),(10,9.8,9.2,6.5,9.2,.6)],WL,deck='armor',side='armor',boot='armor2'))
    # pincer bows
    for s in(1,-1):
        def R(z,xc,w,dy,ky): return (z,w,w*.86,w*.5,dy,ky)
        P=[(2,9.6,3.6,8.8,.3),(13,9.8,4.0,9.2,.2),(22,9.5,3.5,9.4,.5),(29,8,2.3,8.8,1.4),(33.5,6.2,.5,7.6,2.8)]
        secs=[]
        for z,xc,w,dy,ky in P:
            h=hull([(z,w,w*.86,w*.5,dy,ky),(z+1,w,w*.86,w*.5,dy,ky)],WL,x=0,c=.8)
            secs.append((z,xc,w,dy,ky))
        st=[]
        for z,xc,w,dy,ky in secs:
            c=min(1.2,w*.5); k=WL+.9; sb=w*.9
            r=[(w*.5,ky),(w*.86,WL),(sb,k),(w,dy-c),(w-c,dy)]
            st.append([(s*xc+a,b,z) for a,b in r]+[(s*xc-a,b,z) for a,b in r[::-1]])
        base.add(loft(st,lambda n,p:'dark' if p[1]<WL+.02 else('armor2' if p[1]<WL+.9 and abs(n[1])<.8 else('team' if n[1]>.4 else 'armor'))))
    base.add(block(-4.5,4.5,2,7.4,9,12.4,'armor2',.8)); base.add(block(-3.4,3.4,4.4,5.6,12.2,12.9,'glow',.25))
    # ribs: armour hoops over the back, each a little wider than the hull, gaps between them
    for z,w,m in((-26.5,14.6,'team'),(-17.2,15.4,'armor2'),(-8,15.2,'team'),(1.2,14.2,'armor2')):
        o=[(-w,3.6),(-w+1.2,3.2),(-w+1.5,9.2),(-8.2,10.2),(-8.2,11.4),(-w+2.2,11.2),(-w,9.4)]
        base.both(stack([(-a,b) for a,b in o],[(z-2.5,.35),(z-2.1,0),(z+2.1,0),(z+2.5,.35)],lambda n,c,m=m:m if n[1]>.2 else('armor' if n[0]>.5 else 'armor2'),'z'))
    # stern: engine block and drives
    base.add(tower([(-6.5,-31),(6.5,-31),(7.5,-27),(7.5,-24.4),(-7.5,-24.4),(-7.5,-27)],8.6,12,(.9,.3,0),top='armor2',side='armor2'))
    base.both(slabon([(1.,12.05,-29.6),(5.,12.05,-29.6),(5.4,12.05,-26),(1.,12.05,-26)],.3,.12,'heatgrille'))
    base.both(waterjet(4.6,4.6,-33.6,1.9))
    # bridge: low cab with compound windows, sits between the guns' arcs on the port rib
    base.add(tower([(-13,-8),(-8.8,-8),(-8.2,-4.5),(-9.4,-1.6),(-12,-1.6),(-13.2,-4.5)],10,13.2,(.5,-.4,0),top='team',side='armor',band=(11.3,12.4),c=.4))
    # 1: railgun
    Z=-15.2; base.add(ring(6.4,.8,).xf(t=(0,9.9,Z)))
    T=base.child('turret1',(0,10.6,Z))
    T.add(gunhouse([(-4.6,-8.2),(4.6,-8.2),(6.8,-5),(7,1.5),(4.8,6),(-4.8,6),(-7,1.5),(-6.8,-5)],0,6.2,top=lambda n,p:'team',side='armor',c=1.,sl=1.6))
    T.both(block(5.,7.2,2.2,6.8,-6.5,1.5,'armor2',.6)); T.add(block(-2.6,2.6,5.8,7.4,-7.2,-3.4,'armor2',.5))
    B=T.child('barrel1',(0,5.6,1.)); B.add(lathe([(-3.6,1.5),(3.6,1.5)],['metal'],'x',10))
    B.add(stack([(-2.4,-1.7),(2.4,-1.7),(2.6,0),(2,2.4),(-2,2.4),(-2.6,0)],[(-4,.8),(-3,0),(7,0),(8.4,.6)],'armor2','z'))
    S=B.child('slide1',(0,0,0)); L=28.
    S.both(stack([(.55,-1.25),(1.65,-1.25),(1.9,0),(1.5,1.35),(.55,1.35)],[(7,0),(L-2,0),(L,[0,.2,.5,.2,0])],'metal','z',(False,True)))
    S.add(box(-.55,.55,-.5,.6,7,L-.6,'rail',('-z',))); S.add(box(-.8,.8,-1.4,-.5,7,L-2,'dark',('-z','+y')))
    cl=stack([(-1.9,-1.8),(1.9,-1.8),(2.5,0),(1.9,2),(-1.9,2),(-2.5,0)],[(0,.25),(.3,0),(1.5,0),(1.8,.25)],lambda n,c:'team' if n[1]>.3 else 'armor2','z')
    S.add(cl,[(0,0,z) for z in(11,16,21)]); S.add(stack([(-2.,-1.9),(2.,-1.9),(2.6,0),(2.,2.1),(-2.,2.1),(-2.6,0)],[(L-3.2,.3),(L-2.8,0),(L-1.,0)],lambda n,c:'amber' if abs(n[2])<.5 else 'armor2','z'))
    S.child('flare1',(0,0,L+.4))
    # 2: anti-air lightning mount
    X,Z=6.6,3.6; base.add(ring(3.7,.6).xf(t=(X,9.9,Z)))
    T=base.child('turret2',(X,10.4,Z)); T.add(gunhouse([(-2.6,-2.6),(2.6,-2.6),(3.2,0),(2.4,2.4),(-2.4,2.4),(-3.2,0)],0,2.2,'armor2','armor2',.4,.4))
    T.both(block(2.2,3.3,1.2,4.2,-1.6,1.2,'team',.35)); B=T.child('barrel2',(0,3.,0)); B.add(lathe([(-2.3,.9),(2.3,.9)],['metal'],'x',8)); B.add(block(-1.9,1.9,-.9,1.1,-2.4,3.,'armor',.4))
    g=lathe([(2.8,.62),(6,.62),(6,.42),(12.4,.42),(12.4,.8),(13.6,.8),(13.6,.5),(13,.3)],['armor2','armor2','metal','dark','dark','metal','glowO'],'z',8,(False,True)); B.add(g,[(-1.05,0,0),(1.05,0,0)])
    for z in(7.4,9.4): B.add(lathe([(z,.72),(z+.8,.72)],['glowO'],'z',8),[(-1.05,0,0),(1.05,0,0)])
    B.child('flare2_1',(1.05,0,13.9)); B.child('flare2_2',(-1.05,0,13.9))
    base.add(lathe([(8.8,.3),(17.5,.12)],['dark'],n=6).xf(t=(-13.2,0,-29.6)))
    base.child('wake',(0,0,-32))
    for x in(9.7,-9.7): d('text','base',(x,9.3,18),(0,1,0),(0,0,1),4.4,3.4,False,text='E4')
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozenforcer',radius=36.506,height=25.,mid=(0,4.012,0),scale=SC,dirt_top=0)
