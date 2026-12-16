"""Federation commander, five tiers from one design: tier(0) is the starting unit, tier(1..4) its upgrades.
A hunched heavy biped: broad chest, high square shoulders, the command head sunk between them with a team crest.
Right shoulder (-x): the red disruption cannon on its own turret. Left shoulder (+x): the nano turret, one prong per tier plus one.
Every tier adds masses: 1 pauldrons and chest plates, 2 back reactor and hip skirts, 3 rear crest fins and knee guards, 4 crown, spikes, gun shroud."""
from kit import *
from legs import *

def nanoarm(k):
    """one nano arm, pivot at the origin, tip at z=16k (the nanopoint). Shared with the Lifter."""
    arm=[lathe([(-2.6*k,1.9*k),(2.6*k,1.9*k)],['amber'],'x',12,(True,True)),
         stack([(-1.9*k,-1.5*k),(1.9*k,-1.5*k),(2.3*k,0),(1.5*k,1.7*k),(-1.5*k,1.7*k),(-2.3*k,0)],[(.6*k,0),(6*k,0),(6.6*k,.4*k)],lambda n,c:'team' if n[1]>.8 else 'armor','z'),
         lathe([(6*k,2.1*k),(6.8*k,3.2*k),(8.8*k,3.2*k),(9.4*k,2.6*k)],['armor2','metal','armor2','dark'],'z',12,(False,True)),
         lathe([(9.2*k,2.0*k),(10.6*k,2.2*k),(12*k,1.6*k),(12.8*k,0)],['glow','glow','glow'],'z',12,(False,False))]
    for a in(62,-62,180):
        r=rot('z',a); arm.append(beam((0,2.8*k,7.6*k),(0,4.0*k,11.4*k),1.8*k,1.1*k,'armor').xf(r)); arm.append(beam((0,4.05*k,11.1*k),(0,2.1*k,15.2*k),1.6*k,1.*k,'armor2',taper=.5).xf(r))
    return arm

def nanorack(P,n,k,y,z,s):
    """n arms side by side on piece P, pivots at height y, z; spacing s. Adds nanoarmN/nanopointN."""
    arm=nanoarm(k)
    for i in range(n):
        x=(i-(n-1)/2)*s; A=P.child('nanoarm%d'%(i+1),(x,y,z))
        for p in arm: A.add(p)
        A.child('nanopoint%d'%(i+1),(0,0,16*k))
    w=(n-1)/2*s+2.8*k
    P.add(lathe([(-w-1.2*k,1.3*k),(w+1.2*k,1.3*k)],['metal'],'x',10,(True,True)).xf(t=(0,y,z)))

SCs=[.45,.55,.65,.75,.85]; HIP=[18,24,29,36,45]; HX=[9,12,19,24,30]
G=[1,1.05,1.12,1.18,1.28]; YS=[39,45,54,60,65]

