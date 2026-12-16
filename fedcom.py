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

def hbiped(pelvis,X,H,W,hv=0.,m=1.65,team=True):
    """heavy mech legs: biped() bones and piece names, limbs m times as thick, thigh shields, knee cap, calf block with piston, broad short foot."""
    K=(-.33*H,-.33*H); A=(-.56*H,.40*H); ya=.11*H; t=W*(1+.35*hv); Wm=W*m; tm=t*m*.82
    tc=lambda n,c:'dark' if n[1]<-.75 else('team' if team and n[1]>.45 else 'armor')
    th=[xjoint(t*.5,W*.62),
        bar2((0,0),(K[0]*.92,K[1]*.92),Wm,Wm*.86,tm*1.05,tm*.85,tc)]
    a,b=np.array((0.,0.)),np.array(K)*.85; d=nrm(b-a); n=np.array([-d[1],d[0]])
    for sx in(1,-1):                                                            # thigh shields on both flanks
        q=[(sx*(Wm*.5+.2),*(a+d*H*.06+n*tm*.38)),(sx*(Wm*.5+.2),*(a+d*H*.06-n*tm*.38)),(sx*(Wm*.45+.2),*(b-n*tm*.3)),(sx*(Wm*.45+.2),*(b+n*tm*.3))]
        th.append(slabon(q,tm*.14,tm*.06,'team' if team else 'armor','armor2'))
    da=nrm(np.array(A)); na=np.array([-da[1],da[0]]); na=na if na[1]>0 else -na          # na: shin front
    P=lambda f,h:np.array(A)*f+na*h
    sh=[xjoint(tm*.5,Wm*.44),
        bar2(tuple(np.array(A)*.03),tuple(np.array(A)*.9),Wm*.9,Wm*.7,tm*.95,tm*.68,lambda n,c:'armor' if n[2]>.2 or n[1]>.4 else 'armor2')]
    k0,k1=P(.08,tm*.42),P(.5,tm*.36)                                           # shin plate
    sh.append(slabon([(-Wm*.36,*k0),(Wm*.36,*k0),(Wm*.3,*k1),(-Wm*.3,*k1)],tm*.12,tm*.06,'team' if team else 'armor','armor2'))
    c0,c1=P(.12,-tm*.42),P(.62,-tm*.33)                                        # calf block on the back of the shin
    sh.append(loft([[(x,*(c0-na*tm*z)) for x,z in((-Wm*.38,0),(Wm*.38,0),(Wm*.34,.38),(-Wm*.34,.38))],
                    [(x,*(c1-na*tm*z)) for x,z in((-Wm*.3,0),(Wm*.3,0),(Wm*.26,.22),(-Wm*.26,.22))]],lambda n,c:'armor2' if n[1]<.5 else 'armor'))
    p0,p1=P(.55,-tm*.44),P(.92,-tm*.2)                                         # piston from the calf block down to the ankle
    sh.append(beam((0,*p0),(0,*p1),Wm*.22,Wm*.22,'metal',up=(1,0,0)))
    sh.append(beam((0,*P(.5,-tm*.46)),(0,*P(.68,-tm*.38)),Wm*.32,Wm*.32,'armor2',up=(1,0,0)))
    kc=np.array(K)*0                                                            # knee cap at the back of the knee
    sh.append(block(-Wm*.42,Wm*.42,-tm*.42,tm*.5,-tm*.78,-tm*.28,lambda n,c:'team' if team and n[1]>.4 else 'armor',tm*.12))
    ft=[xjoint(min(tm*.36,ya*.9),Wm*.4),
        block(-Wm*.5,Wm*.5,-ya*.7,ya*.3,-tm*.55,tm*.62,lambda n,c:'dark' if n[1]<-.3 else 'armor2',Wm*.08)]
    def toe(x0,z0,z1,w,h):
        return loft([[(x0-w/2,-ya,z0),(x0+w/2,-ya,z0),(x0+w/2*.85,-ya+h,z0),(x0-w/2*.85,-ya+h,z0)],
                     [(x0-w/2*.9,-ya,z1-(z1-z0)*.25),(x0+w/2*.9,-ya,z1-(z1-z0)*.25),(x0+w/2*.75,-ya+h*.75,z1-(z1-z0)*.3),(x0-w/2*.75,-ya+h*.75,z1-(z1-z0)*.3)],
                     [(x0-w*.32,-ya,z1),(x0+w*.32,-ya,z1),(x0+w*.24,-ya+h*.3,z1),(x0-w*.24,-ya+h*.3,z1)]],
                    lambda n,c:'dark' if n[1]<-.5 else 'armor' if n[1]>.3 else 'armor2')
    for x in(-Wm*.34,0,Wm*.34): ft.append(toe(x*1.05,tm*.2,tm*1.25,Wm*.33,ya*1.05))
    ft.append(toe(0,-tm*.2,-tm*.95,Wm*.46,ya*.9))
    for s,x in(('l',X),('r',-X)):
        T=pelvis.child(s+'thigh',(x,0,0)); S=T.child(s+'leg',(0,*K)); F=S.child(s+'foot',(0,*A))
        for pc,ps in((T,th),(S,sh),(F,ft)):
            for q in ps: pc.add(q)
    return Wm*.5+tm*.14

