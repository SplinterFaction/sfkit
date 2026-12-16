"""Striker, Federation tier 3 assault walker: a long-legged runner carrying a bow. A lean spine hull with a curved outrigger yoke
whose tips sweep forward to two gatlings set very wide apart: red disruption gatling on the left, blue particle gatling on the right."""
from kit import *
from legs import *
SC=.6
def build():
    H=50.; X=25.; base=Piece('pelvis',(0,H,0)); D=[]
    def sec(z,*h): return [(x,y,z) for x,y in h]+[(-x,y,z) for x,y in h[::-1]]
    base.add(block(-X+6,X-6,-7,7,-10,10,lambda n,c:'dark' if n[1]<-.3 else 'armor2',2,'x'))
    base.add(lathe([(6,9.5),(10,9.5)],['metal'],n=16,caps=(False,False)))
    base.child('dirt',(0,-14,-8))
    biped(base,X,H,14.,heavy=.35)
    T=base.child('torso',(0,0,0))
    def hm(n,c):
        if n[1]<-.3: return 'dark'
        if abs(n[0])>.7 or n[2]<-.6: return 'armor2'
        return 'armor'
    # ---- spine hull: narrow and long, cockpit nose low at the front
    T.add(loft([sec(38,(3,10),(6,13),(6,17),(3,20)),sec(26,(7,6),(13,10),(13,21),(8,27)),sec(6,(9,6),(15,10),(15,26),(9,32)),
                sec(-16,(9,7),(14,10),(14,26),(8,31)),sec(-32,(5,11),(9,13),(9,24),(5,27))],hm))
    g=lambda x,z:np.array([x,20+(38-z)/12*7 if z>26 else 27+(26-z)/20*5,z])
    T.both(slabon([g(1.2,35),g(3.6,35),g(10.8,25),g(12,8),g(1.2,8)],1.3,.6,'team','armor2'))
    T.add(block(-4.5,4.5,13.2,16,35.5,36.9,'glowR',.4,'x'))
    # dorsal sensor fin and rear heat sinks
    T.add(stack([(-24,32),(-6,32),(-12,46),(-22,46)],[(-1.4,.3),(-1,0),(1,0),(1.4,.3)],lambda n,c:'team' if abs(n[0])>.7 else 'armor2','x'))
    T.add(block(-.6,.6,44,46.6,-21,-13,'glowC',.2))
    T.both(stack([(-36,13),(-30,13),(-30,25),(-34,25),(-36,22)],[(7,.4),(8,0),(13,0),(14,.4)],lambda n,c:'heatgrille' if n[2]<-.8 else 'armor2','x'))
    # ---- the bow: a curved outrigger yoke from the hull top out to the gun mounts
    TX=66; TY=36.3; TZ=4
    def oc(x,yc,h,zc,l,c=2.5): return [(x,yc+y,zc+z) for y,z in((-h,-l+c),(-h,l-c*2),(-h+c*1.6,l),(h-c,l),(h,l-c),(h,-l+c),(h-c,-l),(-h+c,-l))]
    def am(n,c):
        if n[1]<-.5: return 'dark'
        if n[1]>.5: return 'armor'
        return 'armor' if n[2]>.4 else 'armor2'
    arm=[(10,24,7,-10,13),(26,26,5.5,-9,9),(42,28.5,4.8,-5,7.5),(56,31,4.6,0,7),(TX+9,32.5,4.6,6,8.5)]
    T.both(loft([oc(*a) for a in arm],am))
    A=[(14,31.15,-1,-19),(26,31.55,-2.5,-15.5),(42,33.35,1,-10.5),(56,35.65,5.4,-5.4)]
    for (x0,y0,a0,b0),(x1,y1,a1,b1) in zip(A,A[1:]): T.both(slabon([(x0+.4,y0,a0),(x1-.4,y1,a1),(x1-.4,y1,b1),(x0+.4,y0,b0)],1.0,.5,'team','armor2'))
    T.both(beam((13,14,-10),(32,21.5,-9),3.2,3.2,'metal',up=(0,0,1)))
    for s in(1,-1):
        T.add(lathe([(TY-.2,10.5),(TY+1.2,10.5),(TY+1.8,9.6)],['metal','amber'],n=20,caps=(False,True)).xf(t=(s*TX,0,TZ)))
    # ---- gatlings: each its own turret, pitching receiver, spinning six-barrel cluster
    def tm(n,c): return 'dark' if n[1]<-.3 else('team' if n[1]>.5 else 'armor' if abs(n[0])<.8 else 'armor2')
    tur=[lathe([(0,8.5),(2.4,8.5),(3,7.6)],['dark','armor2'],n=16,caps=(False,True)),
         block(-8.5,8.5,2,8,-10,6,tm,1.4),
         block(7,11,2,19,-6,6,tm,1.2),block(-11,-7,2,19,-6,6,tm,1.2)]
    drum=[lathe([(11,7.5),(19,7.5),(19.8,6.6)],['armor2','metal'],'x',14).xf(t=(0,11,-5)),
          lathe([(11.4,4),(19.4,4)],['amber'],'x',14,(False,False)).xf(t=(0,11,-5)),
          beam((14,15,-1),(10,15,5),3,2.4,'metal',up=(0,1,0))]
    rec=[stack([(-6.5,-5),(6.5,-5),(6.5,3),(4.5,6.5),(-4.5,6.5),(-6.5,3)],[(-14,1.4),(-12.5,0),(8,0),(10,1.2)],lambda n,c:'team' if n[1]>.55 else 'armor','z'),
         lathe([(-7.2,3.4),(7.2,3.4)],['metal'],'x',12,(False,False))]
    sh=lambda glow:lathe([(9.5,5.4),(13,5.4),(13,4.4),(14.5,4.4),(14.5,5.4),(16,5.4),(16,4.4),(17.5,4.4),(17.5,5.4),(19,5.4),(19,3)],
                         ['metal','metal',glow,glow,glow,'metal',glow,glow,glow,'metal'],'z',14,(True,True))
    bar=[lathe([(0,1.25),(34,1.25),(34,.8),(33,.8)],['metal','metal','dark'],'z',7,(False,True))]
    cl=[lathe([(6,5.4),(9,5.4)],['armor2'],'z',12),lathe([(24,5),(26,5)],['armor2'],'z',12),lathe([(31,5.2),(34.4,5.2),(34.4,4.2)],['dark','dark'],'z',12,(True,True)),
        lathe([(0,2.2),(34,2.2)],['dark'],'z',6,(False,False))]
    for i,s,glow in((1,1,'glowR'),(2,-1,'glowB')):
        R=T.child('turret%d'%i,(s*TX,TY+1.8,TZ))
        for p in tur: R.add(p)
        for p in drum: R.add(p if s>0 else p.mirror())
        B=R.child('barrel%d'%i,(0,12,0))
        for p in rec: B.add(p)
        B.add(sh(glow))
        S=B.child('spin%d'%i,(0,0,10))
        for k in range(6):
            a=np.radians(30+60*k)
            for p in bar: S.add(p,[(np.cos(a)*3.5,np.sin(a)*3.5,0)])
        for p in cl: S.add(p)
        B.child('flare%d'%i,(0,0,45))
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    F,U=(0,0,1),(0,1,0)
    d('vent','torso',(0,29.5,-26),U,F,9,4,False)
    return dict(root=base,decals=D,name='fedstriker',radius=59.3,height=64.,mid=(0,32,0),scale=SC,dirt_top=30,palette=FED)
