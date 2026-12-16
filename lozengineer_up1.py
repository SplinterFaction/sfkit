"""Architect, Loz builder (tier 1): a six-wheeled works truck. Cab at the bow, a turntable with two folding nano booms amidships, two material tanks at the stern.
Pieces: base > wheels1..3, dirt, nanoturret > nanoarm1,2 > nanopoint1,2"""
from kit import *
SC=.5
def ccw(p):
    p=[tuple(map(float,x)) for x in p]
    return p if area2(np.array(p))>0 else p[::-1]
def build():
    base=Piece('base',(0,0,0)); D=[]
    def sec(z,*h): return [(x,y,z) for x,y in h]+[(-x,y,z) for x,y in h[::-1]]
    top=lambda n,c:'dark' if n[1]<-.3 else('armor' if n[1]>.6 else 'armor2')
    # ---- chassis: narrow spine between the wheels, flat bed behind the cab
    base.add(loft([sec(33,(9,6),(13,8),(13,11),(10,13)),sec(26,(11,5),(17,8),(17,14),(14,17)),sec(-33,(11,5),(17,8),(17,14),(14,17)),sec(-39,(9,7),(14,9),(14,13),(11,15))],top))
    # ---- cab: wedge with a wide visor
    base.add(loft([sec(38,(8,10),(12,11),(12,13),(9,14.4)),sec(28,(10,10),(15.5,12),(15.5,17),(11.5,23)),sec(15,(10,10),(15.5,12),(15.5,18),(11.5,25.5)),sec(10.5,(10,10),(14.5,12),(14.5,17),(10.5,23))],
        lambda n,c:'dark' if n[1]<-.3 else('armor2' if abs(n[0])>.8 or n[2]<-.5 else 'armor')))
    g=lambda x,z:np.array([x,14.4+(38-z)*.86,z])
    base.add(slabon([g(-8.6,36),g(8.6,36),g(10.2,30.4),g(-10.2,30.4)],1.1,.5,'glow','armor2'))
    r=lambda x,z:np.array([x,23+(28-z)/13*2.5,z])
    base.both(slabon([r(1.4,27),r(9.8,27),r(9.8,16.2),r(1.4,16.2)],1.2,.55,'team','armor2'))
    base.add(stack(ccw([(-11,36),(11,36),(15,32),(15,38),(9,43),(-9,43),(-15,38),(-15,32)]),[(5.5,1),(7,0),(10,0),(12,[1]*8)],top,'y'))         # bumper
    # ---- wheel arches: long shoulder each side, notched between the wheels
    AR=ccw([(16,34),(27,34),(31,29),(31,13),(27,8.5),(27,4),(31,0),(31,-33),(27,-38),(16,-38)])
    def am(n,c):
        if n[1]<-.3: return 'dark'
        if .2<n[1]<.97: return 'team'
        return 'armor' if n[1]>.3 else 'armor2'
    ins=[]
    for a,b in zip(AR,AR[1:]+AR[:1]): ins.append(.4 if (a[0]+b[0])/2<17 else 3.2)
    base.both(stack(AR,[(11.4,.8),(12.4,0),(14.6,0),(17.6,ins)],am,'y'))
    base.both(block(20,25.5,11.6,14,33.4,35.2,'glow',.4,'x'))
    base.both(block(19,26,12.4,14.6,-39,-37.4,'heat',.4,'z'))
    for z0,z1 in((-31,-17),(-14,-2)): base.both(slabon([(18.6,17.6,z0),(26.6,17.6,z0),(26.6,17.6,z1),(18.6,17.6,z1)][::-1],1.1,.5,'armor2'))
    # ---- two material tanks on the bed
    tk=lathe([(-11,2),(-9.6,5),(-8,6.2),(-5.2,6.2),(-5.2,6.8),(-3,6.8),(-3,5.4),(3,5.4),(3,6.8),(5.2,6.8),(5.2,6.2),(8,6.2),(9.6,5),(11,2)],
        ['metal','metal','armor','armor2','armor2','armor2','glow','armor2','armor2','armor2','armor','metal','metal'],'z',14)
    base.add(tk,[(7.2,22.2,-28),(-7.2,22.2,-28)])
    base.both(block(12.6,15.2,16.4,23,-36,-20,'armor2',.7))
    base.add(block(-2,2,17,25.5,-37.5,-18.5,'armor2',.7))
    # ---- wheels
    R=7.2; w=5.4
    c=lathe([(-w,R*.45),(-w,R*.74),(-w+.7,R*.9),(w-.7,R*.9),(w,R*.74),(w,R*.45)],['metal','dark','rubber','dark','metal'],'x',14,(False,False))
    hub=lathe([(w-1.2,R*.45),(w-1.2,R*.24),(w+.4,R*.18)],['dark','metal'],'x',8,(False,True)); c=c+hub+hub.xf(rot('y',180)); c.ao=False; W=[c]; n=8
    for s in(0,1):
        for k in range(n):
            a=(k+.5*s)/n*360; h=np.pi*R*.38/n; x0,x1=(.3,w-.3) if s else(-w+.3,-.3); z0,z1=(1,-1) if s else(-1,1)
            l=loft([[(x0,R*.86,z0-h),(x1,R*.86,z1-h),(x1,R*.86,z1+h),(x0,R*.86,z0+h)],[(x0+.3,R,z0-h*.7),(x1-.3,R,z1-h*.7),(x1-.3,R,z1+h*.7),(x0+.3,R,z0+h*.7)]],'lug',(False,True)).xf(rot('x',a)); l.ao=False; W.append(l)
    for i,z in enumerate((21.5,-9,-26)):
        q=base.child('wheels%d'%(i+1),(0,R,z))
        for p in W: q.add(p,[(-25,0,0),(25,0,0)])
    base.child('dirt',(0,0,-39))
    # ---- turntable
    base.add(lathe([(16.5,12.4),(20.4,12.4),(21,11.4)],['metal','amber'],n=24,caps=(False,True)).xf(t=(0,0,-4)))
    T=base.child('nanoturret',(0,21,-4))
    T.add(stack(ccw([(-7,-9),(7,-9),(10,-4),(10,5),(6,9),(-6,9),(-10,5),(-10,-4)]),[(.1,1),(1.4,0),(5,0),(8.4,2.6)],lambda n,c:'dark' if n[1]<-.3 else('team' if n[1]>.3 else 'armor2'),'y',(False,True)))
    T.add(block(-12.2,12.2,6.6,12,-4.4,1,'armor2',1.2,'x'))
    T.add(lathe([(8,2.6),(12.4,2.2),(13,3),(14.6,3),(15.2,2.2)],['armor2','armor2','amber','amber'],n=10,caps=(False,True)).xf(t=(0,0,-1.6)))     # warning beacon
    # ---- folding booms with the commander's nano head
    k=1.5; hy,hz=3.,19.
    lm=lambda n,c:'team' if n[1]>.45 else('armor' if abs(n[0])<.6 else 'armor2')
    A0=lathe([(-3.2,2.2),(-3.2,3.6),(3.2,3.6),(3.2,2.2)],['metal','amber','metal'],'x',12)
    sg=[A0,beam((0,.5,-1),(0,9.6,9.6),5,5.4,lm,taper=.8),lathe([(-2.9,1.6),(-2.9,2.9),(2.9,2.9),(2.9,1.6)],['metal','amber','metal'],'x',12).xf(t=(0,9.8,10)),
        beam((0,9.8,10),(0,hy+.6,hz+3),4.2,4.4,lm,taper=.85),beam((0,-2.2,3.5),(0,4.6,12),1.5,1.5,'metal')]
    head=[lathe([(0,1.4*k),(1.6*k,2.2*k),(2.2*k,3.2*k),(4.2*k,3.2*k),(4.8*k,2.6*k)],['armor2','armor2','metal','armor2'],'z',12,(True,True)),
          lathe([(4.6*k,2*k),(6*k,2.2*k),(7.4*k,1.6*k),(8.2*k,0)],['rail','rail','rail'],'z',12,(False,False))]
    for a in(62,-62,180):
        q=rot('z',a); head.append(beam((0,2.8*k,3*k),(0,4*k,6.8*k),1.9*k,1.1*k,'armor').xf(q)); head.append(beam((0,4.05*k,6.5*k),(0,2.2*k,10.8*k),1.7*k,1.*k,'armor2',taper=.5).xf(q))
    for i,x in((1,14.6),(2,-14.6)):
        B=T.child('nanoarm%d'%i,(x,9.4,-1.7))
        for p in sg: B.add(p)
        for p in head: B.add(p,[(0,hy,hz)])
        B.child('nanopoint%d'%i,(0,hy,hz+11.4*k))
    d=lambda kind,piece,c,n,up,w,h,mir=True,**q: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**q))
    F,U=(0,0,1),(0,1,0)
    d('hazard','base',(0,8.5,43),F,U,15,2.6,False); d('hatch','base',(22.6,18.7,-8),U,F,5.5,5.5); d('vent','base',(22.6,18.7,-24),U,F,5,8)
    return dict(root=base,decals=D,name='lozengineer_up1',radius=42.,height=24.,mid=(0,10,0),scale=SC,dirt_top=12)
