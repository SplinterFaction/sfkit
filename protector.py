"""Protector, Loz Alliance tier 2 shield tank, unarmed. Piece names and tree match ref/lozprotector.s3o.
Plan: a manta / arrowhead: single wheel in a fork at the point, wide swept wings over the rear wheel pairs,
a swallow tail, and on each wing a big shield emitter (cyan sphere in a crown of curved vanes) fed by glowing conduits
from a capacitor on the spine."""
from kit import *
SC=.6                                     # design units -> elmos
E=lambda *a: tuple(x/SC for x in a)
def ccw(p):
    p=[tuple(map(float,x)) for x in p]
    return p if area2(np.array(p))>0 else p[::-1]
def drum(r,w,n):
    c=lathe([(-w,r*.45),(-w,r*.72),(-w+.8,r*.9),(w-.8,r*.9),(w,r*.72),(w,r*.45)],['metal','dark','rubber','dark','metal'],'x',16,(False,False))
    hub=lathe([(w-1.4,r*.45),(w-1.4,r*.2),(w+.6,r*.16)],['dark','metal'],'x',10,(False,True))
    c=c+hub+hub.xf(rot('y',180)); c.ao=False; L=[]
    for s in(0,1):
        for k in range(n):
            a=(k+.5*s)/n*360; h=np.pi*r*.36/n; sk=2.1*r/11
            x0,x1=(.35,w-.3) if s else(-w+.3,-.35); z0,z1=(sk,-sk) if s else(-sk,sk)
            A=[(x0,r*.86,z0-h),(x1,r*.86,z1-h),(x1,r*.86,z1+h),(x0,r*.86,z0+h)]; B=[(x0+.4,r,z0-h*.7),(x1-.4,r,z1-h*.7),(x1-.4,r,z1+h*.7),(x0+.4,r,z0+h*.7)]
            l=loft([A,B],'lug',(False,True)).xf(rot('x',a)); l.ao=False; L.append(l)
    return [c]+L