def tier(t):
    SC=SCs[t]; H=HIP[t]/SC; X=HX[t]/SC; g=G[t]; Ys=YS[t]; D=[]
    base=Piece('pelvis',(0,H,0)); W=H*[.29,.3,.34,.36,.38][t]; hv=[.4,.5,.65,.8,1.][t]; PZ=4.5*g
    def hm(n,c):
        if n[1]<-.5: return 'dark'
        if n[1]>.6 or n[2]>.55: return 'armor'
        return 'armor2'
    # ================= pelvis: a dark block between the hip joints
    px=X-W*.55
    base.add(block(-px,px,-6,6,-8,8,lambda n,c:'dark' if n[1]<-.3 else 'armor2',1.5,'x'))
    base.add(lathe([(5.5,7.),(9,6.),(12,7.5)],['metal','dark'],n=14,caps=(False,False)))
    base.child('dirt',(0,-H+3,-6))
    biped(base,X,H,W,True,3,hv)
    for th in base.children:                                                 # ankle drum no bigger than the ankle height, so it stays above ground
        if th.name in('lthigh','rthigh'):
            F=th.children[0].children[0]; F.items[0]=(xjoint(min(W*(1+.35*hv)*.36,.11*H*.92),W*.46),F.items[0][1])
    T=base.child('torso',(0,0,0))
    # ================= chest: waist flaring into a broad chest, top below the shoulders
    U=[(.45,1),(1,.55),(1,-.5),(.62,-1),(-.62,-1),(-1,-.5),(-1,.55),(-.45,1)]
    ring=lambda y,hx,hz,dz=0:[(x*hx,y,z*hz+dz) for x,z in U]
    yc=Ys-10
    yw=13+(yc-19)*.3
    RG=[ring(7,12,10),ring(yw,15*g,11*g),ring(yw+4,21*g,14*g),ring(yc-6,26*g,16*g,1),ring(yc,23*g,14.5*g,1)]
    T.add(loft(RG,hm))
    T.both(slabon([(9*g,yc,-6*g),(17*g,yc,-6*g),(17*g,yc,11*g),(9*g,yc,13*g)],1.,.4,'team','armor2'))
    def fp(i,r0,r1,m=.12):                                                 # armour plate on loft face i between rings r0 and r1
        A,B=np.array(RG[r0][i]),np.array(RG[r0][(i+1)%8]); C,Dd=np.array(RG[r1][(i+1)%8]),np.array(RG[r1][i])
        q=np.array([A,B,C,Dd]); o=q.mean(0); return [tuple(o+(p-o)*(1-m)) for p in q]
    T.add(slabon(fp(0,2,3),1.1,.45,'team','armor2')); T.add(slabon(fp(6,2,3),1.1,.45,'team','armor2'))
    T.add(slabon(fp(7,2,3,.2),1.,.4,'armor','armor2'))
    if t>1:
        for i in(1,5): T.add(slabon(fp(i,1,2,.15),1.,.4,'armor','armor2'))
    # ================= shoulders: square blocks carrying the two turrets
    dx=max(0,X+W*.62+4.6*g-32*g); Xs=30*g+dx*.8
    sh=lambda n,c:'dark' if n[1]<-.3 else('armor' if n[1]>.6 else('team' if n[1]>.2 else 'armor2'))
    for s in(1,-1):
        T.add(stack(ccw([(s*18*g,-12*g),(s*(40*g+dx),-12*g),(s*(41*g+dx),-6*g),(s*(40*g+dx),10*g),(s*(34*g+dx),13*g),(s*18*g,13*g)]),[(Ys-14,[3.5,4,5,4,3.5,3.5]),(Ys-9,0),(Ys-2.2,0),(Ys,[1.6,1.6,1.6,2.2,1.6,1.6])],sh,'y'))
        T.add(lathe([(Ys-.2,9*g),(Ys+.6,9*g),(Ys+PZ-.8,7.6*g),(Ys+PZ-.6,10*g),(Ys+PZ+.4,10*g),(Ys+PZ+.4,9.2*g)],['armor2','armor2','dark','amber','amber'],n=24,caps=(False,False)).xf(t=(s*Xs,0,0)))
    # ================= arms hanging under the shoulders: elbow drum, armoured forearm, fist
    ex=32*g+dx; ey=Ys-17
    for sx in(1,-1):
        T.add(lathe([(-4*g,3.4*g),(4*g,3.4*g)],['amber'],'x',12,(True,True)).xf(t=(sx*ex,ey,-2*g)))
        fa=loft([[(sx*ex+x*sx,ey+y,-2*g+z) for x,y,z in r] for r in(
            [(-3.6*g,0,-3.4*g),(3.6*g,0,-3.4*g),(3.6*g,0,3.2*g),(-3.6*g,0,3.2*g)],
            [(-4.2*g,-9*g,0),(4.4*g,-9*g,0),(4.4*g,-7*g,8*g),(-4.2*g,-7*g,8*g)],
            [(-3.4*g,-12*g,3*g),(3.4*g,-12*g,3*g),(3.4*g,-11*g,9*g),(-3.4*g,-11*g,9*g)])],
            lambda n,c:'dark' if n[1]<-.6 else('team' if n[2]>.5 and n[1]>-.2 else 'armor' if n[1]>.3 else 'armor2'))
        T.add(fa)
        T.add(block(sx*ex-3*g,sx*ex+3*g,ey-15*g,ey-11*g,-.5*g,6*g,lambda n,c:'dark' if n[1]<-.3 else 'armor2',.8*g))
    # ================= the command head, sunk between the shoulders, and its crest
    ht=Ys-1.5
    hs=[1,1,1.1,1.15,1.2][t]; hr=lambda y,a,zb,b,zm,c,zf:[(-a*hs,y,zb),(a*hs,y,zb),(b*hs,y,zm),(c*hs,y,zf+(hs-1)*8*g),(-c*hs,y,zf+(hs-1)*8*g),(-b*hs,y,zm)]
    H0=hr(yc-10,6*g,5*g,7.5*g,14*g,4.5*g,21*g); H1=hr(ht-4.5,7*g,5*g,8.6*g,15*g,5*g,25*g); H2=hr(ht,5.5*g,6*g,6.5*g,13*g,3.4*g,19*g)
    T.add(loft([H0,H1,H2],lambda n,c:'dark' if n[1]<-.3 else('team' if n[1]>.8 else 'armor2')))
    o8=(hs-1)*8*g
    T.add(block(-5.2*g*hs,5.2*g*hs,ht-7,ht-5.4,22*g+o8,25.3*g+o8,'glowR',.35*g,'x'))
    T.add(block(-6*g*hs,6*g*hs,ht-5.4,ht-4.6,22*g+o8,25.6*g+o8,'armor2',.3*g,'x'))
    cr=ccw([(ht-1,22*g),(ht+.8*g if t<2 else ht+1.2,17*g),(ht+.8 if t<2 else ht+1.4,2*g),(ht-1,1*g)])
    cw=[.9,1,1.1,1.2,1.3][t]*g
    T.add(stack([(z,y) for y,z in cr],[(-cw,.3),(-cw+.3,0),(cw-.3,0),(cw,.3)],lambda n,c:'armor' if n[1]>.3 else 'team','x'))
    if t>3:                                                                  # crown: two swept horns
        for s in(1,-1):
            T.add(beam((s*5.5*g,ht-1.5,14*g),(s*8.5*g,ht-.4,3*g),1.6*g,1.3*g,'armor2',taper=.45))
    # ================= back: power pack; reactor from tier 2
    T.add(block(-10*g,10*g,yc-18,yc-2,-19*g,-13*g,lambda n,c:'armor2' if n[1]<.6 else 'armor',1.2*g))
    T.both(block(3*g,8*g,yc-6,yc-2.6,-19.6*g,-18.6*g,'heat',.3,'x'))
    if t>1:
        R=6.2*g; zr=-20*g
        T.add(lathe([(0,R),(1.5*g,R+.8*g),(3*g,R+.8*g),(3.4*g,R),(5.6*g,R),(5.6*g,R+.8*g),(7.2*g,R+.8*g),(8.4*g,R-1.5*g),(8.4*g,0)],
                    ['armor2','metal','armor2','glow','armor2','metal','armor2','dark'],'z',16,(False,False)).xf(rot('y',180),(0,yc-9,-17*g)))
        for s in(1,-1): T.add(block(s*R-1.2*g,s*R+1.2*g,yc-16,yc-3,-26*g,-18*g,'armor2',.5*g))
    # ================= hip skirts (tier 2+) beside the waist, outside the thigh swing
    if t>1:
        for s in(1,-1):
            T.add(slabon([(s*9*g,6,12*g),(s*9*g,6,4*g),(s*9*g,16,5*g),(s*9*g,16,13*g)],1.4,.5,'armor','armor2'))
    # ================= pauldrons (tier 1+), outside the shoulders, low enough for the gun to pass over
    if True:
        pd=ccw([(-13*g,Ys-1),(9*g,Ys-1),(14*g,Ys-6),(12*g,Ys-17),(-12*g,Ys-17),(-14*g,Ys-9)])
        pa=[(z,y) for z,y in pd]
        lv=[(41*g+dx,0),(43*g+dx,0),(44.4*g+dx,[1.2]*6)] if t==0 else [(41*g+dx,0),(44*g+dx,0),(46*g+dx,[1.5]*6)] if t<3 else [(41*g+dx,0),(45*g+dx,0),(47.5*g+dx,[1.8]*6)]
        p=stack(pa,lv,lambda n,c:'dark' if n[1]<-.3 else('team' if n[0]>.5 or n[1]>.5 else 'armor2'),'x',(False,True))
        T.add(p); T.add(p.mirror())
        if t>2:
            for z in(-6*g,2*g):
                s=block(44*g+dx,47*g+dx,Ys-15,Ys-11,z,z+3*g,'armor2',.4,'x'); T.add(s); T.add(s.mirror())
        if t>3:                                                              # spikes on the pauldrons
            for s in(1,-1):
                T.add(beam((s*(46*g+dx),Ys-3,-8*g),(s*(51*g+dx),Ys-1,-15*g),2.4*g,2.0*g,'armor2',taper=.3))
    # ================= rear crest fins (tier 3+), behind the reach of both turrets
    if t>2:
        fz=-27*g
        T.add(block(-3*g,3*g,yc-16,yc-6,-26*g,-16*g,'armor2',.6*g))
        for s in([1,-1] if t>3 else [0]):
            fin=ccw([(-20*g,yc-16),(-30*g,yc-16),(-37*g,yc+(14 if t>3 else 12)*g),(-33*g,yc+(16 if t>3 else 14)*g),(-25*g,yc)])
            x0=s*4*g
            T.add(stack(fin,[(x0-1.4*g,.3),(x0-1*g,0),(x0+1*g,0),(x0+1.4*g,.3)],lambda n,c:'team' if abs(n[0])>.5 else 'armor2','x'))
    # ================= knee guards on the legs (tier 3+)
    if t>2:
        for nm in('lleg','rleg'):
            L=[c for c in base.children if c.name==nm[0]+'thigh'][0].children[0]
            L.add(block(-W*.42,W*.42,-W*.25,W*.85,W*.3,W*.85,lambda n,c:'team' if n[1]>.4 else 'armor',W*.12))
    # ================= the disruption cannon on the right shoulder
    R1=T.child('turret1',(-Xs,Ys+PZ+.4,0)); rb=[3.4,3.8,4.2,4.6,5][t]; L=[34,38,42,46,50][t]; by=8.5*g+rb-3.2
    R1.add(stack(ccw([(-8*g,-10*g),(8*g,-10*g),(9.4*g,-3*g),(7*g,6.5*g),(-7*g,6.5*g),(-9.4*g,-3*g)]),[(0,.8),(.8,0),(4.4*g,0),(5.6*g,[1.]*6)],
                 lambda n,c:'dark' if n[1]<-.3 else('armor' if n[1]>.6 else 'armor2'),'y'))
    cx=rb+1.6
    chk=ccw([(-9*g,4*g),(6*g,4*g),(6.5*g,by+1),(2*g,by+rb+2),(-6*g,by+rb+2),(-9*g,by-1)])
    R1.both(stack([(z,y) for z,y in chk],[(cx,.4),(cx+.4,0),(cx+2.4*g,0),(cx+2.8*g,.6)],lambda n,c:'team' if n[1]>.5 else('armor' if abs(n[0])>.5 else 'armor2'),'x'))
    if t>1: R1.both(lathe([(0,1.6*g),(4*g,1.4*g),(4.6*g,.8)],['metal','heat'],'z',10,(False,True)).xf(t=(cx+1.2*g,6*g,-11.5*g)))
    B=R1.child('barrel1',(0,by,0))
    B.add(lathe([(-cx-.2,2.2),(cx+.2,2.2)],['metal'],'x',12,(False,False)))
    oc=lambda r:[(r*np.cos(a),r*np.sin(a)) for a in np.radians(np.arange(22.5,382,45))]
    B.add(stack(oc(rb+1.4),[(-8,1),(-6.8,0),(5,0),(6.4,1.)],lambda n,c:'team' if n[1]>.6 else 'armor2','z'))
    S=B.child('slide1',(0,0,0))
    tube=[(5.5,rb*.9),(9,rb*.9),(9,rb*.75)]; mats=['metal','metal']
    nc=2+t//2; zc=10
    for i in range(nc):
        tube+=[(zc,rb*.75),(zc,rb),(zc+2.2,rb),(zc+2.2,rb*.75)]; mats+=['metal','metal','glowR','metal']; zc+=3.6
    tube+=[(L-7,rb*.72),(L-7,rb+.9),(L-1.2,rb+1.3),(L,rb+.9),(L,rb*.55),(L-1.4,0)]; mats+=['metal','metal','armor2','dark','dark','glowR']
    S.add(lathe(tube,mats,'z',14,(False,False)))
    if t>1:                                                                  # cooling jacket
        nf=t+1
        for i in range(nf): S.add(lathe([(0,rb*.8),(0,rb+1.2),(1,rb+1.2),(1,rb*.8)],['armor2','metal','armor2'],'z',12,(False,False)).xf(t=(0,0,zc+1+i*(L-9-zc)/max(nf,1))))
    if t>2:                                                                  # capacitors either side
        cp=lathe([(-4,1),(-3.2,1.7),(3.2,1.7),(4,1)],['metal','glowR','metal'],'z',10,(True,True)); S.both(cp.xf(t=(rb+2.6,.5,1.5)))
    if t>3:                                                                  # rail shroud over the top
        S.add(stack([(-2.6,rb+.4),(2.6,rb+.4),(2,rb+2.2),(-2,rb+2.2)],[(6,0),(L-8,0),(L-5,.6)],lambda n,c:'team' if n[1]>.5 else 'armor','z'))
    S.child('flare1',(0,0,L+.6))
    # ================= the nano turret on the left shoulder
    NT=T.child('nanoturret',(Xs,Ys+PZ+.4,0)); k=[.95,1,1.05,1.1,1.15][t]*g; n=t+1; s=5.8*k
    NT.add(stack(ccw([(-6.5*g,-9*g),(6.5*g,-9*g),(7.8*g,-3*g),(6.5*g,3*g),(-6.5*g,3*g),(-7.8*g,-3*g)]),[(0,.8),(.8,0),(4.2*g,0),(5.4*g,[1.]*6)],
                  lambda n,c:'dark' if n[1]<-.3 else('team' if n[1]>.6 else 'armor2'),'y'))
    w=(n-1)/2*s
    NT.add(block(-w-3.4*k,w+3.4*k,4.4*g-1.6*k,4.4*g+1.6*k,-1*g,3.6*g,'armor2',.5*k,'x'))
    nanorack(NT,n,k,4.4*g,4.2*g,s)
    if t>0: NT.add(lathe([(0,1.1*g),(6*g,.9*g),(6.4*g,.4*g),(14*g,.15*g)],['metal','dark','dark'],n=5).xf(t=(-4.5*g,5,-6.5*g)))
    # ================= painted details
    d=lambda kind,piece,c,n,up,w,h,mir=True,**q: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**q))
    Fz,Uy=(0,0,1),(0,1,0)
    d('vent','torso',(0,yc-2+.01,-16*g),(0,1,0),Fz,9*g,3.4*g,False)
    d('text','torso',(0,yc+.01,-5*g),Uy,Fz,9*g,4*g,False,text='CMD')
    if t>1: d('hazard','torso',(0,yc-15,-19.01*g),(0,0,-1),Uy,12*g,2.4*g,False)
    top=max(Ys+PZ+by+rb+2.5,(yc+16*g) if t>2 else 0)
    return dict(root=base,decals=D,name='fedcommander'+('_up%d'%t if t else ''),radius=[24.,29.,43.,52.,67.][t],
                height=round((H+top)*SC,1),mid=(0,round((H+top)*SC/2,1),0),scale=SC,dirt_top=H*.55,palette=FED)