SCs=[.45,.55,.65,.75,.85]; HIP=[18,24,29,36,45]; HX=[9,12,19,24,30]
G=[1,1.05,1.12,1.18,1.28]; YS=[39,45,54,60,65]

def tier(t):
    SC=SCs[t]; H=HIP[t]/SC; X=HX[t]/SC; g=G[t]; Ys=YS[t]; D=[]
    base=Piece('pelvis',(0,H,0)); W=H*[.29,.3,.34,.36,.38][t]; hv=[.4,.5,.65,.8,1.][t]; PZ=4.5*g
    def hm(n,c):
        if n[1]<-.5: return 'dark'
        if n[1]>.6 or n[2]>.55: return 'armor'
        return 'armor2'
    # ================= legs first: their half width sets the pelvis
    lw=hbiped(base,X,H,W,hv)
    px=X-lw-1.2
    base.child('dirt',(0,-H+3,-6))
    T=base.child('torso',(0,0,0))
    # ================= pelvis block with a front skirt plate, all between the thighs
    base.add(block(-px,px,-7,12,-9*g,9*g,lambda n,c:'dark' if n[1]<-.3 else('armor' if n[1]>.6 else 'armor2'),1.5,'x'))
    base.add(lathe([(-px-.1,5.5),(px+.1,5.5)],['metal'],'x',14,(False,False)))
    T.add(stack(ccw([(9*g,-8),(12.4*g,-6),(11.2*g,10),(9*g,10)]),
                [(-px*.82,.3),(-px*.82+.4,0),(px*.82-.4,0),(px*.82,.3)],lambda n,c:'team' if n[2]>.4 else 'armor2','x'))
    # ================= segmented waist, about 60 % of the chest width
    U=[(.45,1),(1,.55),(1,-.5),(.62,-1),(-.62,-1),(-1,-.5),(-1,.55),(-.45,1)]
    ring=lambda y,hx,hz,dz=0:[(x*hx,y,z*hz+dz) for x,z in U]
    yc=Ys-10; y0=12; yb=y0+max(5.,(yc-y0)*.32)
    cwid=28*g; wst=cwid*.6
    for i in range(2):
        a0=y0+(yb-y0)*i/2; a1=y0+(yb-y0)*(i+1)/2
        T.add(stack([(x*wst*(.94+.06*i),z*wst*.72) for x,z in U][::-1],[(a0,.8),(a0+.6,0),(a1-.6,0),(a1,.8)],lambda n,c:'armor2' if abs(n[1])<.5 else 'dark','y',(False,False)))
    T.add(stack([(x*wst*.85,z*wst*.62) for x,z in U][::-1],[(y0-1,0),(yb+1,0)],'dark','y',(False,False)))
    # ================= chest: deep and wide, layered plates
    RG=[ring(yb,22*g,15*g),ring(yb+(yc-yb)*.35,cwid,18*g,1),ring(yc-5,cwid,18*g,1),ring(yc,25*g,16*g,1)]
    T.add(loft(RG,hm))
    def fp(i,r0,r1,m=.12):                                                 # armour plate on loft face i between rings r0 and r1
        A,B=np.array(RG[r0][i]),np.array(RG[r0][(i+1)%8]); C,Dd=np.array(RG[r1][(i+1)%8]),np.array(RG[r1][i])
        q=np.array([A,B,C,Dd]); o=q.mean(0); return [tuple(o+(p-o)*(1-m)) for p in q]
    for i in(0,6): T.add(slabon(fp(i,1,2,.1),1.4*g,.5,'team','armor2'))      # breast plates
    for i in(0,6): T.add(slabon(fp(i,0,1,.14),1.,.4,'armor','armor2'))        # lower ribs
    T.add(slabon(fp(7,0,1,.16),1.2*g,.45,'armor','armor2'))                   # abdomen
    for i in(1,5): T.add(slabon(fp(i,1,2,.15),1.,.4,'armor','armor2'))
    # collar: raised plates on the chest top beside the head
    T.both(slabon([(9*g,yc,-8*g),(17*g,yc,-8*g),(17*g,yc,12*g),(9*g,yc,15*g)],1.4*g,.5,'team','armor2'))
    # reactor glow in the chest centre, under the head
    zf=lambda y:float(np.interp(y,[RG[1][0][1],RG[2][0][1]],[RG[1][0][2],RG[2][0][2]])) if y>RG[1][0][1] else float(np.interp(y,[RG[0][0][1],RG[1][0][1]],[RG[0][0][2],RG[1][0][2]]))
    ry=(yb+yc-7)/2; rr=min(3.4*g,(yc-7-yb)*.42)
    T.add(lathe([(-1,rr*1.35),(1.2*g,rr*1.35),(1.6*g,rr*1.05),(1.6*g,rr*.8),(1.9*g,rr*.75),(1.9*g,0)],['armor2','armor2','metal','glow','glow'],'z',16,(False,False)).xf(t=(0,ry,zf(ry))))
    # ================= shoulders: square blocks carrying the two turrets
    dx=max(0,X+W*.62+4.6*g-32*g); Xs=30*g+dx*.8
    sh=lambda n,c:'dark' if n[1]<-.3 else('armor' if n[1]>.6 else('team' if n[1]>.2 else 'armor2'))
    for s in(1,-1):
        T.add(stack(ccw([(s*18*g,-12*g),(s*(40*g+dx),-12*g),(s*(41*g+dx),-6*g),(s*(40*g+dx),10*g),(s*(34*g+dx),13*g),(s*18*g,13*g)]),[(Ys-14,[3.5,4,5,4,3.5,3.5]),(Ys-9,0),(Ys-2.2,0),(Ys,[1.6,1.6,1.6,2.2,1.6,1.6])],sh,'y'))
        T.add(lathe([(Ys-.2,9*g),(Ys+.6,9*g),(Ys+PZ-.8,7.6*g),(Ys+PZ-.6,10*g),(Ys+PZ+.4,10*g),(Ys+PZ+.4,9.2*g)],['armor2','armor2','dark','amber','amber'],n=24,caps=(False,False)).xf(t=(s*Xs,0,0)))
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
    T.add(block(-10*g,10*g,yc-18,yc-2,-22*g,-15*g,lambda n,c:'armor2' if n[1]<.6 else 'armor',1.2*g))
    T.both(block(3*g,8*g,yc-6,yc-2.6,-22.6*g,-21.6*g,'heat',.3,'x'))
    if t>1:
        R=6.2*g; zr=-20*g
        T.add(lathe([(0,R),(1.5*g,R+.8*g),(3*g,R+.8*g),(3.4*g,R),(5.6*g,R),(5.6*g,R+.8*g),(7.2*g,R+.8*g),(8.4*g,R-1.5*g),(8.4*g,0)],
                    ['armor2','metal','armor2','glow','armor2','metal','armor2','dark'],'z',16,(False,False)).xf(rot('y',180),(0,yc-9,-20*g)))
        for s in(1,-1): T.add(block(s*R-1.2*g,s*R+1.2*g,yc-16,yc-3,-29*g,-21*g,'armor2',.5*g))
    # ================= pauldrons: the shoulders end in heavy layered armour
    pd=ccw([(-14*g,Ys+.5),(10*g,Ys+.5),(16*g,Ys-5),(14*g,Ys-21),(-13*g,Ys-21),(-16*g,Ys-10)])
    th=[3.4,3.8,4.2,4.6,5][t]*g
    p=stack(pd,[(40*g+dx,0),(40*g+dx+th,0),(40*g+dx+th+1.6*g,[1.4*g]*6)],lambda n,c:'dark' if n[1]<-.3 else('team' if n[0]>.5 or n[1]>.5 else 'armor2'),'x',(False,True))
    T.add(p); T.add(p.mirror())
    x2=40*g+dx+th+1.6*g                                                        # second, lower plate layered over the first
    p2=stack(ccw([(-11*g,Ys-11),(12*g,Ys-11),(11*g,Ys-24),(-10*g,Ys-24)]),[(x2-1.2*g,0),(x2+.4*g,0),(x2+1.4*g,[.9*g]*4)],lambda n,c:'dark' if n[1]<-.3 else('armor' if n[0]>.5 else 'armor2'),'x',(False,True))
    T.add(p2); T.add(p2.mirror())
    if t>0:
        for z in(-7*g,3*g):
            q=block(x2+.2*g,x2+1.9*g,Ys-20,Ys-15.5,z,z+3.4*g,'armor2',.4*g,'x'); T.add(q); T.add(q.mirror())
    if t>2:                                                                    # top ridge
        q=block(40*g+dx,x2+.6*g,Ys+.2,Ys+1.8*g,-12*g,8*g,lambda n,c:'team' if n[1]>.5 else 'armor2',.6*g); T.add(q); T.add(q.mirror())
    if t>3:                                                                    # spikes on the pauldrons
        for s in(1,-1):
            T.add(beam((s*(x2-1*g),Ys-3,-9*g),(s*(x2+4*g),Ys-1,-17*g),2.6*g,2.2*g,'armor2',taper=.3))
    # ================= rear crest banners (tier 3+): a swept pair growing out of the reactor housing
    if t>2:
        hgt=(14 if t>3 else 11)*g
        for sx in(1,-1):
            P=[]
            for f in np.linspace(0,1,5):
                c=np.array([sx*(3.6*g+2.6*g*f),yc-8+(hgt+8)*f**.9,-23*g-15*g*f**1.3])
                ch=(9*g)*(1-.75*f); tk=(2.6*g)*(1-.7*f)
                dz=nrm(np.array([0,-.35,-1.]))
                P.append([tuple(c+np.array([sx*tk/2*o,0,0])+dz*ch*z) for o,z in((-1,-.4),(1,-.4),(.6,.6),(-.6,.6))])
            T.add(loft(P,lambda n,c:'team' if abs(n[0])>.6 else 'armor2'))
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
    # ================= two light cannons on the pauldrons (weapons 2 and 3): short single barrel, orange coil and muzzle
    Lg=L*.38; rg=1.1*g+.08*t; yl=Ys+.5 if t<3 else Ys+1.8*g; xl=40*g+dx+th+.4*g
    LT=[lathe([(0,3.2*g),(.8*g,3.2*g),(1.3*g,2.7*g)],['dark','armor2'],n=14,caps=(False,True)),
        block(-2.6*g,-1.5*g,1*g,4.4*g,-2*g,2.2*g,lambda n,c:'team' if n[1]>.5 else 'armor2',.3*g,'x'),block(1.5*g,2.6*g,1*g,4.4*g,-2*g,2.2*g,lambda n,c:'team' if n[1]>.5 else 'armor2',.3*g,'x')]
    LB=[lathe([(-1.6*g,1*g),(1.6*g,1*g)],['metal'],'x',8,(False,False)),
        stack([(-1.4*g,-1.3*g),(1.4*g,-1.3*g),(1.4*g,.9*g),(.9*g,1.5*g),(-.9*g,1.5*g),(-1.4*g,.9*g)],[(-3.4*g,.3*g),(-2.9*g,0),(2.2*g,0),(2.8*g,.3*g)],lambda n,c:'team' if n[1]>.5 else 'armor','z')]
    zc0=2.6*g
    SL=[lathe([(zc0,rg*.95),(zc0+1.2*g,rg*.95),(zc0+1.2*g,rg*1.3),(zc0+2.6*g,rg*1.3),(zc0+2.6*g,rg*.8),(Lg-2.2*g,rg*.72),(Lg-2.2*g,rg*1.2),(Lg-.3*g,rg*1.25),(Lg,rg*.95),(Lg,rg*.5),(Lg-.6*g,0)],
               ['metal','metal','glowO','metal','metal','metal','armor2','dark','dark','glowO'],'z',10,(False,False))]
    for i,sx in((2,1),(3,-1)):
        R=T.child('turret%d'%i,(sx*xl,yl,3*g))
        for p in LT: R.add(p)
        B=R.child('barrel%d'%i,(0,3*g,0))
        for p in LB: B.add(p)
        S=B.child('slide%d'%i,(0,0,0))
        for p in SL: S.add(p)
        S.child('flare%d'%i,(0,0,Lg+.5))
    # ================= painted details
    d=lambda kind,piece,c,n,up,w,h,mir=True,**q: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**q))
    Fz,Uy=(0,0,1),(0,1,0)
    d('vent','torso',(0,yc-2+.01,-18.5*g),(0,1,0),Fz,9*g,3.4*g,False)
    d('text','torso',(0,yc+.01,-5*g),Uy,Fz,9*g,4*g,False,text='CMD')
    if t>1: d('hazard','torso',(0,yc-15,-22.01*g),(0,0,-1),Uy,12*g,2.4*g,False)
    top=max(Ys+PZ+by+rb+2.5,(yc+16*g) if t>2 else 0)
    return dict(root=base,decals=D,name='fedcommander'+('_up%d'%t if t else ''),radius=[24.,29.,43.,52.,67.][t],
                height=round((H+top)*SC,1),mid=(0,round((H+top)*SC/2,1),0),scale=SC,dirt_top=H*.55,palette=FED)
