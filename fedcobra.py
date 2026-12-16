"""Cobra, Federation tier 2 fire support: a bird-legged gunship under a wide flared hood. A low snake head pokes out in front;
a burst plasma cannon sits low on the left of the hood, a four-tube rocket box rides a tall mast on the rear right so it lofts over everything."""
from kit import *
from legs import *
SC=.5
def build():
    H=46.; X=30.; base=Piece('pelvis',(0,H,0)); D=[]
    def sec(z,*h): return [(x,y,z) for x,y in h]+[(-x,y,z) for x,y in h[::-1]]
    base.add(block(-21,21,-7,6,-8,8,lambda n,c:'dark' if n[1]<-.3 else 'armor2',1.8,'x'))
    base.child('dirt',(0,-14,-8))
    biped(base,X,H,11,toes=3)
    T=base.child('torso',(0,0,0))
    def hm(n,c):
        if n[1]<-.3: return 'dark'
        if n[2]<-.7 or abs(n[0])>.8: return 'armor2'
        return 'armor'
    # ---- body core between the legs
    T.add(loft([sec(-26,(10,0),(14,4),(14,13)),sec(-12,(13,-7),(18,-1),(18,15)),sec(10,(13,-7),(18,-1),(18,15)),sec(22,(9,-3),(13,1),(13,14))],hm))
    # ---- the hood: three stepped armour layers per side, widest just behind the head, spade tail
    def hl(poly,yb,yt,top):
        return stack(ccw(poly),[(yb,1.6),(yb+.9,0),(yt-1,0),(yt,1.3)],lambda n,c:'dark' if n[1]<-.3 else(top if n[1]>.5 else 'armor2'),'y',(False,True))
    T.both(hl([(4,13),(14,20.5),(34,17),(45,12.5),(50,4),(48.5,-4),(38,-16),(25,-26),(15,-33),(9,-37),(4,-31)],16.4,19.6,'armor'))   # outer layer
    T.both(hl([(5,15),(14,18.5),(30,14),(39,9),(42.5,3),(41.5,-4),(32,-14),(20,-23),(10,-29),(5,-27)],19.6,22.6,'armor'))       # middle layer
    T.both(hl([(6,14.5),(13,15),(25,9.5),(31.5,3),(30.5,-6),(23,-14),(13,-20),(6,-21)],22.6,25.4,'team'))                  # top layer: the eye mark
    T.both(box(3,4.6,15,23,-30,16,'dark'))                                                    # dark trim along the spine gap
    # raised dark spine from neck to tail spike
    sp=lambda z,w,t:sec(z,(w,15.5),(w,t-1.9),(w*.5,t))
    T.add(loft([sp(-45,1.4,18.5),sp(-37,3.2,24.5),sp(-22,3.2,27.4),sp(9,3.2,27.4),sp(17,3,24.5),sp(23,2,19.5)],
               lambda n,c:'armor2' if abs(n[0])>.6 else 'dark'))
    # snake head: wedge snout under a brow, narrow neck behind
    def hs(z,xb,yb,xw,yw,xt,yt): return sec(z,(xb,yb),(xw,yw),(xt,yt))
    T.add(loft([hs(14,6,5,7.5,10,5,16),hs(27,8,2,11,9,7,20),hs(34,7.5,2,10,8,6,19),hs(45,4.5,3,6,7,3,12.5),hs(51,2,5,3,7,1.4,9)],
               lambda n,c:'dark' if n[1]<-.4 else('team' if n[1]>.55 and c[2]<40 else('armor' if n[1]>.2 else 'armor2'))))
    T.both(beam((4.5,19.4,24),(9.6,17.2,35.5),3,2.2,'armor2'))                                 # brow ridges
    T.both(block(8.6,10.4,12,14.4,30,35.5,'glow',.35,'x'))                                      # eyes
    T.both(block(2,3.6,1,4,42,48,'dark',.5))                                                     # fangs / sensors
    # tail exhausts under the hood
    T.add(block(-10,10,3,13,-34,-25,lambda n,c:'armor2' if n[1]<.5 else 'armor',1.5))
    T.both(lathe([(-36,2.6),(-31,2.6),(-31,1.8),(-33,1.4)],['metal','heat','heat'],'z',10).xf(t=(5.4,7.5,0)))
    def tm(n,c): return 'dark' if n[1]<-.3 else('team' if n[1]>.5 else 'armor' if abs(n[0])<.8 else 'armor2')
    # ---- turret 1: burst plasma cannon, low on the left front of the hood
    P1=(22,32,9)
    T.add(lathe([(18,9.4),(32,8.6)],['armor2'],n=8,caps=(False,True),phase=0),[(P1[0],0,P1[2])])
    T.add(lathe([(32.2,8.6),(32.2,9.8),(31,10.4)],['metal','amber'],n=20,caps=(False,True)),[(P1[0],0,P1[2])])
    R=T.child('turret1',P1)
    R.add(stack(ccw([(-8,-10),(8,-10),(9.5,-3),(7,8),(-7,8),(-9.5,-3)]),[(0,1.5),(1.5,0),(5,0),(6.5,1.2)],tm,'y'))
    for x in(-7.4,7.4): R.add(block(x-1.8,x+1.8,4,13,-5,4,tm,.9))
    B=R.child('barrel1',(0,9,0))
    B.add(lathe([(-9.2,2.2),(9.2,2.2)],['metal'],'x',10))
    B.add(stack([(-5,-4.2),(5,-4.2),(5,2.4),(3,4.6),(-3,4.6),(-5,2.4)],[(-7.5,1.2),(-6,0),(7,0),(8.5,1)],lambda n,c:'team' if n[1]>.5 else 'armor','z'))
    S=B.child('slide1',(0,0,0))
    S.add(lathe([(8,3.6),(12,3.6),(12,2.5),(28,2.3),(29,3.4),(34.5,3.4),(35.5,2.6),(35.5,1.6),(34,1.3)],
                ['metal','metal','armor2','metal','dark','metal','metal','glowO'],'z',10,(False,True)))
    for z in(14,18,22): S.add(lathe([(z,3.2),(z+2.2,3.2)],['glowO'],'z',10))
    S.add(box(-4.2,4.2,-1,1,29.5,33.5,'dark'))                                              # muzzle brake vanes
    S.child('flare1',(0,0,36.5))
    # ---- turret 2: rocket box on a tall mast, rear right; pivot at the back of the box so it lofts without sinking
    P2=(-22,41,-12)
    T.add(lathe([(18,9),(25,7),(38,5.4),(41,7.6)],['armor2','metal','armor2'],n=14,caps=(False,True)),[(P2[0],0,P2[2])])
    T.add(lathe([(41.2,6.4),(41.2,7.4),(40,8)],['metal','amber'],n=18,caps=(False,True)),[(P2[0],0,P2[2])])
    for x0,x1 in((-11,-17),(-33,-27)): T.add(beam((x0,21,-12),(x1,36,-12),2.6,2.6,'armor2'))   # mast braces
    R=T.child('turret2',P2)
    R.add(stack(ccw([(-6.5,-7),(6.5,-7),(8,0),(6.5,6),(-6.5,6),(-8,0)]),[(0,1.2),(1.2,0),(4,0),(5,1)],tm,'y'))
    for x in(-10.4,10.4): R.add(block(x-1.4,x+1.4,1,11,-4,4,tm,.7))
    R.add(box(-11.8,11.8,1,3.5,-4,4,'armor2'))
    B=R.child('barrel2',(0,8,0))
    B.add(lathe([(-11.8,2),(11.8,2)],['metal'],'x',10))
    B.add(stack([(-4,-2),(19,-2),(19,13.2),(3,13.2),(-4,7.6)],[(-8.6,1.2),(-7.4,0),(7.4,0),(8.6,1.2)],lambda n,c:'team' if n[1]>.5 or abs(n[0])>.7 else('dark' if n[1]<-.5 else 'armor'),'x'))
    B.both(slabon([(8.8,.6,-1),(8.8,.6,16),(8.8,10.6,16),(8.8,10.6,4)],1.,.5,'armor2'))
    TB=lathe([(18.4,2.9),(20.6,2.9),(20.6,2.1),(18,2.1)],['metal','metal','dark'],'z',10,(False,True))
    TP=[(-3.9,9.3,0),(3.9,9.3,0),(-3.9,1.9,0),(3.9,1.9,0)]
    B.add(TB,TP)
    B.add(box(-7,7,13,14.2,-1,12,'armor2'))                                                 # top rail
    for i,(x,y,_) in enumerate(TP): B.child('flare2_%d'%(i+1),(x,y,21.5))
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    d('vent','torso',(0,13,-29.5),(0,1,0),(0,0,1),7,4,False)
    d('text','barrel2',(9.8,5.6,7.5),(1,0,0),(0,1,0),8,5,False,text='04')
    return dict(root=base,decals=D,name='fedcobra',radius=37.,height=54.,mid=(0,27,0),scale=SC,dirt_top=26,palette=FED)
