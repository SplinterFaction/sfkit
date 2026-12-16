"""Mammoth, Loz Alliance tier 3 main battle tank. Piece names and tree match Scripts/lozmammoth_lus.lua."""
from kit import *
def build():
    base=Piece('base',(0,0,0)); D=[]      # D: decals, see paint.py
    PX=48.5                               # pod centre line
    top=lambda a,b:(lambda n,c:a if n[1]>.3 else b)
    under=lambda a:(lambda n,c:'dark' if n[1]<-.3 else a)
    # ---- centre hull: long faceted wedge
    def sec(z,*h): r=[(x,y) for x,y in h]; return [(x,y,z) for x,y in r]+[(-x,y,z) for x,y in r[::-1]]
    S=[sec(63,(7,7.5),(11,9.5),(12.5,14),(8.5,16.5)),sec(52,(11,5),(17,8),(20.5,16),(13.5,21.5)),
       sec(26,(16,5),(24,9),(27,21),(19,28.5)),sec(-42,(16,5),(24,9),(27,23),(19,30.5)),sec(-59,(13,9),(19,12),(22,20),(16,26))]
    base.add(loft(S,lambda n,c:'dark' if n[1]<-.2 else ('armor2' if c[1]<20 and abs(n[0])>.5 else 'armor')))
    # glacis plates: team chevron either side of a central spine
    g=lambda x,z:np.array([x,(21.5+(52-z)/26*7.) if z<52 else 21.5-(z-52)/11*5.,z])
    q=[g(2.6,51),g(12.6,51),g(17.6,27.5),g(11.5,27.5)]
    base.both(slabon(q[::-1],1.5,.7,'team','armor'))
    base.add(block(-1.7,1.7,20,24.2,38,50.5,'dark',.6)); 
    base.add(slabon([g(-8,61.6),g(8,61.6),g(12,53),g(-12,53)],1.0,.5,'armor2'))
    # bow: bumper with lamps
    base.add(block(-10,10,8.5,13,61,65.5,'armor2',1.1,'x'))
    base.both(block(4.2,9.2,10,12.2,64.6,66,'glow',.35,'x'))
    # hull shoulder light bars, seen from above in the gap between the pods
    base.both(box(26.2,27.6,20.6,22.4,-9,3,'glow',('-x',)))
    base.both(slabon([(27.05,11,2.5),(27.05,11,-8.5),(27.05,19,-8.5),(27.05,19,2.5)],1,.5,'armor2') )
    # ---- engine deck behind the turret
    base.both(slabon([(3.2,30.2,-38),(17,30.2,-38),(14.6,26.9,-56),(3.2,26.9,-56)],1.6,.7,'grille','armor2'))
    base.add(block(-2.2,2.2,26,32,-58,-36,'armor2',.8))
    ex=stack([(-64,18),(-58,16),(-50,20),(-50,27),(-58,28.5),(-64,25)],[(6,1),(7,0),(15,0),(16,1)],lambda n,c:'heatgrille' if n[2]<-.8 else 'armor2','x')
    base.both(ex)
    # ---- turret ring
    base.add(lathe([(28,25),(31.5,25),(33,23.5),(33,20),(34.6,20)],['dark','metal','metal','dark'],n=28,caps=(False,True)).xf(t=(0,0,-6)))
    # ---- sponsons joining hull and pods
    for z0,z1,y in((12,40,24),(-46,-13,26.5)):
        base.both(stack([(z0,11),(z1,11),(z1,y-4),(z1-4,y),(z0+4,y),(z0,y-4)],[(22,0),(38,0)],under('armor2'),'x',(False,False)))
        for zz in(z0+7,z1-7): base.both(lathe([(27,2.1),(30,2.1),(30,2.7),(32,2.7),(32,2.1),(37,2.1)],['metal','metal','amber','metal','metal'],'x',10,(False,False)).xf(t=(0,y+.6,zz)))
    # ---- track pods. side profiles (z,y)
    FP=[(49.5,22.8),(41,28),(13,29),(3,23.5),(3,12),(6,9.5),(40,9.5),(46,12.5)]
    RP=[(-57,22.8),(-49,31),(-19,32),(-8,25.5),(-8,12),(-11,9.5),(-46,9.5),(-53.5,12.5)]
    for prof,front in((FP,1),(RP,0)):
        def mt(n,c,front=front):
            if n[1]<-.5: return 'dark'
            if n[1]>.25 and (n[2]>.35 if front else n[2]<-.35): return 'team'
            return 'armor'
        lv=[(34.8,1.6),(36.4,0),(58.6,0),(62.2,3.2)]
        base.both(stack(prof,lv,mt,'x'))
    # outer skirt plates
    for a,b,y0,y1 in((6.5,17.5,12.6,20.5),(18.7,30,12.6,23.6),(31.2,42,12.6,22.2)):
        base.both(slabon([(62.2,y0,b),(62.2,y0,a),(62.2,y1,a),(62.2,y1,b)],1.4,.8,'armor2' if a<10 or a>30 else 'team','armor2'))
    for a,b,y0,y1 in((-51,-39.5,12.6,24),(-38.3,-25,12.6,26.6),(-23.8,-12,12.6,22.5)):
        base.both(slabon([(62.2,y0,b),(62.2,y0,a),(62.2,y1,a),(62.2,y1,b)],1.4,.8,'team' if -39<a<-30 else 'armor2','armor2'))
    # fender tops: raised plate each side of the gun base, and a lamp in each brow
    base.both(slabon([(37.6,28.95,14.5),(37.6,28.0,39.5),(42,28.0,39.5),(42,28.95,14.5)],1.,.5,'armor2'))
    base.both(slabon([(55,28.95,14.5),(55,28.0,39.5),(58.2,28.0,39.5),(58.2,28.95,14.5)],1.,.5,'armor2'))
    base.both(slabon([(37.6,32,-20.5),(42,32,-20.5),(42,31.05,-47.5),(37.6,31.05,-47.5)][::-1],1.,.5,'armor2'))
    base.both(slabon([(55,32,-20.5),(58.2,32,-20.5),(58.2,31.05,-47.5),(55,31.05,-47.5)][::-1],1.,.5,'armor2'))
    for x in(40,57): base.both(block(x-2.2,x+2.2,20.6,22.4,47.2,50,'glow',.4,'x'))
    for x in(40,57): base.both(block(x-2.2,x+2.2,20.6,22.4,-57.6,-55,'heat',.4,'x'))
    # gun bases
    base.both(lathe([(27.5,9.6),(29.6,9.6),(30.4,8.6)],['metal','amber'],n=20,caps=(False,True)).xf(t=(PX,0,24)))
    base.both(lathe([(30.5,10.6),(32.8,10.6),(33.6,9.6)],['metal','amber'],n=20,caps=(False,True)).xf(t=(PX,0,-34)))
    # ---- running gear: wide lugged drums, the shrouds leave the end ones exposed
    def drum(r,n):
        w=11.6; c=lathe([(-w,r*.45),(-w,r*.72),(-w+.8,r*.9),(w-.8,r*.9),(w,r*.72),(w,r*.45)],['metal','dark','rubber','dark','metal'],'x',16,(False,False))
        hub=lathe([(w-1.6,r*.45),(w-1.6,r*.2),(w+.7,r*.16)],['dark','metal'],'x',10,(False,True)); 
        c=c+hub+hub.xf(rot('y',180)); c.ao=False
        l=[]
        for s in(0,1):
            for k in range(n):
                a=(k+.5*s)/n*360; h=np.pi*r*.36/n
                sk=2.1*r/11
                x0,x1=(.35,w-.3) if s else(-w+.3,-.35); z0,z1=(sk,-sk) if s else(-sk,sk)
                rr,r2=r*.86,r
                A=[(x0,rr,z0-h),(x1,rr,z1-h),(x1,rr,z1+h),(x0,rr,z0+h)]; B=[(x0+.4,r2,z0-h*.7),(x1-.4,r2,z1-h*.7),(x1-.4,r2,z1+h*.7),(x0+.4,r2,z0+h*.7)]
                l.append((s,loft([A,B],'lug',(False,True)).xf(rot('x',a))))
        return c,[x for s,x in l]
    for i,(z,r,n) in enumerate([(45.5,11,13),(27,8.4,10),(11,8.4,10),(-16.5,8.4,10),(-33.5,8.4,10),(-52.5,11,13)]):
        w=base.child('wheels%d'%(i+1),(0,r,z)); key=(r,n)
        c=_dr.setdefault(key,None) or _dr.__setitem__(key,drum(r,n)) or _dr[key]
        at=[(-PX,0,0),(PX,0,0)]
        w.add(c[0],at)
        for l in c[1]: l.ao=False; w.add(l,at)
    # ================= main turret
    T=base.child('railturret1',(0,34,-6))
    half=[(9,27),(18.5,17),(24,-2),(23.5,-19),(16,-30)]; plan=half+[(-x,z) for x,z in half[::-1]]
    def tm(n,c):
        if n[1]<-.1: return 'dark'
        if abs(n[1])<.05 and c[1]<9 and abs(c[0])>14: return 'line'
        if .2<n[1]<.95 and abs(n[0])>.45: return 'team'
        return 'armor'
    T.add(stack(plan,[(.2,5),(5.2,0),(8.2,0),(15.5,[7,7,6.5,6,5,6,6.5,7,7,5] )],tm))
    # roof: long spine over the breech, hatch, sight, capacitor bank
    T.add(stack([(5.5,13),(8.5,6),(8.5,-24),(-8.5,-24),(-8.5,6),(-5.5,13)],[(14.5,0),(17,0),(18.6,1.8)],'armor2',caps=(False,True)))
    T.both(slabon([(10.2,15.5,-14),(10.2,15.5,4),(13.5,15.5,4),(16,15.5,-6),(16,15.5,-14)][::1],.9,.5,'armor'))
    for k in range(4): 
        T.add(lathe([(-10,3.1),(-9.2,3.6),(-5.6,3.6),(-5.6,2.6),(5.6,2.6),(5.6,3.6),(9.2,3.6),(10,3.1)],['metal','metal','metal','glow','metal','metal','metal'],'x',10).xf(t=(0,10.6+[2.6,1.6,.2,-2.2][k],-23.5-[0,5.2,9.6,12.6][k]))) if k<3 else None
    T.both(stack([(-36,3),(-28,2),(-20,6),(-20,13),(-29,13.5),(-36,10)],[(10,.6),(10.8,0),(15,0),(16.5,1.6)],'armor','x'))
    T.add(lathe([(15.2,4.6),(17.2,4.6),(17.4,3.9),(18.6,3.9),(19.6,3)],['metal','dark','glow','armor2'],n=14,caps=(False,True)).xf(t=(13,0,-9)))
    T.add(block(-16,-10.5,15.4,19.8,-12,-4.5,'armor2',.9)); T.add(block(-15,-11.5,16.6,18.9,-4.8,-3.9,'glow',.25,'x'))
    for x,h in((-18.5,15),(18.5,11)): T.add(lathe([(9,.9),(12,.8),(12.2,.3),(12+h,.18)],['dark','metal','dark'],n=5).xf(t=(x,0,-21)))
    # smoke dischargers on the cheeks
    for k in range(3): T.both(lathe([(0,1.25),(4.2,1.25),(4.2,.8),(3,.7)],['dark','metal','dark'],'z',8,(False,True)).xf(rot('y',38)@rot('x',-22),(22.6-k*.7,9.4,.5+k*3.2)))
    # ---- railgun
    B=T.child('railbarrel1',(0,14,12))
    B.add(stack([(-8.2,-5.5),(8.2,-5.5),(9.4,-3),(9.4,2.6),(6.4,5.6),(-6.4,5.6),(-9.4,2.6),(-9.4,-3)],[(-7,1.5),(-4,0),(6,0),(12,2.2)],'armor2','z'))
    B.both(stack([(1.7,-4.2),(6.6,-4.2),(7.4,-2.6),(7.4,2.6),(5.4,4.6),(1.7,4.6)],[(8,.0),(27,0),(30,[0,.6,1,1,.8,0])],'armor','z'))        # thick armoured root
    B.both(stack([(1.7,-3.4),(5.2,-3.4),(6,-2.2),(6,2.2),(4.8,3.6),(1.7,3.6)],[(28,0),(66,[0,.4,.8,.8,.4,0])],'metal','z',(False,False)))     # rails
    B.add(box(-1.75,1.75,-1.4,1.7,11,78,'rail',('-z','+z'))); B.add(box(-2.4,2.4,-4.4,-1.3,11,66,'dark',('-z','+y')))
    cl=stack([(-5.6,-5),(5.6,-5),(7.2,-3),(7.2,3),(5.2,5),(-5.2,5),(-7.2,3),(-7.2,-3)],[(0,.8),(.8,0),(3.7,0),(4.5,.8)],lambda n,c:'team' if n[1]>.2 else 'armor2','z'); B.add(cl,[(0,0,z) for z in(29,40.5,52)])
    mz=stack([(1.9,-4.3),(5.8,-4.3),(7.4,-2.6),(7.4,2.6),(5.6,4.7),(1.9,4.7)],[(62,.7),(64,0),(73.5,0),(76,0),(84,[0,1.2,2.2,2,1.6,0])],lambda n,c:'armor2' if c[2]>77 else 'amber' if c[2]>73.4 else 'armor','z'); B.both(mz)
    B.child('railfirepoint1',(0,0,84))
    # ================= pulse lasers on the front pods, lightning cannons on the rear pods
    def pulse_t():
        return [lathe([(0,7.4),(1.8,7.4),(2.8,6.2)],['dark','armor2'],n=16,caps=(False,True)),
                block(-5.6,-3.9,2,9.6,-3.6,3.6,'armor2',.7,'x'),block(3.9,5.6,2,9.6,-3.6,3.6,'armor2',.7,'x')]
    def pulse_b():
        L=[stack([(-3.7,-3.2),(3.7,-3.2),(3.7,1.6),(2.2,3.8),(-2.2,3.8),(-3.7,1.6)],[(-9,1.2),(-7.5,0),(5,0),(8.5,1.1)],lambda n,c:'team' if n[1]>.5 else 'armor','z')]
        L+=[lathe([(8,2.7),(12,2.7),(12,2),(21,1.8),(21,2.5),(24,2.5),(24,1.8),(27,1.8),(27,2.9),(31,2.6),(31,1.5),(29.6,1.2)],['metal','metal','metal','glowR','glowR','glowR','metal','dark','dark','dark','glowR'],'z',12,(False,True))]
        s=stack([(5.9,-3.4),(9.6,-3.0),(10.4,1.5),(5.9,4.4)],[(1.6,0),(3.4,0)],'armor','z'); s=s.xf(rot('y',24),(-.2,0,2)); L+=[s,s.mirror()]
        L+=[lathe([(-11.5,1.5),(-10.8,2),(-4.5,2)],['metal','armor2'],'z',10,(True,False)).xf(t=(x,.4,0)) for x in(-1.9,1.9)]
        return L
    def bolt_t():
        return [lathe([(0,8.6),(2,8.6),(3,7.4)],['dark','armor2'],n=16,caps=(False,True)),
                block(-7.4,-5.4,2.4,11.6,-4.2,4.2,'armor2',.8,'x'),block(5.4,7.4,2.4,11.6,-4.2,4.2,'armor2',.8,'x')]
    def bolt_b():
        L=[lathe([(-9,2.6),(-7.5,4.4),(-1,5.2),(1,5.2),(1,3.4),(2.4,3.4),(2.4,5),(4,5),(4,3.2),(5.4,3.2),(5.4,4.5),(7,4.5),(7,2.6),(8.6,2.2),(8.6,1.4),(11,1.2)],
             ['metal','armor','armor','metal','glowP','metal','metal','metal','glowP','metal','metal','metal','glowP','metal','glowP'],'z',14,(True,False)),
           lathe([(10.4,0),(11.4,2.1),(13.2,2.9),(15,2.1),(16,0)],'glowP','z',10,(False,False))]
        for a in(45,135,225,315):   # four arc prongs, as on the original
            R=rot('z',a); L.append(loft([[(x*s1+o,y*s2,z) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))] for z,o,s1,s2 in((-5,5.2,1.2,1.9),(2,7,1.3,1.9),(11,7.4,1.0,1.4),(19,4.3,.45,.6))],
                                           lambda n,c:'team' if c[2]<2 else('armor' if c[2]<11 else 'metal')).xf(R))
        return L
    pt,pb,bt,bb=pulse_t(),pulse_b(),bolt_t(),bolt_b()
    for i,s in((1,1),(2,-1)):
        t=base.child('burstturret%d'%i,(s*PX,30.2,24)); b=t.child('burstbarrel%d'%i,(0,6.2,0)); b.child('burstfirepoint%d'%i,(0,0,31.5))
        for p in pt: t.add(p)
        for p in pb: b.add(p)
    for i,s in((1,1),(2,-1)):
        t=base.child('missileturret%d'%i,(s*PX,33.4,-34)); b=t.child('missilebarrel%d'%i,(0,7.6,0)); b.child('missilefirepoint%d'%i,(0,0,19.5))
        for p in bt: t.add(p)
        for p in bb: b.add(p)
    # ================= painted details: kind, piece, centre, normal, up, width, height, mirrored?
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    F,U=(0,0,1),(0,1,0)
    d('text','railturret1',(0,18.6,-1.2),U,F,10.5,8.5,False,text='07')
    d('hatch','railturret1',(0,18.6,-11),U,F,8,6.5,False)
    d('vent','railturret1',(0,18.6,-18.5),U,F,11,5.5,False)
    d('vent','base',(57,20,-31),(1,0,0),U,5,3)
    d('hazard','base',(30,24,26),U,F,4,15); d('hazard','base',(30,26.5,-29.5),U,F,4,18)
    d('text','base',(50.2,25.4,45.2),(0,.83,.55),(0,.55,-.83),9,5.4,False,text='07'); d('text','base',(-50.2,25.4,45.2),(0,.83,.55),(0,.55,-.83),9,5.4,False,text='07')
    d('stripe','base',(0,26,-58.9),(0,0,-1),U,20,1.5,False)
    d('vent','railbarrel1',(0,5.6,0),U,F,8,7,False)
    return dict(root=base,decals=D,name='lozmammoth',radius=67.,height=64.,mid=(0,30.,0))
_dr={}
