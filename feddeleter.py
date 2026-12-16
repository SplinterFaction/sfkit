"""Deleter, Federation tier 2 cloak support: a walking cloak projector. Round beetle shell on four splayed legs, a rosette of team petals
opening round a tall emitter spire with two glowing halo rings. No gun: weapon 1 is a dummy with its flare at the spire's tip."""
from kit import *
from legs import *
SC=.5
def build():
    H=40.; base=Piece('pelvis',(0,H,0)); D=[]
    def rr(r,k=16,sz=1.08): return ccw([(np.sin(a)*r,np.cos(a)*r*sz) for a in (np.arange(k)+.5)/k*2*np.pi])
    T=base.child('torso',(0,0,0)); base.child('dirt',(0,-12,-10))
    # ---- shell: a low round carapace, dark belly
    def sm(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.6: return 'armor'
        return 'armor2' if n[1]<.15 else 'armor'
    P=np.array(rr(30))
    T.add(stack(P,[(-10,12),(-4,2),(4,0),(10,4),(14.5,13)],sm,'y'))
    crawler(base,H,[(19,-1,16,42),(19,-1,-16,138)],r1=16,up=14,reach=36,W=11.5)
    # front: sensor head with cyan eyes; back: two power cells
    T.add(stack([(-8,22),(8,22),(9,30),(5,36),(-5,36),(-9,30)],[(-6,1),(-4,0),(7,0),(9.5,[1,1.5,2.5,2.5,2.5,1.5])],
                lambda n,c:'armor2' if n[1]<.3 else 'team','y'))
    T.both(block(2.2,6.6,1.5,4,35.3,36.6,'glowC',.4,'x'))
    for x in(-10,10): T.add(lathe([(0,4),(9,4),(9,3.2),(13,3.2),(13,4),(15.5,4),(16.5,2.6)],['armor2','armor2','glowP','glowP','armor2','metal'],'y',10).xf(None,(x,0,-27.5)))
    # ---- emitter base collar and the petal rosette
    T.add(lathe([(12,14),(17,13),(19,10.5),(20,9)],['armor2','metal','amber'],n=24,caps=(False,True)))
    pet=loft([[(-3.2,0,8),(3.2,0,8),(3.2,1.6,8),(-3.2,1.6,8)],[(-7.5,4.2,18),(7.5,4.2,18),(7.5,6.0,18),(-7.5,6.0,18)],[(-1.5,8.2,29),(1.5,8.2,29),(1.5,9.4,29),(-1.5,9.4,29)]],
             lambda n,c:'team' if n[1]>.5 else ('dark' if n[1]<-.5 else 'armor2'))
    node=lathe([(0,1.9),(2.2,1.9),(3,1.2)],['armor2','glowC'],n=8)
    for k in range(6):
        a=30+60*k; R=rot('y',a)
        T.add(pet.xf(R,(0,13.5,0)))
        T.add(node.xf(None,(np.sin(np.radians(a+30))*20,14.3,np.cos(np.radians(a+30))*20)))
    # ---- spire: column with purple coils, cradle struts, two halo rings and a crystal tip
    T.add(lathe([(18,7),(24,6.2),(24,5.4),(30,5),(30,6),(32,6),(32,4.6),(36,4.6),(36,5.6),(38,5.6),(38,4.4),(42,4.4),(42,5.4),(44,5.4),(44,4.2),(56,3.6),(56,4.6),(58,4.6),(58,3.3),(62,2.8)],
                ['metal','metal','dark','metal','metal','dark','glowP','glowP','glowP','dark','glowP','glowP','glowP','metal','metal','metal','metal','metal','dark'],n=12,caps=(False,True)))
    T.add(lathe([(44,17.5),(44,20),(47,20.5),(48.5,19),(48.5,17.5),(47,16.5),(44,17.5)],['armor2','armor','armor','armor2','glowC','glowC'],n=28,caps=(False,False)))
    T.add(lathe([(56,9),(56,10.6),(58,10.6),(59,9.6),(58,8.4),(56,9)],['armor2','armor','armor2','glowC','glowC'],n=20,caps=(False,False)))
    for k in range(3):
        a=np.radians(60+120*k); u=np.array([np.sin(a),0,np.cos(a)])
        T.add(beam(u*6+[0,26,0],u*16.5+[0,44.5,0],2.2,3,'armor2',up=(0,0,1) if k else (1,0,0)))
        T.add(beam(u*16.5+[0,43.5,0],u*16.5+[0,49.5,0],3.2,3.6,'metal',up=tuple(u)))
    T.add(lathe([(61,0),(64,2.8),(72,0)],['glowP','glowP'],n=6,smooth=False))
    T.child('flare1',(0,74,0))
    d=lambda kind,piece,c,n,up,w,h,mir=True,**k: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    d('vent','torso',(0,4,32.4),(0,.05,1),(0,1,0),9,3,False)
    return dict(root=base,decals=D,name='feddeleter',radius=34.,height=56.,mid=(0,28,0),scale=SC,dirt_top=24,palette=FED)
