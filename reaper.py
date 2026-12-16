"""Reaper, Loz Alliance tier 2 main battle tank. Piece names and tree match ref/lozreaper2.s3o.
Plan: two scythe prongs in front (pulse lasers), a narrow waist with exposed wheels, wide rear haunches, railgun on the rear deck."""
from kit import *
SC=.6                                     # design units -> elmos
def ccw(p):
    p=[tuple(map(float,x)) for x in p]
    return p if area2(np.array(p))>0 else p[::-1]
def build():
    base=Piece('base',(0,0,0)); D=[]
    under=lambda a:(lambda n,c:'dark' if n[1]<-.3 else a)
    def sec(z,*h): r=[(x,y) for x,y in h]; return [(x,y,z) for x,y in r]+[(-x,y,z) for x,y in r[::-1]]
    # ---- centre hull: low nose in the notch, rising to the turret deck, engine at the back
    S=[sec(17,(7,7),(10,8.5),(10.5,11.5),(6.5,13.5)),sec(12,(13,5),(19,7),(21,12),(13,15.5)),
       sec(-2,(15,5),(22.5,8),(22.5,15),(14,18.5)),sec(-12,(15,5),(22.5,8),(22.5,18.5),(15,23.6)),
       sec(-42,(15,5),(21.5,8),(21.5,18.5),(15,23.6)),sec(-55,(12,8),(17,10),(17,17),(12,20.5))]
    def hm(n,c):
        if n[1]<-.2: return 'dark'
        if abs(n[0])>.6: return 'armor2'
        return 'armor'
    base.add(loft(S,hm))
    # glacis: team chevron each side of a dark spine, rising from the nose to the turret ring
    g=lambda x,z:np.array([x,13.5+(17-z)/5*2. if z>12 else (15.5+(12-z)/14*3. if z>-2 else 18.5+(-2-z)/10*5.1),z])
    base.both(slabon([g(2.6,15.5),g(8.6,14),g(13.4,-1),g(3.2,-1)],.8,.4,'team','armor'))
    base.add(slabon([g(-1.4,15.6),g(1.4,15.6),g(1.4,-1),g(-1.4,-1)],.8,.4,'dark'))
    base.both(block(4,8,9.8,11.4,16.6,17.7,'glow',.3,'x'))         # nose lamps
    # turret ring
    base.add(lathe([(21.5,17.5),(23.5,17.5),(24.1,16.6),(24.1,12.5)],['metal','amber','amber'],n=28,caps=(False,False)).xf(t=(0,0,-24.2)))
    # engine deck: grilles either side of a spine, heat vents in the stern
    base.both(slabon([(3,22.3,-47.5),(14,22.3,-47.5),(11.5,20.65,-54.5),(3,20.65,-54.5)],1.2,.6,'grille','armor2'))
    base.add(block(-2,2,20,25.4,-55,-47.5,'armor2',.6))
    base.both(block(4.5,11,13.4,14.8,-55.9,-54.6,'heat',.3,'z')); base.both(block(4.5,11,11,12.4,-55.9,-54.6,'heat',.3,'z'))
    # ---- prongs: two long blades forward, glacis sloped to the tip
    PR=ccw([(14,12),(25,12),(38,20.5),(40,32),(34,46),(19.5,63),(14,56)])
    ins=[]
    for a,b in zip(PR,PR[1:]+PR[:1]):
        mz=(a[1]+b[1])/2
        ins.append(5.5 if min(a[1],b[1])>45 else (2.6 if mz>36 else 1.6))
    def pm(n,c):
        if n[1]<-.3: return 'dark'
        if .3<n[1]<.97 and n[2]>.2: return 'team'
        if n[1]>.3: return 'armor'
        return 'armor2'
    base.both(stack(PR,[(6.5,1.2),(8,0),(12.5,0),(15.2,ins)],pm,'y'))
    # inner blade edge: raised strip, team light line down the inside of each prong
    base.both(box(13.5,14.1,10.6,12.2,14,50,'glow',('+x','-y','-z','+z')))
    # team blade plate down the length of each prong, behind and beside the turret
    base.both(slabon([(15.4,15.2,14),(18.4,15.2,14),(18.4,15.2,44),(15.6,15.2,51)][::-1],1.,.5,'team','armor2'))
    base.both(slabon([(33.5,15.2,32),(36.2,15.2,32),(34.5,15.2,40),(31.8,15.2,40)][::-1],1.,.5,'armor2'))
    # skirt plates on the outer flanks
    for a,b in((21,30),(31,41)):
        za,zb=a,b
        def xo(z): return 38+(z-20.5)/(32-20.5)*2 if z<32 else 40-(z-32)/16*7
        q=[(xo(zb),8.6,zb),(xo(za),8.6,za),(xo(za),12.2,za),(xo(zb),12.2,zb)]
        base.both(slabon(q,1.1,.5,'armor2'))
    base.both(block(15.5,19,9.2,10.6,57.2,58.4,'glow',.3,'x'))
    # laser turret pads
    pad=lathe([(13.2,7.6),(15.6,7.6),(16.2,6.8),(16.2,5)],['metal','amber','amber'],n=20,caps=(False,False))
    base.both(pad.xf(t=(26.45,0,26.6)))
    # ---- rear haunches over the big wheels
    HP=ccw([(21,-13),(29,-16),(43,-27),(47.5,-38),(46.5,-50),(41.5,-55.5),(21,-55.5)])
    hi=[]
    for a,b in zip(HP,HP[1:]+HP[:1]):
        mz=(a[1]+b[1])/2; mx=(a[0]+b[0])/2
        hi.append(6 if (mz>-30 and mx>22) else 1.6)
    def hmat(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.3 and n[2]>.3: return 'team'
        if n[1]>.3: return 'armor'
        return 'armor2'
    base.both(stack(HP,[(10.5,1.2),(12,0),(19,0),(23,hi)],hmat,'y'))
    for z0,z1 in((-50,-40),(-38.5,-31)):
        base.both(slabon([(47.6,13,z0),(47.6,13,z1),(47.6,17.6,z1),(47.6,17.6,z0)][::-1],1.1,.5,'armor2'))
    base.both(block(32,39,15.4,16.6,-55.6,-53.6,'heat',.3,'z'))
    # big team plate on each haunch, a dark grille inboard
    base.both(slabon([(33,23,-30),(42.5,23,-37),(42.5,23,-50.5),(33,23,-50.5)][::-1],1.2,.6,'team','armor2'))
    base.both(slabon([(24,23,-38),(30,23,-38),(30,23,-51),(24,23,-51)][::-1],1.,.5,'grille','armor2'))
    # waist flank armour over the middle wheels
    base.both(slabon([(22.5,10,-11),(22.5,10,-2),(22.5,15.5,-3.5),(22.5,15.5,-11)][::-1],1.,.5,'armor2'))
    # waist struts reaching out to the middle wheels
    st=lathe([(22,2.2),(25,2.2),(25,1.6),(27,1.6)],['metal','amber','metal'],'x',10,(False,True))
    for z in(8.6,-8.6): base.both(st.xf(t=(0,7,z)))
    # ---- running gear
    def drum(r,w,n):
        c=lathe([(-w,r*.45),(-w,r*.72),(-w+.8,r*.9),(w-.8,r*.9),(w,r*.72),(w,r*.45)],['metal','dark','rubber','dark','metal'],'x',16,(False,False))
        hub=lathe([(w-1.6,r*.45),(w-1.6,r*.2),(w+.7,r*.16)],['dark','metal'],'x',10,(False,True))
        c=c+hub+hub.xf(rot('y',180)); c.ao=False; L=[]
        for s in(0,1):
            for k in range(n):
                a=(k+.5*s)/n*360; h=np.pi*r*.36/n; sk=2.1*r/11
                x0,x1=(.35,w-.3) if s else(-w+.3,-.35); z0,z1=(sk,-sk) if s else(-sk,sk)
                A=[(x0,r*.86,z0-h),(x1,r*.86,z1-h),(x1,r*.86,z1+h),(x0,r*.86,z0+h)]; B=[(x0+.4,r,z0-h*.7),(x1-.4,r,z1-h*.7),(x1-.4,r,z1+h*.7),(x0+.4,r,z0+h*.7)]
                l=loft([A,B],'lug',(False,True)).xf(rot('x',a)); l.ao=False; L.append(l)
        return [c]+L
    small,big=drum(7,5,10),drum(10.5,6.5,13)
    for i,(z,r,X,parts) in enumerate([(45,7,30,small),(8.6,7,30,small),(-8.6,7,30,small),(-44.8,10.5,37,big)]):
        w=base.child('wheels%d'%(i+1),(0,r,z))
        for p in parts: w.add(p,[(-X,0,0),(X,0,0)])
    base.child('dirt',(0,0,-53.3))
    # ================= pulse lasers on the prongs
    def lt():
        return [lathe([(0,6.2),(1.6,6.2),(2.5,5.2)],['dark','armor2'],n=16,caps=(False,True)),
                block(-5,-3.4,1.8,8.4,-3.2,3.2,'armor2',.6,'x'),block(3.4,5,1.8,8.4,-3.2,3.2,'armor2',.6,'x')]
    def lb():
        L=[stack([(-3.2,-2.8),(3.2,-2.8),(3.2,1.4),(1.9,3.3),(-1.9,3.3),(-3.2,1.4)],[(-8,1),(-6.6,0),(4.4,0),(7.4,1)],lambda n,c:'team' if n[1]>.5 else 'armor','z')]
        L+=[lathe([(7,2.4),(10.5,2.4),(10.5,1.8),(18.5,1.6),(18.5,2.2),(21,2.2),(21,1.6),(23.5,1.6),(23.5,2.6),(27,2.3),(27,1.4),(25.8,1.1)],
                  ['metal','metal','metal','glowR','glowR','glowR','metal','dark','dark','dark','glowR'],'z',12,(False,True))]
        s=stack([(5.2,-3),(8.4,-2.6),(9.1,1.3),(5.2,3.9)],[(1.4,0),(3,0)],'armor','z'); s=s.xf(rot('y',24),(-.2,0,1.8)); L+=[s,s.mirror()]
        return L
    LT,LB=lt(),lb()
    for i,sx in((1,1),(2,-1)):
        t=base.child('laserturret%d'%i,(sx*26.45,16,26.6)); b=t.child('laserbarrel%d'%i,(0,5,0)); b.child('laserfirepoint%d'%i,(0,0,27.5))
        for p in LT: t.add(p)
        for p in LB: b.add(p)
    # ================= railgun turret on the rear deck
    T=base.child('railgunturret1',(0,24,-24.2))
    half=[(6,13),(13,5),(15.5,-8),(12.5,-18.5),(5,-21.5)]; plan=half+[(-x,z) for x,z in half[::-1]]
    def tm(n,c):
        if n[1]<-.1: return 'dark'
        if .2<n[1]<.95 and abs(n[0])>.45: return 'team'
        if abs(n[1])<.2: return 'armor2'
        return 'armor'
    T.add(stack(plan,[(.4,3.5),(3,0),(6.5,0),(9.8,[4.5,4,3,2.5,2,2.5,3,4,4.5,3])],tm,caps=(False,True)))
    # cheeks holding the trunnion
    T.both(stack([(-19,8.5),(-3,8.5),(5,9.8),(5,12.5),(-1,18.4),(-13,18.6),(-19,15)],[(4.6,.5),(5.2,0),(8.4,0),(9.4,.8)],
                 lambda n,c:'team' if n[1]>.5 else ('armor' if n[0]>.5 else 'armor2'),'x'))
    T.both(lathe([(8.4,2.6),(10,2.6),(10.4,2)],['amber','metal'],'x',12,(False,True)).xf(t=(0,14.8,-7.8)))
    T.add(block(-3.8,3.8,8.6,10.2,-19,-14,'armor2',.5))
    for x,h in((-11,9),): T.add(lathe([(8,.8),(10,.7),(10.2,.3),(10+h,.16)],['dark','metal','dark'],n=5).xf(t=(x,0,-14)))
    T.add(lathe([(9.4,2.6),(11,2.6),(11.2,2.1),(12,1.6)],['metal','dark','glow'],n=12,caps=(False,True)).xf(t=(-10,0,-4)))
    # ---- railgun barrel: long twin rails, glowing gap
    B=T.child('railgunbarrel1',(0,14.8,-7.8))
    B.add(stack([(-3.9,-4),(3.9,-4),(4.2,-2.4),(4.2,2.2),(2.8,3.9),(-2.8,3.9),(-4.2,2.2),(-4.2,-2.4)],[(-14,1.2),(-11.5,0),(6,0),(10,1.4)],lambda n,c:'team' if n[1]>.6 else 'armor2','z'))
    B.both(stack([(1.3,-3.2),(3.8,-3.2),(4.4,-2),(4.4,2),(3.2,3.4),(1.3,3.4)],[(8,0),(22,0),(24.5,[0,.4,.7,.7,.5,0])],'armor','z'))
    B.both(stack([(1.3,-2.6),(3.4,-2.6),(3.9,-1.6),(3.9,1.6),(3,2.8),(1.3,2.8)],[(23,0),(68,[0,.3,.5,.5,.3,0])],'metal','z',(False,False)))
    B.add(box(-1.35,1.35,-1.1,1.4,9,74,'rail',('-z','+z'))); B.add(box(-1.9,1.9,-3.4,-1,9,66,'dark',('-z','+y')))
    cl=stack([(-4.4,-3.9),(4.4,-3.9),(5.4,-2.4),(5.4,2.4),(4,3.9),(-4,3.9),(-5.4,2.4),(-5.4,-2.4)],[(0,.6),(.6,0),(2.8,0),(3.4,.6)],lambda n,c:'team' if n[1]>.2 else 'armor2','z')
    B.add(cl,[(0,0,z) for z in(28,39,50)])
    mz=stack([(1.4,-3.4),(4.4,-3.4),(5.6,-2),(5.6,2),(4.2,3.7),(1.4,3.7)],[(62,.6),(63.6,0),(71,0),(73,0),(80,[0,1,1.8,1.6,1.3,0])],
             lambda n,c:'armor2' if c[2]>73.6 else 'amber' if c[2]>70.8 else 'armor','z')
    B.both(mz)
    B.child('railgunfirepoint1',(0,-.3,80.2))
    # ================= painted details
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    F,U=(0,0,1),(0,1,0)
    d('text','railgunturret1',(0,9.8,-12.5),U,F,8,6.5,False,text='22')
    d('vent','railgunturret1',(0,9.8,-3),U,F,6,4,False)
    d('text','base',(37.5,24.2,-44),U,F,6,4.5,False,text='22'); d('text','base',(-37.5,24.2,-44),U,F,6,4.5,False,text='22')
    return dict(root=base,decals=D,name='lozreaper',radius=40.44837951660156,height=26.,mid=(0,11.,0),scale=SC)