def build():
    base=Piece('base',(0,0,0)); D=[]
    def sec(z,*h): r=[(x,y) for x,y in h]; return [(x,y,z) for x,y in r]+[(-x,y,z) for x,y in r[::-1]]
    def hm(n,c):
        if n[1]<-.3: return 'dark'
        if .3<n[1]<.97 and n[2]>.25: return 'team'
        if n[1]>.3: return 'armor'
        return 'armor2'
    WR=6.4                                # wheel radius, all wheels
    EC=(27,-22)                           # emitter centre (x,z) on the right wing
    # ---- lower hull: arrowhead keel with a fork for the nose wheel, narrow at the back to clear the wheel pairs
    lo=[(5.5,24),(5.5,37),(8.5,41),(13,38),(30,13),(31,-27),(27,-34),(19,-34),(14,-27),(10,-27),(10,-33)]
    base.add(stack(ccw(lo+[(-x,z) for x,z in lo[::-1]]),[(4,2),(7,0),(14,0)],hm,'y',(False,False)))
    # ---- wings: the full manta plan, a thick plate over the wheels, swept leading edges sloped as a wedge
    up=[(5.5,24),(5.5,37),(8.5,41),(13,38),(40,8),(47,1),(48,-29),(44,-34),(19,-34),(14,-27),(10,-27),(10,-33)]
    P=ccw(up+[(-x,z) for x,z in up[::-1]])
    def wi(a,b):
        dx,dz=b[0]-a[0],b[1]-a[1]; L=np.hypot(dx,dz)
        if abs(dx)>.3*L and abs(dz)>.3*L and (a[1]+b[1])/2>0: return 4.5     # leading edges
        return 1.5
    base.add(stack(P,[(13.4,1),(14.6,0),(17.4,[wi(a,b) for a,b in zip(P,P[1:]+P[:1])])],hm,'y',(True,True)))
    # ---- spine: raised body from the fork to the tail
    S=[sec(25,(5.5,16),(5.5,19.5),(3.5,21)),sec(16,(9,16),(9,21.5),(5,23.5)),sec(-4,(12.5,16),(12.5,23),(7,25.5)),
       sec(-24,(11,16),(11,22.5),(6.5,24.5)),sec(-33,(9,16),(9,19.5),(5,21))]
    def bm(n,c):
        if n[1]<-.3: return 'dark'
        if n[2]<-.8: return 'armor2'
        if abs(n[0])>.6: return 'armor2'
        if n[2]>.5: return 'team'
        return 'armor'
    base.add(loft(S,bm))
    base.add(slabon([(-4.5,24.1,-25),(4.5,24.1,-25),(4.5,21.2,-32.5),(-4.5,21.2,-32.5)],.8,.4,'grille','armor2'))
    for x in(-6,0,6): base.add(block(x-2.2,x+2.2,9,11,-34.4,-33.4,'heat',.3,'z'))
    # team chevrons along the leading edges, lamps in the fork prongs and wing roots
    d0=np.array([27.,-30]); d0/=np.linalg.norm(d0); n0=np.array([-d0[1],d0[0]]); n0=-n0 if n0[0]>0 else n0
    A0=np.array([13.,38]); q=[A0+d0*11+n0*5.5,A0+d0*31+n0*5.5,A0+d0*33+n0*13.5,A0+d0*11+n0*13.5]
    base.both(slabon([(x,17.4,z) for x,z in q],1.,.5,'team','armor2'))
    base.both(block(7,11,13.2,15,39.6,40.8,'glow',.3,'x'))
    base.both(box(47.2,47.8,13.6,15.4,-26,-4,'glow',('-x',)))
    # outer fender edge plates over the wheels, a team strip on top of each
    base.both(slabon([(41.5,17.4,-27),(45.5,17.4,-27),(45.5,17.4,-3),(41.5,17.4,0)],1.,.5,'team','armor2'))
    base.both(slabon([(48,12.5,-29),(48,12.5,-17),(48,16.5,-17),(48,16.5,-29)],.9,.4,'armor2'))
    base.both(slabon([(48,12.5,-15),(48,12.5,-3),(48,16.5,-3),(48,16.5,-15)],.9,.4,'team','armor2'))
    # ---- capacitor on the spine; conduits with a glowing line out to each emitter
    CZ=-8
    cap=lathe([(23,6.4),(24.6,6.4),(25.2,5.2),(27.4,5.2),(27.8,6),(29.4,6),(30.8,3.8),(31.2,0)],
              ['armor2','armor2','glowC','armor2','armor2','armor','glowC'],n=16,caps=(False,False))
    base.add(cap.xf(t=(0,0,CZ)))
    for k in range(4): base.add(box(-.7,.7,23.4,29.6,5.4,7.2,'armor2',('-z','-y')).xf(rot('y',45+90*k),(0,0,CZ)))
    a=np.array([4.8,24.2,CZ-2.2]); b=np.array([EC[0]-8.6,18.6,EC[1]+3.9])
    base.both(beam(a,b,3.6,2.6,lambda n,c:'team' if n[1]>.6 else ('dark' if n[1]<-.5 else 'armor2'),caps=(False,True)))
    base.both(beam(a+(0,1.4,0),b+(0,1.4,0),1.1,.6,'glowC',caps=(False,False)))
    # emitter pads on the wings
    base.both(lathe([(16.4,10.5),(17.4,10.5),(18,9.6)],['armor2','metal'],n=24,caps=(False,True)).xf(t=(EC[0],0,EC[1])))
    # axle struts to the wheel pairs, fork hub for the nose wheel
    st=lathe([(29,2),(33.6,2),(33.6,1.4)],['metal','metal'],'x',10,(False,True))
    for z in(E(0,0,-6.04)[2],E(0,0,-13.95)[2]): base.both(st.xf(t=(0,WR,z)))
    base.both(lathe([(4,1.6),(6.5,1.6)],['metal'],'x',10,(True,False)).xf(t=(0,WR,E(0,0,19.76)[2])))
    # ---- wheels
    front=drum(WR,3.8,10); pair=drum(WR,5.4,11)
    w=base.child('wheels1',(0,WR,E(0,0,19.76)[2]))
    for p in front: w.add(p)
    for i,z in((2,-6.04),(3,-13.95)):
        w=base.child('wheels%d'%i,(0,WR,E(0,0,z)[2]))
        for p in pair: w.add(p,[(-39,0,0),(39,0,0)])
    # ================= shield emitters: the pieces' origins stay on the centre line, geometry out on the wings
    EO=E(0,14.48,0)
    def emitter():
        L=[]
        L.append(lathe([(18,9.4),(19.6,9.4),(20.4,8.4),(21.4,7.2),(22,4.8)],['armor2','armor','team','armor2'],n=20,caps=(False,True)))
        sph=[(27+6.2*np.sin(t),6.2*np.cos(t)) for t in np.radians(np.linspace(-90,90,9))]
        sph[0]=(sph[0][0],0.); sph[-1]=(sph[-1][0],0.)
        L.append(lathe(sph,['metal','metal','metal','glowC','glowC','glowC','glowC','glowC'],n=16,caps=(False,False)))
        # stem under the sphere
        # crown of six curved vanes, glow shows between them
        C=[(7.8,19.6,4.4,1.6),(10.8,23.4,4.4,1.4),(11.4,27.4,3.8,1.3),(9.6,31.4,3.0,1.2),(6.2,33.6,2.0,1.1)]
        def vm(n,c):
            if n[1]>.45: return 'team'
            return 'armor' if n[0]>.3 else 'armor2'
        v=loft([[(r-t/2,y,-w/2),(r+t/2,y,-w/2),(r+t/2,y,w/2),(r-t/2,y,w/2)] for r,y,w,t in C],vm,(False,True))
        for k in range(6): L.append(v.xf(rot('y',k*60+30)))
        # halo ring tying the vane tips together
        L.append(lathe([(29.6,10.2),(29.6,12.4),(30.4,12.4),(30.4,10.2),(29.6,10.2)],['armor2','armor2','glowC','armor2'],n=24,caps=(False,False),smooth=False))
        return [p.xf(t=(EC[0],0,EC[1])).xf(t=tuple(-x for x in EO)) for p in L]
    EM=emitter()
    e1=base.child('emitter1',EO); e2=base.child('emitter2',EO)
    for p in EM: e1.add(p); e2.add(p.mirror())
    # ================= painted details
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    F,U=(0,0,1),(0,1,0)
    sl=nrm((0,20,2.))
    d('text','base',(0,24.6,4),sl,F,7,5,False,text='15')
    d('vent','base',(0,24.8,-17),U,F,7,4,False)
    d('hazard','base',(40,17.4,-31.5),U,F,9,2.2)
    return dict(root=base,decals=D,name='lozprotector',radius=30.,height=20.3,mid=(0,9.128350257873535,0),scale=SC,dirt_top=7)
