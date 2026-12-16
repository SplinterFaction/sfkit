"""Loz Alliance commander, five tiers from one design: tier(0) is the starting unit, tier(1..4) its upgrades.
Wide front axle with a wheel pod at each corner (a light pulse laser on each), narrow rear, heat gun amidships.
Nano arms fan out over the bow, one more per tier, so the tier can be counted from above. Every tier adds masses:
1 armour and second arm, 2 flank wings, 3 rear fins, 4 horned pods and a crowned turret."""
from kit import *
RATIO=[1,1.3333,1.685,2.011,2.352]
def ccw(p):
    p=[tuple(map(float,x)) for x in p]
    return p if area2(np.array(p))>0 else p[::-1]
def tier(t):
    SC=.5*RATIO[t]; base=Piece('base',(0,0,0)); D=[]
    def sec(z,*h): return [(x,y,z) for x,y in h]+[(-x,y,z) for x,y in h[::-1]]
    # ================= spine: low bow, flat deck, engine at the stern
    def hm(n,c):
        if n[1]<-.2: return 'dark'
        if abs(n[0])>.6 or n[2]>.8: return 'armor2'
        return 'armor'
    S=[sec(27,(8,5),(11,6.5),(11,9.5),(8,11)),sec(13,(10,4),(15,6.5),(15,13),(11,16.2)),
       sec(3,(10,4),(15,6.5),(15,14),(11,17.3)),sec(-26,(10,4),(15,6.5),(15,14),(11,17.3)),sec(-38,(8,6),(12,8),(12,12.5),(8.5,15))]
    base.add(loft(S,hm))
    g=lambda x,z:np.array([x,11+(27-z)/14*5.2 if z>13 else 16.2+(13-z)/10*1.1,z])
    base.both(slabon([g(1.8,25.6),g(7,25.6),g(9.6,14.2),g(1.8,14.2)],.9,.45,'team','armor2'))
    base.both(block(3,7,7,8.6,26.4,27.6,'glow',.3,'x'))
    rd=lambda x,z:np.array([x,17.3-(-26-z)/12*2.3,z])
    base.both(slabon([rd(1.6,-27.2),rd(9,-27.2),rd(7.6,-36.6),rd(1.6,-36.6)],.9,.45,'heatgrille' if t>1 else 'grille','armor2'))
    base.both(block(2.4,7.4,10.4,11.8,-38.7,-37.5,'heat',.3,'z'))
    # turret ring
    base.add(lathe([(17,13.6),(18.4,13.6),(18.9,12.8),(18.9,9)],['metal','amber','amber'],n=28,caps=(False,False)).xf(t=(0,0,-11.4)))
    # ================= crossbar to the front pods
    CB=ccw([(27,7),(27,10),(24.5,12.4),(14.5,12.4),(12,10),(12,7),(14,5.4),(25,5.4)])
    base.both(stack(CB,[(8.5,0),(32,0)],lambda n,c:'dark' if n[1]<-.3 else ('armor' if n[1]>.8 else 'armor2'),'x',(False,False)))
    base.both(slabon([(16.4,12.4,15.2),(29.2,12.4,15.2),(29.2,12.4,19.2),(23,12.4,23.8),(16.4,12.4,23.8)],1.,.5,'team','armor2'))
    if t>0: base.both(lathe([(17,1.7),(29.5,1.7)],['metal'],'x',10,(False,False)).xf(t=(0,9,28)))
    # ================= front pods
    horn=t>3
    FP=ccw([(30,9),(41.5,7.5),(44,12),(44,32),(41,39 if not horn else 41),(37.5,39 if not horn else 49),(33,39 if not horn else 41),(30,33)] if horn else
           [(30,9),(41.5,7.5),(44,12),(44,31),(40.5,39),(33,39),(30,33)])
    ins=[]
    for a,b in zip(FP,FP[1:]+FP[:1]):
        mz=(a[1]+b[1])/2; ins.append(4.2 if mz>33.5 else (2.4 if mz<9 else 1.6))
    if horn: ins=[2.6 if i>3 else i for i in ins]
    def pm(n,c):
        if n[1]<-.3: return 'dark'
        if .25<n[1]<.97 and (n[2]>.15 or n[2]<-.3): return 'team'
        if n[1]>.3: return 'armor'
        return 'armor2'
    base.both(stack(FP,[(6.6,1),(7.8,0),(11.6,0),(15,ins)],pm,'y'))
    base.both(block(33.6,36.2,9,10.4,(38.6,40.6)[horn]-.8,(38.6,40.6)[horn]+.9,'glow',.3,'x')) if not horn else base.both(block(43.6,44.7,9,10.6,20,28,'glow',.3,'z'))
    pad=lathe([(14.6,6.4),(15.6,6.4),(16.1,5.6)],['metal','amber'],n=22,caps=(False,True)); base.both(pad.xf(t=(37,0,22)))
    if t>0:                                                                  # team plate at the tail of the pod
        base.both(slabon([(32.4,15,10.8),(41,15,10.8),(41.6,15,13.6),(32.4,15,13.6)],.9,.45,'team','armor2'))
    # ================= rear pods, engines
    RP=ccw([(13,-15),(20,-15),(25,-21),(25,-37.5),(21.5,-40),(13,-40)])
    ri=[]
    for a,b in zip(RP,RP[1:]+RP[:1]):
        mz=(a[1]+b[1])/2; ri.append(3.8 if mz>-19 else (2.6 if mz<-38 else 1.5))
    base.both(stack(RP,[(7,1),(8.2,0),(13.6,0),(17.6,ri)],pm,'y'))
    base.both(slabon([(15.6,17.6,-21.5),(21.6,17.6,-21.5),(21.6,17.6,-35.4),(15.6,17.6,-35.4)],1.,.5,'team' if t<3 else 'armor2','armor2'))
    base.both(block(15.5,21,10.4,12,-40.7,-39.4,'heat',.3,'z'))
    # ================= tier 1: skirts over the pods and a stowage rail
    if t>0:
        base.both(slabon([(25,9,-35.5),(25,9,-23),(25,12.8,-23),(25,12.8,-35.5)],1.,.5,'armor2'))
        aer=lathe([(17.4,.8),(20,.7),(20.2,.3),(31,.14)],['dark','metal','dark'],n=5)
    # ================= tier 2: flank wings close the corner between axle and rear pods
    if t>1:
        WP=ccw([(14,13),(32,13),(32,7),(27,-7),(21,-15.5),(14,-15.5)]); wi=[]
        for a,b in zip(WP,WP[1:]+WP[:1]): wi.append(2.8 if (a[0]+b[0])/2>23 and (a[1]+b[1])/2<11 else .8)
        base.both(stack(WP,[(7,1),(8,0),(10.8,0),(13.4,wi)],lambda n,c:'dark' if n[1]<-.3 else('team' if .2<n[1]<.97 else 'armor' if n[1]>.5 else 'armor2'),'y'))
        base.both(slabon([(17,13.4,9),(26.4,13.4,9),(26,13.4,5.4),(23.2,13.4,-2.6),(17,13.4,-2.6)],.9,.45,'armor2'))
        for k in range(3): base.both(box(17.6,22,13.2,14.4,-5.2-k*2.4,-4.2-k*2.4,'heat',('-y',)))
        stk=lathe([(8.4,1.6),(9.4,2.2),(19.6,2.2),(20,2.7),(22,2.7),(22.3,2.1),(21.4,1.4)],['dark','armor2','metal','metal','dark','heat'],n=10,caps=(True,True))
        base.both(stk.xf(t=(11.8,0,-38.9)))
    # ================= tier 3: swept fins outside the rear wheels
    if t>2:
        FN=ccw([(24,-19.5),(29.5,-22),(38,-35),(39,-45),(34,-45),(29,-40.5),(24,-40.5)]); fi=[]
        for a,b in zip(FN,FN[1:]+FN[:1]): fi.append(3. if (a[0]+b[0])/2>26 and (a[1]+b[1])/2>-41 else .8)
        base.both(stack(FN,[(10.4,.8),(11.2,0),(13.4,0),(16.2,fi)],lambda n,c:'dark' if n[1]<-.3 else('team' if .2<n[1]<.97 else 'armor' if n[1]>.5 else 'armor2'),'y'))
        base.both(block(34.8,38,12,13.4,-45.6,-44.4,'heat',.25,'x'))
        for x in(14.6,22.6): base.both(box(x-.3,x+.3,17.4,21,-39.2,-38.6,'metal',('-y',)))
        base.both(box(14.3,22.9,20.4,21,-39.2,-38.6,'metal'))
    # ================= tier 4: ladders, rails, a second aerial
    if t>3:
        for z0,z1 in((10,20),(21,31)): base.both(slabon([(44,8,z0),(44,8,z1),(44,11.4,z1),(44,11.4,z0)],.8,.4,'armor2'))
    # ================= running gear
    def drum(r,w,n):
        c=lathe([(-w,r*.45),(-w,r*.72),(-w+.6,r*.9),(w-.6,r*.9),(w,r*.72),(w,r*.45)],['metal','dark','rubber','dark','metal'],'x',14,(False,False))
        hub=lathe([(w-1.1,r*.45),(w-1.1,r*.22),(w+.4,r*.17)],['dark','metal'],'x',8,(False,True))
        c=c+hub+hub.xf(rot('y',180)); c.ao=False; L=[]
        for s in(0,1):
            for k in range(n):
                a=(k+.5*s)/n*360; h=np.pi*r*.38/n; sk=1.5*r/11
                x0,x1=(.3,w-.3) if s else(-w+.3,-.3); z0,z1=(sk,-sk) if s else(-sk,sk)
                A=[(x0,r*.86,z0-h),(x1,r*.86,z1-h),(x1,r*.86,z1+h),(x0,r*.86,z0+h)]; B=[(x0+.3,r,z0-h*.7),(x1-.3,r,z1-h*.7),(x1-.3,r,z1+h*.7),(x0+.3,r,z0+h*.7)]
                l=loft([A,B],'lug',(False,True)).xf(rot('x',a)); l.ao=False; L.append(l)
        return [c]+L
    W=drum(4.8,4.8,7)
    for i,(x,z) in enumerate(((42.7,33),(42.7,23.2),(42.7,13.4),(23.2,-24.8),(23.2,-34.6))):
        w=base.child('wheels%d'%(i+1),(0,4.8,z))
        for p in W: w.add(p,[(-x,0,0),(x,0,0)])
    base.child('dirt',(0,0,-37.8))
    # ================= nano arms over the bow, one per tier plus one
    AX=[[0],[-10.5,10.5],[-17,0,17],[-21.6,-7.2,7.2,21.6],[-24,-12,0,12,24]][t]; k=[1.45,1.3,1.15,1.02,.98][t]
    arm=[lathe([(-3*k,1.9*k),(3*k,1.9*k)],['amber'],'x',12,(True,True)),
         stack([(-2*k,-1.5*k),(2*k,-1.5*k),(2.4*k,0),(1.5*k,1.7*k),(-1.5*k,1.7*k),(-2.4*k,0)],[(.6*k,0),(6*k,0),(6.6*k,.4*k)],lambda n,c:'team' if n[1]>.8 else 'armor','z'),
         lathe([(6*k,2.2*k),(6.8*k,3.3*k),(8.8*k,3.3*k),(9.4*k,2.7*k)],['armor2','metal','armor2','dark'],'z',12,(False,True)),
         lathe([(9.2*k,2.1*k),(10.6*k,2.3*k),(12*k,1.7*k),(12.8*k,0)],['rail','rail','rail'],'z',12,(False,False))]
    for a in(62,-62,180):
        r=rot('z',a); arm.append(beam((0,2.9*k,7.6*k),(0,4.1*k,11.4*k),1.9*k,1.1*k,'armor').xf(r)); arm.append(beam((0,4.15*k,11.1*k),(0,2.2*k,15.4*k),1.7*k,1.*k,'armor2',taper=.5).xf(r))
    for i,x in enumerate(AX):
        zp=27.5 if abs(x)<9 else 27.2
        A=base.child('nanoarm%d'%(i+1),(x,8.2,zp))
        for p in arm: A.add(p)
        A.child('nanopoint%d'%(i+1),(0,0,16*k))
        if abs(x)>9: base.add(block(x-3.3*k,x+3.3*k,6,10.4,24,27.4,'armor2',.6,'x'))
    # ================= light pulse lasers on the front pods
    LT=[lathe([(0,5.2),(1.2,5.2),(1.9,4.4)],['dark','armor2'],n=16,caps=(False,True)),
        block(-4.3,-2.9,1.4,6.9,-2.7,2.7,'armor2',.5,'x'),block(2.9,4.3,1.4,6.9,-2.7,2.7,'armor2',.5,'x')]
    LB=[stack([(-2.7,-2.2),(2.7,-2.2),(2.7,1.2),(1.6,2.8),(-1.6,2.8),(-2.7,1.2)],[(-6.6,.8),(-5.5,0),(3.8,0),(6.2,.8)],lambda n,c:'team' if n[1]>.5 else 'armor','z'),
        lathe([(5.8,1.9),(8.6,1.9),(8.6,1.45),(13.2,1.3),(13.2,1.8),(15,1.8),(15,1.3),(16.4,1.3),(16.4,2.1),(19,1.9),(19,1.1),(18.1,.9)],
              ['metal','metal','metal','glowR','glowR','glowR','metal','dark','dark','dark','glowR'],'z',10,(False,True))]
    if t>2:                                                                  # armour cheeks on the later ones
        s=stack([(4.3,-2.4),(6.6,-2),(7.2,1),(4.3,3.2)],[(1,0),(2.2,0)],'armor','z').xf(rot('y',24),(-.2,0,1.4)); LB+=[s,s.mirror()]
    for i,sx in((2,1),(3,-1)):
        T=base.child('laserturret%d'%i,(sx*37,16,22)); B=T.child('laserbarrel%d'%i,(0,4.1,0)); B.child('laserfirepoint%d'%i,(0,0,19.4))
        for p in LT: T.add(p)
        for p in LB: B.add(p)
    # ================= command bridge ahead of the turret (piece emitter1)
    E=base.child('emitter1',(0,17,7))
    BR=ccw([(-5.6,-4),(5.6,-4),(6.4,0),(4.4,5.6),(-4.4,5.6),(-6.4,0)])
    E.add(stack(BR,[(-.6,0),(1,0),(2.4,.9)],lambda n,c:'armor2' if abs(n[1])<.3 else 'glow','y',(False,False)))
    E.add(stack(BR,[(2.3,.5),(2.8,.5),(3.5,1.5)],lambda n,c:'team' if n[1]>.8 else 'armor','y',(False,True)))
    E.child('emitterfirepoint1',(0,5,0))
    # ================= heat gun turret: a low drum, two cheeks, the gun slung between them
    T=base.child('laserturret1',(0,19,-11.4)); G=5.2+.35*t; H=9.6; ZB=-1.6; CW=4.6+.35*t
    T.add(lathe([(0,12),(1.6,12.4),(2.8,11.4)],['dark','armor2'],n=20,caps=(False,True),smooth=False))
    prof=ccw([(8.4,2),(9.4,6.4),(4.4,H+3.4),(-6.4,H+4.4),(-12.6,H+1.6),(-13.6,5),(-11,2)])
    T.both(stack(prof,[(G,.6),(G+.6,0),(G+CW-1.6,0),(G+CW,[1.6]*7)],lambda n,c:'team' if n[1]>.45 else('dark' if n[1]<-.5 else 'armor' if abs(n[0])>.5 else 'armor2'),'x'))
    T.both(lathe([(G+CW-.2,2.8),(G+CW+1,2.8),(G+CW+1.4,2)],['amber','metal'],'x',12,(False,True)).xf(t=(0,H,ZB)))
    T.add(block(-G-.2,G+.2,2.4,7.6,-13.4,-11,'heatgrille' if t>1 else 'grille',.5,'x'))
    if t>0: T.both(slabon([(G+.9,H+4.1,-4),(G+CW-1.9,H+4.1,-4),(G+CW-1.9,H+4.45,-6.2),(G+.9,H+4.45,-6.2)],.7,.3,'armor2'))
    if t>0: T.add(aer.xf(t=(-G-CW/2,H-13.8,-6.8)))
    if t>3: T.add(aer.xf(t=(G+CW/2,H-13.8,-6.8)))
    if t>1:                                                                  # capacitor tanks hung behind the cheeks
        tk=lathe([(-5.6,1),(-4.8,2),(-1,2),(-1,2.3),(1,2.3),(1,2),(4.8,2),(5.6,1)],['metal','metal','amber','amber','amber','metal','metal'],'x',10,(True,True))
        T.both(tk.xf(t=(G+CW/2-.2,8.6,-15.2)))
    if t>2: T.both(lathe([(0,2.2),(1.2,2.2),(1.2,1.7),(3,1.5),(3.4,.8)],['armor2','metal','glow','metal'],n=10,caps=(False,True)).xf(t=(G+CW/2,H+3.8,-9.4)))
    if t>3:                                                                  # the crown: two swept blades each side
        for dz,h,w in((0,7.5,0),(7,5,0)):
            T.both(stack(ccw([(-13.5+dz,H),(-5.5+dz,H),(-10.5+dz,H+4+h),(-15.5+dz,H+5.2+h)]),[(G+CW-1.2,.5),(G+CW-.7,0),(G+CW+.6,0),(G+CW+1.1,.5)],
                         lambda n,c:'team' if abs(n[0])>.5 else 'armor2','x'))
    # ---- the gun: finned jacket with violet heat between the fins, wide lens at the muzzle
    B=T.child('laserbarrel1',(0,H,ZB)); L=24+3*t; R=3.5+.35*t
    oc=lambda r:[(r*np.cos(a),r*np.sin(a)) for a in np.radians(np.arange(22.5,382,45))]
    B.add(stack(oc(R+1),[(-9.6,1.2),(-8.4,0),(3.4,0),(5,1.)],lambda n,c:'team' if n[1]>.6 else 'armor2','z'))
    B.add(lathe([(4.4,R*.74),(L-6,R*.66)],['glowP'],'z',12,(False,False)))
    nf=4+t; fin=lathe([(0,R*.7),(0,R+.5),(1.5,R+.5),(1.5,R*.7)],['armor2','metal','armor2'],'z',12,(False,False))
    B.add(fin,[(0,0,6.4+(L-14.6)*i/(nf-1)) for i in range(nf)])
    sp=stack([(-1.1,R*.6),(1.1,R*.6),(1.1,R+1),(-1.1,R+1)],[(3,0),(L-6,0)],lambda n,c:'team' if n[1]>.5 else 'armor','z',(False,False))
    B.add(sp)
    if t>1:
        sr=stack([(R+.1,-1.6),(R+1.7,-1.2),(R+1.7,1.2),(R+.1,1.6)],[(1.5,0),(L-4,0),(L-1,.4)],lambda n,c:'armor' if abs(n[0])>.5 or n[2]>.5 else 'armor2','z'); B.both(sr)
    B.add(lathe([(L-6.4,R*.7),(L-4.8,R+1.7),(L-1.4,R+2.1),(L,R+1.6),(L,R+.6),(L-1.8,R*.6),(L-1.2,0)],['armor2','team','armor','metal','dark','glowP'],'z',16,(False,False)))
    if t>3:
        for a in(45,-45,135,-135): B.add(beam((0,R+1.9,L-4),(0,R+1.2,L+4),1.8,1.2,'armor2',taper=.5).xf(rot('z',a)))
    B.child('laserfirepoint1',(0,0,L+.4))
    # ================= painted details
    d=lambda kind,piece,c,n,up,w,h,mir=True,**q: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**q))
    F,U=(0,0,1),(0,1,0)
    for s in(1,-1): d('text','base',(s*18.6,18.6,-31),U,F,5.4,4.4,False,text='HQ')
    d('vent','base',(18.6,18.6,-24.6),U,F,4.4,2.6)
    if t>0: d('hazard','base',(38,8.8,39),F,U,5,2) if not horn else None
    if t>2: d('hatch','base',(20.4,14.3,6),U,F,4,4)
    return dict(root=base,decals=D,name='lozcommander'+('_up%d'%t if t else ''),radius=[28.652616500854492,38.084129333496094,48.12042999267578,57.425113677978516,67.20025634765625][t],
                height=round((19+H+4.6)*SC,1),mid=(0,([3.3912925720214844]*3+[5.,4.])[t],0),scale=SC,dirt_top=9)
