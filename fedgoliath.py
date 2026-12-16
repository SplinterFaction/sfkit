"""Goliath, Federation tier 3 assault walker: a heavy four-legged crawler under layered wedge armour.
Plan: an armoured wedge between four thick splayed legs. Two very long blue sniper lasers ride high on shoulder towers at the back,
two short fat burst-plasma cannons squat on bastions at the front corners, a stepped command spine between the towers.
Layers, so every gun turns all the way round: deck and spine front under the cannons (y < 68 in their reach),
cannon turrets under the sniper barrels (y < 80 vs > 94); the snipers carry their guns outboard on the roof of the head,
so when both aim sideways the two barrels pass each other instead of meeting.
heavy_crawler(): legs.crawler's bones and piece names, dressed as massive armoured legs (also used by fedjuggernaut)."""
from kit import *
from legs import *
SC=.8

def heavy_crawler(pelvis,H,hips,r1,up,reach,W,ya=None,team=True,i0=0):
    """same bones, names and rest pose as legs.crawler, with big boxy armoured thighs and shins and broad four-toed feet"""
    ya=ya or W*.5; i=i0
    for x,y,z,az in hips:
        hy=H+y; K=np.array((up,r1),float); A=np.array((ya-hy-up,reach-r1),float)
        dk=nrm(K); nk=np.array([-dk[1],dk[0]]); nk=nk if nk[0]>0 else -nk                # thigh: up side
        qk=lambda f,h:K*f+nk*h
        up_=lambda n,c:'dark' if n[1]<-.55 else('team' if team and n[1]>.6 else 'armor')
        T0=[xjoint(W*.62,W*.66),
            bar2((0,0),K*.96,W*1.15,W*1.0,W*1.3,W*1.08,up_),
            slabon([(-W*.46,*qk(.12,W*.66)),(W*.46,*qk(.12,W*.66)),(W*.42,*qk(.80,W*.56)),(-W*.42,*qk(.80,W*.56))],W*.16,W*.08,'team' if team else 'armor','armor2'),
            beam((0,*(K*.15-nk*W*.62)),(0,*(K*.85-nk*W*.5)),W*.34,W*.3,'metal',up=(1,0,0))]
        a=A; d=nrm(a); n=np.array([-d[1],d[0]]); n=n if n[1]>0 else -n; q=lambda f,h:a*f+n*h   # shin: front (outer) side
        sm=lambda n_,c:'dark' if n_[1]<-.6 else 'armor'
        S0=[xjoint(W*.56,W*.70),
            bar2(A*.02,A*.60,W*1.25,W*1.3,W*1.25,W*1.5,sm),
            bar2(A*.56,A*.95,W*.80,W*.62,W*.95,W*.62,'armor2'),
            slabon([(-W*.5,*q(.10,W*.66)),(W*.5,*q(.10,W*.66)),(W*.52,*q(.52,W*.77)),(-W*.52,*q(.52,W*.77))],W*.15,W*.08,'team' if team else 'armor','armor2'),
            slabon([(-W*.42,*q(.62,W*.42)),(W*.42,*q(.62,W*.42)),(W*.34,*q(.86,W*.34)),(-W*.34,*q(.86,W*.34))],W*.1,W*.05,'armor2')]
        for s_ in(-1,1):                                                                       # side panels on the shin box
            S0.append(slabon([(s_*W*.64,*(A*.14+n*W*.4)),(s_*W*.64,*(A*.14-n*W*.4)),(s_*W*.66,*(A*.52-n*W*.5)),(s_*W*.66,*(A*.52+n*W*.5))],W*.09,W*.05,'armor2'))
        S0.append(beam((0,*(A*.08-n*W*.82)),(0,*(A*.66-n*W*.6)),W*.3,W*.3,'metal',up=(1,0,0)))     # piston behind the shin
        if 0: S0.append(slabon([(-W*.5,W*.6,-W*.45),(W*.5,W*.6,-W*.45),(W*.5,W*.5,W*.75),(-W*.5,W*.5,W*.75)],W*.18,W*.09,'armor','armor2'))
        F0=[lathe([(-ya,W*.95),(-ya*.55,W*.86),(-ya*.05,W*.55),(ya*.4,W*.38)],['dark','armor2','metal'],n=8,caps=(False,True),smooth=False)]
        for k in range(4):
            F0.append(block(-W*.22,W*.22,-ya,-ya*.3,W*.55,W*1.35,lambda n,c:'dark' if n[1]<-.3 else 'armor',W*.07).xf(rot('y',-75+50*k)))
        for s in(1,-1):
            i+=1; az_=az if s>0 else -az; R=rot('y',az_); dv=np.array([np.sin(np.radians(az_)),0,np.cos(np.radians(az_))]); P=lambda v:tuple(dv*v[1]+np.array([0,v[0],0]))
            T=pelvis.child('hip%d'%i,(s*x,y,z)); S=T.child('knee%d'%i,P(K)); F=S.child('foot%d'%i,P(A))
            for p in T0: T.add(p.xf(R))
            for p in S0: S.add(p.xf(R))
            for p in F0: F.add(p.xf(R))

