"""Titan, Loz tier 3 gunship transport: a flying fortress. A great octagonal ring with a big down-facing lift fan at each
corner, a prow with compound eyes, a forked stern, swallow-tail outriggers port and starboard. Inside the ring a square
battle frame with a gun bastion at each corner (one heat-ray ball above, one below), cardinal spokes to the ring, a central
keep with two more balls in cups at its flanks. The belly under the keep is open, four great hooks round it.
Modelled in elmos (lozairkit.scaled). Pieces: base > link, turretball1..10, engine1..8, wingtiplf > wingtiplr, wingtiprf > wingtiprr"""
from lozairkit import *
K=.8
def build():
    base=Piece('base',(0,0,0)); D=[]; d=deco(D)
    def hm(n,c):
        if n[1]<-.3: return 'armor2'
        if n[1]>.8: return 'armor'
        return 'armor2'
    def tm(n,c):
        if n[1]<-.3: return 'armor2'
        if n[1]>.8: return 'team'
        return 'armor2'
    RR=40.7; az=lambda a,r:np.array([np.sin(np.radians(a))*r,np.cos(np.radians(a))*r])
    # ---------------- the ring: eight girders between the corner fans
    FRr=7.0
    for k in range(8):
        a0,a1=22.5+45*k,67.5+45*k; p0,p1=az(a0,RR),az(a1,RR); e=(p1-p0)/np.linalg.norm(p1-p0); q0,q1=p0+e*7.6,p1-e*7.6
        m=az((a0+a1)/2,1); w=3.4
        poly=ccw([q0-m*w,q1-m*w,q1+m*w,q0+m*w])
        base.add(stack(poly,[(9.2,.5),(9.9,0),(13.0,0),(14.2,[.8,1.2,.8,1.2])],tm,'y'))
        o0,o1=q0+m*w,q1+m*w
        base.add(slabon([(o0[0],10.3,o0[1]),(o1[0],10.3,o1[1]),(o1[0],12.6,o1[1]),(o0[0],12.6,o0[1])],.45,.25,'armor2'))
    fB=fan(FRr,6.4,7,n=14)
    for k in range(8):
        p=az(22.5+45*k,RR); addall(base,fB,[(p[0],7.6,p[1])])
    # ---------------- outriggers: swallow tails port and starboard
    FB=[(42.5,1.6),(55,7.6),(65.4,11.6),(64.6,15.0),(62.6,16.4),(55,14.4),(42.5,9.4)]
    for bl in(ccw(FB),ccw([(x,-z) for x,z in FB])):
        base.both(stack(bl,[(12.0,.4),(12.5,0),(13.6,0),(14.3,.5)],tm,'y'))
    base.both(block(40,47,11.2,14.6,-9.5,9.5,'armor2',.6,'x'))
    RG=[(44,4.4),(62.4,13.2),(62.0,14.2),(44,5.8)]
    for q in(RG,[(x,-z) for x,z in RG]): base.both(stack(ccw(q),[(14.2,.1),(14.3,0),(14.8,0),(15.1,.2)],'armor2','y',(False,True)))
    base.both(block(63.4,64.6,13.0,14.2,11.6,13.8,'glow',.15,'x')); base.both(block(63.4,64.6,13.0,14.2,-13.8,-11.6,'glow',.15,'x'))
    # ---------------- prow: wedge head with compound eyes and two mandibles
    def sec(z,*h): return [(x,y,z) for x,y in h]+[(-x,y,z) for x,y in h[::-1]]
    base.add(loft([sec(41.5,(5.5,8.6),(8.0,10.0),(8.0,15.6),(5.0,17.8)),sec(48,(4.8,9.0),(7.0,10.4),(7.0,15.4),(4.4,17.2)),
                   sec(55,(2.6,10.2),(4.0,11.2),(4.0,14.4),(2.2,15.4))],hm))
    eye=lathe([(0,3.0),(1.0,2.9),(2.0,2.3),(2.7,1.3),(3.0,0)],['glowB']*4,'x',14,(False,False))
    base.add(eye.xf(t=(6.4,13.2,47.6))); base.add(eye.mirror().xf(t=(-6.4,13.2,47.6)))
    MD=ccw([(2.0,52),(4.6,52),(4.0,56.5),(1.6,60.4),(-.6,60.8),(1.0,57.4)])
    base.both(stack(MD,[(10.8,.3),(11.3,0),(13.0,0),(13.5,[.4]*6)],tm,'y'))
    base.add(slabon([(-2.2,17.8,41.6),(2.2,17.8,41.6),(1.6,15.9,52.4),(-1.6,15.9,52.4)],.4,.2,'team','armor2'))
    base.add(block(-1.6,1.6,12.0,13.0,54.8,55.6,'glow',.2,'x'))
    # ---------------- stern: twin spikes with heat vents
    ST=ccw([(1.0,-40.5),(9.0,-40.5),(8.0,-50),(4.8,-59.4),(3.4,-52)])
    base.both(stack(ST,[(9.6,.4),(10.2,0),(13.2,0),(14.0,[.6]*5)],tm,'y'))
    base.add(stack(ccw([(-3,-40.5),(3,-40.5),(2,-46),(-2,-46)]),[(10.4,.3),(10.9,0),(15.0,0),(15.6,.5)],hm,'y'))
    base.both(block(4.6,7.6,10.6,12.6,-50.6,-49.6,'heat',.25,'z'))
    # ---------------- cardinal spokes from the keep to the ring (low), carrying the battle frame
    for a in(0,90,180,270):
        R=rot('y',a)
        sp=stack(ccw([(-2.4,4.6),(2.4,4.6),(2.0,37.8),(-2.0,37.8)]),[(9.6,.4),(10.2,0),(12.9,0),(13.5,.5)],hm,'y')
        base.add(sp.xf(R))
        base.add(block(-2.6,2.6,13.2,15.6,13.6,16.4,'armor2',.4,'z').xf(R))                     # pylon under the frame
        base.add(slabon([(-1.6,13.5,18),(1.6,13.5,18),(1.4,13.5,36),(-1.4,13.5,36)],.3,.2,'team','armor2').xf(R))
        hk=[beam((0,10,12.0),(0,4.4,9.6),2.2,1.8,'armor2',up=(1,0,0)),beam((0,4.4,9.6),(0,2.0,7.6),1.6,1.4,'dark',up=(1,0,0),taper=.6),
            lathe([(-1.4,1.3),(1.4,1.3)],['amber'],'x',10).xf(t=(0,4.4,9.6))]
        for p in hk: base.add(p.xf(R))
    # ---------------- diagonal struts from the bastions to the ring
    for sx,sz in((1,1),(-1,1),(1,-1),(-1,-1)):
        a=np.degrees(np.arctan2(sx,sz)); R=rot('y',a)
        base.add(stack(ccw([(-1.8,26.4),(1.8,26.4),(1.6,35.4),(-1.6,35.4)]),[(13.8,.3),(14.3,0),(16.4,0),(17.0,.4)],hm,'y').xf(R))
    # ---------------- battle frame: square of girders between the bastion platforms
    BX,BZ=15.6,15.0
    fr=lambda a,b,c,e:stack(ccw([(a,c),(b,c),(b,e),(a,e)]),[(15.4,.3),(15.8,0),(16.6,0),(17.0,.4)],tm,'y')
    base.both(fr(BX-1.8,BX+1.8,-BZ+5.4,BZ-5.4)); base.add(fr(-BX+5.4,BX-5.4,BZ-1.8,BZ+1.8)); base.add(fr(-BX+5.4,BX-5.4,-BZ-1.8,-BZ+1.8))
    plat=stack([(5.6*np.cos(t),5.6*np.sin(t)) for t in np.radians(np.arange(22.5,360,45))],[(15.4,.5),(15.9,0),(16.7,0),(17.1,.6)],hm,'y')
    ryU=lathe([(17.0,4.0),(17.35,4.0),(17.5,3.2)],['amber','metal'],'y',10,(False,True))
    ryL=lathe([(14.6,3.0),(15.45,4.0)],['armor2'],'y',10,(False,False))
    for sx in(1,-1):
        for sz in(1,-1):
            base.add(plat,[(sx*BX,0,sz*BZ)]); base.add(ryU,[(sx*BX,0,sz*BZ)]); base.add(ryL,[(sx*BX,0,sz*BZ)])
    # ---------------- keep: octagonal tower, team band, a crown of fins, glowing eye on top; a tractor emitter below
    oc=lambda r:[(r*np.cos(t),r*np.sin(t)) for t in np.radians(np.arange(22.5,360,45))]
    base.add(stack(oc(5.4),[(8.0,1.4),(9.0,0),(17,0),(18,.6),(22.5,1.4),(24.2,2.6)],lambda n,c:'armor2' if n[1]<-.3 else('team' if 17.5<c[1]<22.6 and abs(n[1])<.9 else 'armor' if n[1]>.5 else 'armor2'),'y'))
    base.add(lathe([(24.0,1.6),(24.6,1.3),(24.9,0)],['glow','glow'],'y',10,(False,False)))
    for a in(0,90,180,270):
        base.add(stack(ccw([(-.5,4.0),(.5,4.0),(.4,7.0),(-.4,7.0)]),[(17,0),(20.5,0),(22.5,[0,0,1.2,1.2])],lambda n,c:'armor2','y',(False,True)).xf(rot('y',a+45)))
    base.add(lathe([(7.4,0),(7.6,2.6),(8.1,3.6)],['glow','metal'],'y',12,(False,False)))
    cup=lathe([(11.4,1.0),(12.3,2.5),(13.0,2.7)],['armor2','amber'],'y',12,(False,True))
    for x,z in((6.8,-6.7),(-6.8,6.7)):
        base.add(cup,[(x,0,z)])
        q=nrm(np.array([x,0,z]))
        base.add(beam(tuple(q*4.6+[0,11.6,0]),tuple(q*8.5+[0,11.6,0]),2.0,1.4,'armor2'))
    # ---------------- turret balls with heat rays
    br=3.5; BP=ball(br,n=10)+heatbarrel(br,4.6,n=8)
    TB=[(15.6,11.8,15.0),(-15.6,11.8,15.0),(-15.6,11.8,-15.0),(15.6,11.8,-15.0),(15.6,20.7,15.0),(-15.6,20.7,15.0),(-15.6,20.7,-15.0),(15.6,20.7,-15.0),(6.8,16.0,-6.7),(-6.8,16.0,6.7)]
    for i,o in enumerate(TB):
        t=base.child('turretball%d'%(i+1),o)
        for p in BP: t.add(p)
    base.child('link',(0,7.0,0))
    for i,a in enumerate((67.5,112.5,-67.5,-112.5,22.5,-22.5,157.5,-157.5)):
        p=az(a,RR); base.child('engine%d'%(i+1),(p[0],7.5,p[1]))
    l=base.child('wingtiplf',(65.4,14.0,13.0)); l.child('wingtiplr',(0,0,-26.0))
    r=base.child('wingtiprf',(-65.4,14.0,13.0)); r.child('wingtiprr',(0,0,-26.0))
    root,D=scaled(base,D,1/K)
    return dict(root=root,decals=D,name='loztitan',radius=66.8,height=25.,mid=(0,7.2,0),scale=K,dirt_top=0)
