"""Loz Annihilator, heavy beam battery: a giant scorpion. Low armoured body on eight tall legs, two great pincers reaching
forward, and the turret is its tail: a segmented sting that arches up over the back and carries a long red beam lance."""
from loz_def_kit import *
from bldkit import _look
SC=.75
def tailseg(p0,p1,r0,r1,mat='team',n=6):
    """one tail segment from p0 to p1 (3d), hex section, overlapping lip at the far end"""
    p0,p1=np.array(p0,float),np.array(p1,float); L=np.linalg.norm(p1-p0)
    s=stack(ngon(n,r0,0),[(0,r0*.3),(L*.12,0),(L*.75,(r0-r1)*.75),(L*.82,(r0-r1)*.75-r0*.12),(L,(r0-r1)+r0*.1)],
            lambda nn,p:'dark' if p[2]<L*.1 else(m_(mat,nn,p) if nn[1]>.4 else 'armor'),'z',(False,False))
    return s.xf(_look(p1-p0),p0)
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(ngon(8,26,22.5,.86,1.26),3.4,top='armor2',c=.8,foot=1.))
    # body: overlapping carapace plates from head to tail
    cs=[(-1.,0),(1.,0),(1.05,.5),(.8,.84),(.3,1.),(-.3,1.),(-.8,.84),(-1.05,.5)]
    for z0,z1,w,h,t in((-38,-24,9.,11.,3.),(-26,-11,18.,15.,0),(-13,3,20.5,16.,0),(1,16,20.,15.5,0),(14,29,17.,14.,0)):
        P=[(x*w,3+y*(h-3)) for x,y in cs]
        base.add(stack(P,[(z0,.5+t),(z0+1.,t),(z1-1.6,0),(z1-.4,-.6),(z1,.2)],lambda n,p:'dark' if n[1]<-.4 else('team' if n[1]>.9 and abs(p[0])<6.5 else('armor2' if abs(n[2])>.6 else 'armor')),'z'))
    for x in(-1,1):                                                                     # red vents on the flanks
        for z,w in((-18,18.),(-4,20.5),(9,20.)): base.add(block(x*(w+.2)-.9,x*(w+.2)+.9,5.,9.,z-3.,z+3.,lambda n,p:'glowR' if abs(n[0])>.8 else 'armor2',.3))
    # head plate with eyes
    base.add(stack([(-11,3),(11,3),(12,8),(8,12.5),(-8,12.5),(-12,8)],[(26,.4),(27,0),(33,1.4),(34,2.4)],lambda n,p:'dark' if n[1]<-.4 else('armor' if n[1]>.5 else 'armor2'),'z'))
    for x in(-4.5,4.5): base.add(lathe([(0,1.4),(.8,1.4),(1.2,.8)],['dark','glowR'],'y',6).xf(t=(x,12.,29.5)))
    # eight legs, knees above the body
    for s in(1,-1):
        for a,r,h in((50,31.,18.),(74,34.5,20.),(103,36.,21.),(134,35.,19.)):
            for p in claw(15.,r,h,5.,'armor','armor2'): base.add(p.xf(Y(s*a)))
    # pincers: arm, knuckle, heavy hand, curved fingers closing inwards
    for s in(1,-1):
        base.add(beam((s*10.,8.,25.),(s*22.,13.5,33.),5.,5.6,lambda n,p:'team' if n[1]>.4 else 'armor2'))
        base.add(lathe([(-3.2,3.8),(3.2,3.8)],['dark'],'x',8).xf(rot('y',-50*s),(s*22.,13.5,33.)))
        hand=stack([(-5.5,5.),(5.5,5.),(6.8,11.),(5.,17.),(-5.,17.),(-6.8,11.)],[(31.,.6),(32.,0),(41.,0),(43.,1.6)],lambda n,p:'team' if n[1]>.5 else('dark' if n[1]<-.4 else 'armor'),'z')
        base.add(hand.xf(t=(s*25.,0,0)))
        for p in((s*29.,12.,41.),(s*28.,12.,47.),(s*24.,12.5,52.),(s*18.5,12.,54.)),:
            for u,v in zip(p,p[1:]): base.add(beam(u,v,4.2-abs(v[2]-41)*.18,5.-abs(v[2]-41)*.2,lambda n,p:'armor' if n[1]>.4 else 'armor2',taper=.8))
        base.add(beam((s*21.,10.,41.),(s*17.,10.,47.),3.4,4.,lambda n,p:'armor2',taper=.45))                          # inner finger
    # turret: the tail, arching up behind and forward over the pivot
    T=base.child('turret1',(0,32.8,0))
    T.add(lathe([(-16.4,9.5),(-15.6,9.5),(-15.2,9.),(-14.8,7.8)],['dark','amber','armor2'],n=16,caps=(False,True)))
    path=[(0,-15.8,0),(0,-9.6,-.3),(0,-2.6,-4.6),(0,5.,-9.),(0,12.6,-10.),(0,19.4,-7.6),(0,24.4,-3.4)]
    rr=[7.6,7.0,6.4,5.8,5.2,4.6,4.2]
    for i in range(len(path)-1):
        T.add(tailseg(path[i],path[i+1],rr[i],rr[i+1],'team' if i%2==0 else 'armor2'))
    for i in(1,3,5): T.add(lathe([(-.6,rr[i]*.86),(.6,rr[i]*.86)],['glowR'],'z',6,(False,False)).xf(_look(np.subtract(path[i+1],path[i])),path[i]))
    B=T.child('barrel1',(0,25.7,0))
    # sting bulb round the hinge
    B.add(lathe([(-4.6,3.),(4.6,3.)],['metal'],'x',10))
    bulb=[(-21.,0.),(-20.,1.2),(-15.,4.2),(-13.,6.4),(-8.,7.6),(0,7.8),(6.,6.8),(11.,5.)]
    B.add(lathe([(z,r) for z,r in bulb]+[(12.,3.4)],['dark','metal','armor2','team','team','team','armor','armor2'],'z',8,(False,True),phase=0,smooth=False).xf(t=(0,6.5,0)))
    for z in(-10.,-4.,2.): B.add(lathe([(z,7.9),(z+1.6,7.9)],['glowR'],'z',8,(False,False),phase=0).xf(t=(0,6.5,0)))
    B.both(block(6.8,8.6,2.,10.,-9.,5.,'armor2',.6))
    # the lance
    B.add(lathe([(11.,3.4),(18.,3.4),(18.,2.5),(46.,2.2)],['armor2','armor2','metal'],'z',10,(False,False)).xf(t=(0,7.5,0)))
    for z in(14.,26.,36.): B.add(stack(ngon(6,4.0,0),[(z,.3),(z+.5,0),(z+3.,0),(z+3.5,.3)],lambda n,p:'team' if n[1]>.5 else 'armor2','z',(True,True)).xf(t=(0,7.5,0)))
    for z in(20.,31.,41.): B.add(lathe([(z,2.8),(z+1.2,2.8)],['glowR'],'z',10,(True,True)).xf(t=(0,7.5,0)))
    B.add(lathe([(46.,3.),(47.,4.),(52.,4.),(52.,2.8),(50.,2.)],['armor2','armor','metal','glowR'],'z',10,(False,True)).xf(t=(0,7.5,0)))
    for a in(0,120,240):                                                               # three focusing prongs
        B.add(beam((0,4.2,50.),(0,2.2,58.8),1.6,2.,lambda n,p:'armor' if n[1]>.3 else 'armor2',taper=.5).xf(rot('z',a),(0,7.5,0)))
    B.add(lathe([(52.,1.2),(57.,1.2),(58.,0)],['glowR','glowR'],'z',8).xf(t=(0,7.5,0)))
    B.child('flare1',(0,7.5,60.1))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozannihilator',radius=47.,height=77.,mid=(0,35.4,0),scale=SC,dirt_top=14)