def sec(z,*h): r=[(x,y) for x,y in h]; return [(x,y,z) for x,y in r]+[(-x,y,z) for x,y in r[::-1]]

def build():
    H=42.; base=Piece('pelvis',(0,H,0)); D=[]
    T=base.child('torso',(0,0,0)); base.child('dirt',(0,-H+2,-6))
    W_=lambda p:p.xf(t=(0,-H,0))                     # hull is drawn in ground coordinates
    add=lambda p,at=None:T.add(W_(p),at); both=lambda p:T.both(W_(p))
    def hm(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.55: return 'armor'
        if n[1]>.2 and n[2]>.3: return 'team'
        return 'armor' if c[1]>48 else 'armor2'
    # ---- core: a long armoured wedge, deep keel
    add(loft([sec(50,(5,41),(8,44),(8,49),(5,51)),sec(41,(13,34),(21,40),(21,55),(13,60)),sec(28,(17,30),(24,35),(24,62),(17,65.5)),
              sec(-22,(17,30),(24,35),(24,63),(17,65.5)),sec(-41,(11,34),(17,38),(17,59),(11,62))],hm))
    # hip sockets: dark blocks that carry the leg drums
    for z in(22,-22): both(block(16,27,34,48,z-8,z+8,lambda n,c:'dark' if n[1]<-.3 else 'armor2',2,'x'))
    # layered glacis: three wedge plates stepping up from the nose, team chevrons on the outer pair
    g=lambda x,z:np.array([x,51+(50-z)/9*9 if z>41 else 60+(41-z)/13*5.5,z])
    both(slabon([g(1.5,48),g(5,48),g(17,34),g(17,30),g(1.5,30)][::-1],1.6,.8,'team','armor2'))
    add(slabon([g(-1,47),g(1,47),g(1,31),g(-1,31)],.9,.4,'armor2'))
    both(block(4,11,44.5,46.5,48.2,49.6,'glowO',.4,'x'))                      # sensor eyes in the nose
    both(block(14,19,37,40,42.2,43.6,'glowO',.3,'x'))
    add(block(-7,7,36,41,47,51,'armor2',1.2,'x'))                               # chin
    # side skirts: wedge armour layered over the flanks between the hips
    for z0,z1,m in((-12,12,'team'),):
        both(slabon([(24.2,40,z1+4),(24.2,40,z0-4),(24.2,60,z0),(24.2,60,z1)],2.2,1.2,'armor','armor2'))
        both(slabon([(26.4,44,z1),(26.4,44,z0),(26.4,57,z0+2),(26.4,57,z1-2)],1.4,.7,m,'armor2'))
    # deck plates
    both(slabon([(4,65.5,26),(15,65.5,26),(15,65.5,8),(4,65.5,8)][::-1],.9,.45,'armor2'))
    # ---- cannon bastions at the front corners
    BP=ccw([(-8,-9),(8,-9),(11,-2),(8,10),(-8,10),(-11,-2)])
    bas=stack([(x+25,z+30) for x,z in BP],[(57,5),(62,0),(69,0),(70,.8)],lambda n,c:'dark' if n[1]<-.3 else('armor' if n[1]>.5 else 'armor2'),'y')
    both(bas)
    both(slabon([(33.8,60,22),(36.2,60,28),(36.2,68,28),(33.8,68,22)],1.,.5,'armor2'))
    both(lathe([(69.6,10.6),(70.4,10.6),(70.9,9.8)],['metal','amber'],n=20,caps=(False,True)).xf(t=(25,0,30)))
    # ---- shoulder towers for the snipers
    TP=ccw([(-8,-12),(8,-12),(11,-5),(10,5),(4,11),(-4,11),(-10,5),(-11,-5)])
    tw=stack([(x+27,z-14) for x,z in TP],[(58,7),(64,0),(78,0),(84.5,[1,1,1.5,4,4,4,1.5,1])],lambda n,c:'dark' if n[1]<-.3 else('armor2' if c[1]<66 else 'armor'),'y')
    both(tw)
    both(slabon([(38.2,66,-22),(38.2,66,-8),(38.2,77,-9),(38.2,77,-21)],1.6,.8,'team','armor2'))    # outer tower plate
    both(slabon([(36.4,66,-8.4),(32.1,66,-4.1),(32.1,77,-4.1),(36.4,77,-8.4)],1.4,.7,'armor2'))
    both(slabon([(17.6,66,-8.4),(21.9,66,-4.1),(21.9,77,-4.1),(17.6,77,-8.4)],1.4,.7,'armor2'))
    both(block(29,33,70,76,-25.5,-24,'heat',.4,'x'))
    both(lathe([(84.2,10.4),(85,10.4),(85.5,9.6)],['metal','amber'],n=22,caps=(False,True)).xf(t=(27,0,-14)))
    # ---- command spine between the towers: stepped wedges rising to the rear
    SP=[(-38,64),(2,64),(2,66),(-6,70),(-16,78.5),(-30,78.5),(-38,73)]
    add(stack(SP,[(-12,1.2),(-10.8,0),(10.8,0),(12,1.2)],lambda n,c:'dark' if n[1]<-.3 else('team' if n[1]>.3 and n[2]>.3 else 'armor' if n[1]>.5 else 'armor2'),'x'))
    add(stack([(-36,78),(-18,78),(-20,82),(-34,82)],[(-8,.8),(-7.2,0),(7.2,0),(8,.8)],lambda n,c:'grille' if n[1]>.9 else 'armor2','x',(True,True)))
    add(block(-8,8,70.6,72.6,-6.9,-5.2,'glowO',.4,'x'))                     # visor slit
    for x in(-5,5): add(lathe([(78.4,1.6),(80,1.4),(80.3,.6),(91,.25)],['dark','metal','dark'],n=5).xf(t=(x,0,-25)))   # whips
    # ---- rear power plant and exhaust
    add(block(-15,15,54,72,-46,-36,lambda n,c:'dark' if n[1]<-.3 else('grille' if n[1]>.5 else 'armor2'),2))
    for x in(-9,0,9): add(block(x-3,x+3,58,68,-47,-45.5,'heat',.5,'z'))
    both(lathe([(0,3),(8,3),(8,2.2),(6,1.8)],['metal','metal','heat'],n=10).xf(rot('x',-70),(12,66,-43)))
    # ---- legs
    heavy_crawler(base,H,[(30,-2,22,55),(30,-2,-22,125)],r1=16,up=14,reach=33,W=15)
    # ---- burst plasma cannons: short, fat, on the bastions
    def tm(n,c): return 'dark' if n[1]<-.3 else('team' if n[1]>.5 else 'armor' if abs(n[0])<.8 else 'armor2')
    CB=ccw([(-8,-8.5),(8,-8.5),(9.5,-2),(7,9),(-7,9),(-9.5,-2)])
    cbody=stack(CB,[(0,2),(1.5,0),(8,0),(10.5,[3,3,2,4,2,3])],tm,'y')
    cman=loft([[(x,y,z) for x,y in((-6.5,-5),(6.5,-5),(7.5,-3.5),(7.5,3.5),(6,5.5),(-6,5.5),(-7.5,3.5),(-7.5,-3.5))] for z in(-7,)]+
              [[(x,y,z) for x,y in((-7,-5.5),(7,-5.5),(8.2,-4),(8.2,4),(6.5,6),(-6.5,6),(-8.2,4),(-8.2,-4))] for z in(0,6)]+
              [[(x,y,9) for x,y in((-5.5,-4.5),(5.5,-4.5),(6.5,-3),(6.5,3),(5,4.5),(-5,4.5),(-6.5,3),(-6.5,-3))]],
              lambda n,c:'team' if n[1]>.55 else 'armor2')
    cbar=lathe([(8,4.6),(11,4.6),(11,4.1),(13,4.1),(13,4.9),(15,4.9),(15,4.1),(17,4.1),(17,4.9),(19,4.9),(19,4.1),(23,4.0),(23,5.4),(24,5.8),(28,5.8),(29,5.2),(29,3.6),(27.5,3.0)],
               ['metal','metal','glowO','dark','glowO','dark','glowO','dark','glowO','metal','dark','armor2','dark','armor2','armor2','glowO','glowO'],'z',14,(False,True))
    for i,s in((3,1),(4,-1)):
        R=T.child('turret%d'%i,(s*25,70.4-H,30))
        R.add(cbody)
        R.add(block(-5,5,6,10,-11.5,-7,'armor2',.8))
        B=R.child('barrel%d'%i,(0,6.8,1.5))
        B.add(lathe([(-9.4,2.8),(9.4,2.8)],['metal'],'x',12))
        B.add(cman)
        for x in(-1,1): B.add(box(x*4-.4,x*4+.4,5.7,7.3,-5,4,'metal'))
        S=B.child('slide%d'%i,(0,0,0)); S.add(cbar); S.child('flare%d'%i,(0,0,29.5))
    # ---- sniper lasers: tall wedge heads on the towers, long slim guns riding outboard on the roof
    def hmat(n,c): return 'dark' if n[1]<-.3 else('team' if n[1]>.5 else 'armor' if n[2]>.4 else 'armor2')
    HP=ccw([(-6.5,-11),(6.5,-11),(9,-5),(8,6),(3,11.5),(-3,11.5),(-8,6),(-9,-5)])
    head=[stack(HP,[(0,1.5),(1.2,0),(6.5,0),(9.5,[2,2,2.5,3,3,3,2.5,2])],hmat,'y'),
          block(-4.5,4.5,8,9.6,-10,-6,'grille',.4)]
    yoke=[block(2.4,4.2,8,14.5,-5,4,'armor2',.6,'z'),block(8.6,10.4,6,14.5,-5,4,'armor2',.6,'z')]
    def gun():
        L=[block(-3.4,3.4,-3.2,3.4,-8,9,lambda n,c:'team' if n[1]>.5 else 'armor2',.9),
           lathe([(9,2.4),(14,2.2),(14,1.6),(26,1.5),(26,2.1),(28,2.1),(28,1.5),(46,1.4),(46,2),(48,2),(48,1.35),(64,1.25),(64,2.3),(70,2.3),(71,1.6),(70.4,.9)],
                 ['armor2','metal','metal','glowB','metal','metal','metal','glowB','metal','metal','dark','dark','armor2','glowB','glowB'],'z',10,(False,True)),
           box(-.45,.45,1.6,2.6,14,44,'armor2')]
        for z in(18,22,34,38,54,58): L.append(lathe([(z,1.95),(z+1.2,1.95)],['glowB'],'z',10,(False,False)))
        L.append(block(-2,2,3.3,5.4,-4,5,'armor2',.5))                                     # scope
        L.append(lathe([(4.5,1.1),(7,1.1),(7,.7)],['metal','glowB'],'z',8,(False,True)).xf(t=(0,4.4,0)))
        L.append(lathe([(-3.6,2.2),(3.6,2.2)],['metal'],'x',10))
        return L
    G=gun(); Y=yoke
    for i,s in((1,1),(2,-1)):
        R=T.child('turret%d'%i,(s*27,85.2-H,-14))
        for p in head: R.add(p)
        for p in Y: R.add(p if s>0 else p.mirror())
        B=R.child('barrel%d'%i,(s*6.5,12.6,0))
        for p in G: B.add(p)
        B.child('flare%d'%i,(0,0,71.5))
    # ---- painted details
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    U,F=(0,1,0),(0,0,1)
    d('text','torso',(38.2+1.45,74-H,-14),(1,0,0),U,7,5,False,text='03'); d('text','torso',(-38.2-1.45,74-H,-14),(-1,0,0),U,7,5,False,text='03')
    d('vent','torso',(0,82.05-H,-27),U,F,9,5,False)
    d('hatch','torso',(9.5,66.4-H,17),U,F,6,6)
    d('hazard','torso',(0,64-H,-46.05),(0,0,-1),U,22,2.5,False)
    return dict(root=base,decals=D,name='fedgoliath',radius=70.1,height=80.,mid=(0,40,0),scale=SC,dirt_top=24,palette=FED)
