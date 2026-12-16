"""Originator, Federation tier 1 air builder: a hovering heron-like bird with four nano arms hanging under it like folded legs.
Beaked body with shoulder sponsons at the four corners, short feathered stub wings each carrying a rear-blowing thruster, a small fan tail.
Each arm: an amber shoulder drum, an armoured upper limb swept down-forward (or down-back), an elbow drum and the Fed commander's
claw head (three claws round a team-glowing tip) pointing straight down. Nothing on it moves in the script. Built in elmos, scaled by 1/SC."""
from fedairkit import *
from fedcom import nanoarm
from legs import bar2
SC=.35

def build():
    base=Piece('base',(0,14,0)); D=[]
    sec=lambda z,*h:[(x,y,z) for x,y in h]+[(-x,y,z) for x,y in h[::-1]]
    def hm(n,c):
        if n[1]>.3: return 'armor'
        return 'armor2'
    # ================= body: beak, chest, slim waist, hips, tapering tail
    base.add(loft([sec(22.9,(.3,-.4),(.35,-.1),(.3,.2)),
                   sec(20.2,(1.4,-1.4),(1.8,.4),(1.0,1.5)),
                   sec(16.5,(3.0,-2.4),(3.8,.8),(2.4,3.0)),
                   sec(13.0,(3.6,-2.8),(4.6,.6),(3.0,3.6)),
                   sec(8.0,(4.4,-3.4),(5.8,.4),(4.0,4.4)),
                   sec(2.0,(3.4,-3.0),(4.4,.4),(3.0,4.2)),
                   sec(-6.0,(4.6,-3.2),(5.8,.4),(4.0,4.4)),
                   sec(-13.5,(3.6,-2.6),(4.8,.4),(3.2,3.6)),
                   sec(-18.5,(2.0,-1.4),(2.6,.6),(1.8,2.4))],hm))
    base.both(block(1.4,2.35,1.2,1.8,16.6,18.4,'glowO',.1,'x'))                                    # eyes
    base.add(slabon([(-2.4,3.76,12),(2.4,3.76,12),(3.2,4.4,8),(-3.2,4.4,8)],.4,.18,'team','armor2'))
    base.add(slabon([(-2.6,4.33,-1),(2.6,4.33,-1),(3.2,4.4,-6),(-3.2,4.4,-6)],.4,.18,'team','armor2'))
    base.add(slabon([(-1.6,3.1,15.8),(1.6,3.1,15.8),(2.2,3.6,13.2),(-2.2,3.6,13.2)],.3,.15,'armor2','armor2'))
    base.add(underplate([(-2.4,9),(2.4,9),(2.4,-6),(-2.4,-6)],-3.35,.3))
    for a in(-30,0,30):                                                                              # fan tail
        r=np.radians(a); base.add(feather((np.sin(r)*1.0,-16.5),(np.sin(r)*5.6,-16.5-np.cos(r)*6.2),2.4,2.4,1.7-abs(a)*.01,.6,'team' if a==0 else 'armor'))
    # wing root fairings
    base.both(plate([(3.4,7.0),(6.2,5.2),(6.8,-5.6),(3.4,-7.6)],-.8,1.1,'armor',.4))
    # ================= shoulder pods at the four corners, each on two struts
    sp=lambda n,c:'armor2' if n[1]<-.3 else('team' if n[1]>.6 else 'armor2')
    for z in(12,-11.4):
        zz=(z-3.4,z+3.4)
        base.both(stack(ccw([(6.6,zz[0]),(10.6,zz[0]+.8),(11.2,z),(10.6,zz[1]-.8),(6.6,zz[1])]),[(-.6,.5),(.2,0),(2.4,0),(3.0,.6)],sp,'y'))
        for dz in(-1.9,1.9): base.both(beam((3.2,1.2,z+dz),(7.0,1.6,z+dz),.9,1.0,'metal'))
    # ================= nano arms
    k=.5
    drum=lathe([(-1.5,1.5),(1.5,1.5)],['amber'],'x',12,(True,True))
    up=bar2((0,0),(-9.9*.96,7.3*.96),2.2,1.6,2.6,1.7,lambda n,c:'armor2' if n[1]<-.5 else('team' if n[2]>.45 and n[1]>-.3 else 'armor2' if abs(n[0])>.6 else 'armor'))
    cl=nanoarm(k)[2:]                                                                               # head, glow tip, three claws (fedcom)
    claw=[p.xf(rot('x',90),(0,16*k-3.7,0)) for p in cl]
    elbow=lathe([(-1.1,1.1),(1.1,1.1)],['amber'],'x',10,(True,True))
    for i,(x,z,f) in enumerate(((-9,12,1),(9,12,1),(9,-11.4,-1),(-9,-11.4,-1))):
        R=rot('y',0 if f>0 else 180)
        A=base.child('nanoarm%d'%(i+1),(x,0,z))
        A.add(drum); A.add(up.xf(R))
        N=A.child('nano%d'%(i+1),(0,-9.9,7.3*f if f>0 else -7.2))
        N.add(elbow)
        for p in claw: N.add(p if f>0 else p.xf(R))
        N.child('nanopoint%d'%(i+1),(0,-3.7,0))
    # ================= swept stub wings: two rows of stepped coverts, three primaries, a thruster each
    wing=[(-7.8,4.6),(-2,5.2),(6,3.4),(13.4,-1.0),(13.4,-4.0),(11,-5.6),(9.6,-4.8),(7.8,-7.2),(5.8,-6.2),(3.8,-8.6),(0,-8.0),(-7.8,-6.4)]
    Wp=[plate(wing,-.5,.6,'armor',.3),underplate([(-6,3.6),(9,1.6),(9,-4.6),(-6,-5.4)],-.5,.25)]
    for j,(x,le) in enumerate(((-.5,5.0),(2.0,4.5),(8.0,1.9),(10.8,.4))):
        Wp.append(feather((x,le-.5),(x+1.0,le-6.0),2.8,2.6,.75,.45,'team'))
        Wp.append(feather((x+.6,le-5.0),(x+1.4,le-9.6),2.8,2.6,.6,.4,'armor'))
    for i,(b,t) in enumerate((((12.6,-1.0),(18.4,-2.4)),((12.4,-3.4),(17.8,-6.0)),((11.2,-5.2),(15.2,-9.0)))):
        Wp.append(feather(b,t,2.4,2.2,.1-.15*i,.6,'team' if i==1 else 'armor'))
    Wp.append(nacelle(9.6,1.6).xf(t=(5.1,.4,-8.4)))
    for s,nm in((1,'wing1'),(-1,'wing2')):
        Wg=base.child(nm,(s*12,0,0))
        for p in Wp: Wg.add(p if s>0 else p.mirror())
    base.child('thruster1',(17.1,.4,-8.7)); base.child('thruster2',(-17.1,.4,-8.7))
    order=['wing1','wing2','nanoarm1','nanoarm2','nanoarm3','nanoarm4','thruster1','thruster2']
    ch=base.children[:]; base.children=[[c for c in ch if c.name==n][0] for n in order]
    tree_scale(base,1/SC); airlift(base,SC)
    k_=1/SC
    for z in(12,-11.4): D.append(dict(kind='hazard',piece='base',c=V(8.9,3.01,z)*k_,n=nrm((0,1,0)),up=nrm((0,0,1)),w=3.0*k_,h=.9*k_,mir=True))
    return dict(root=base,decals=D,name='fedairengineer',radius=23.8,height=19.2,mid=(0,14.,0),scale=SC,dirt_top=0,palette=FED)
