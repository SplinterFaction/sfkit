"""Harbinger, Federation battlecruiser and flagship: a catamaran of two long hawk-prowed outer hulls tied by open lattice
beams and swept feather decks to a slim centre hull whose stern forks into two missile-launcher tails.
The command tower amidships carries the huge main plasma cannon; twin plasma turrets on the wing decks and tails, particle gatlings at the bow."""
from shipkit import *
SC=.7; WL=1.2
def truss(base,x0,x1,z,y0,y1,n=3,w=.7):
    """open lattice beam across the water: two chords and a zig-zag web"""
    xs=np.linspace(x0,x1,n+1)
    base.both(beam((x0,y1,z),(x1,y1,z),w*1.4,w,'armor'))
    base.both(beam((x0,y0,z),(x1,y0,z),w,w,'armor2'))
    for i,(a,b) in enumerate(zip(xs,xs[1:])):
        p,q=((a,y0),(b,y1)) if i%2==0 else ((a,y1),(b,y0))
        base.both(beam((p[0],p[1],z),(q[0],q[1],z),w*.7,w*.7,'armor2',up=(0,0,1),caps=(False,False)))
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    # centre hull: hawk prow, slim waist, broad stern that forks into the launcher tails
    base.add(hull([(-40,8.6,7.8,5,8.2,.8),(-28,10.5,9.8,6.4,8.6,0),(-8,10,9.4,6,8.8,0),(18,8.2,7.4,4.8,8.4,0),(38,6.6,5.2,3,7.2,.2),
                   (52,4.2,2.6,1.2,7.4,.8),(66,.6,.2,.1,8.6,3.2)],WL,deck='armor',side='armor'))
    base.both(slabon([(1,8.3,61),(3.3,7.6,52),(4.4,7.45,48.6),(1,7.45,50)],.5,.3,'team','armor2'))
    # tails
    tail=hull([(-65.5,3.8,3.4,2.2,7.0,1.),(-60,6.,5.6,3.6,7.4,0),(-34,6.4,6.,3.9,7.4,0),(-20,4.6,4.,2.3,7.4,.3),(-11,.6,.4,.2,7.6,2.)],WL,x=14,deck='armor',side='armor')
    base.both(tail)
    # outer hulls: long, raked hawk prows with a rising stem
    oh=hull([(-45,3.4,3.,1.8,8.4,1.),(-38,5.6,5.2,3.2,8.8,0),(12,6.2,5.7,3.5,9.2,0),(36,5.4,4.5,2.5,9.8,.3),(52,3.4,2.,.9,10.8,1.4),(63,.5,.2,.1,12.,4.)],WL,x=45,deck='team',side='armor')
    base.both(oh)
    for z0,z1 in((-34,-14),(-10,10),(14,32)):
        P=[]
        for z,y in((z0,4.6),(z1,4.6),(z1,6.2),(z0,6.2)):
            hb=float(np.interp(z,[-38,12,36],[5.6,6.2,5.4])); wb=float(np.interp(z,[-38,12,36],[5.2,5.7,4.5])); dk=float(np.interp(z,[-38,12,36],[8.8,9.2,9.8]))
            sb=wb+(hb-wb)*(.9/(dk-.6-1.2)); P.append((45+sb+(hb-sb)*(y-2.1)/(dk-.6-2.1),y,z))
        base.both(slabon(P,.35,.2,'armor2','armor2'))
    dy=lambda z:float(np.interp(z,[-38,12,36,52,63],[8.8,9.2,9.8,10.8,12.]))+.02
    for z in(-24,-12,0,12,24):      # feathers: light chevrons on the blue decks
        y0,y1=dy(z-5),dy(z+3)
        base.both(slabon([(40.6,y0,z-5),(45,y0,z-2),(45,y1,z+3),(40.6,y1,z)],.4,.25,'armor','armor2'))
        base.both(slabon([(45,y1,z+3),(45,y0,z-2),(49.4,y0,z-5),(49.4,y1,z)],.4,.25,'armor','armor2'))
    # hawk beaks over the outer stems
    base.both(stack(ccw([(42.4,44),(47.6,44),(47.,56),(45,69.5),(43,56)]),[(7.6,1.6),(10.2,.3),(10.8,0),(12.4,0),(13.2,.6)],lambda n,c:'team' if n[1]>.5 else('armor2' if n[1]<-.2 else 'armor'),'y'))
    # feather decks, stepped, water between them crossed by lattice beams
    f=lambda P,y,m,t=1.4:base.both(plate(P,y-t,y,m,.4))
    f([(5.5,48),(24,42.5),(40,36),(40,24.5),(24,27.2),(5.5,32)],7.0,'armor')
    base.both(slabon([(6,7.02,45.5),(15,7.02,43.2),(13,7.02,34.5),(6,7.02,36)],.35,.2,'team','armor2'))
    base.both(slabon([(31,7.02,37.6),(39.6,7.02,35.6),(39.6,7.02,32.6),(31,7.02,34.6)],.35,.2,'team','armor2'))
    f([(7,16),(40,5),(40,0),(7,9.5)],8.0,'team',1.2)
    f([(7,-1),(40,-12),(40,-17.5),(7,-7)],7.6,'armor',1.2)
    f([(8.5,-12),(40,-23),(40,-37),(24,-30),(19,-22),(8.5,-19)],7.2,'armor',1.2)
    base.both(slabon([(24,7.22,-23.5),(39.6,7.22,-28.4),(39.6,7.22,-35),(26,7.22,-29)],.35,.2,'team','armor2'))
    for z in(21.5,14.5) : truss(base,7,40,z,4.6,6.6)
    truss(base,8,40,3.5,4.6,6.6); truss(base,8,40,-9.5,4.6,6.6)
    # command citadel: long arrowhead deckhouse, bridge on top, the main gun on the bridge roof
    base.add(tower([(-6,-20),(6,-20),(9.4,-12),(9.4,-2),(6.6,12),(2.4,23),(-2.4,23),(-6.6,12),(-9.4,-2),(-9.4,-12)],8.4,12.6,(.9,-.3,0),side='armor2',top='armor',c=.5))
    base.add(slabon([(-1.6,12.62,20),(1.6,12.62,20),(4.6,12.62,9),(-4.6,12.62,9)],.4,.25,'team','armor2'))
    base.add(tower([(-6.6,-17),(6.6,-17),(8,-11),(7.6,-1),(4,3.4),(-4,3.4),(-7.6,-1),(-8,-11)],12.4,16.8,(.9,-.3,0),side='armor',band=(14.,15.7),c=.5))
    base.both(block(7.,11.4,14.,15.8,-4.6,-.6,'armor2',.4)); base.both(block(10.4,11.2,14.3,15.5,-4.4,-.8,'glow',.15))
    base.add(tower([(-6.,-28),(6,-28),(7,-20),(-7,-20)],8.6,10.4,(.6,0,0),top='armor2',side='armor2',c=.4))
    base.both(slabon([(1.2,10.45,-27),(5.,10.45,-27),(5.6,10.45,-21),(1.2,10.45,-21)],.3,.12,'heatgrille'))
    # stern launchers: open cells with red missile noses
    cell=lathe([(0,.85),(.5,.85),(1.3,.35),(1.6,0)],['dark','glowR','glowR'],n=8)
    for s in(1,-1):
        X=14*s
        base.add(tower([(X-5,-61.5),(X+5,-61.5),(X+5.4,-51),(X-5.4,-51)],7.2,15.6,(.6,0,0),side=lambda n,p:'team' if abs(n[0])>.6 else 'armor',c=.5))
        for i in(-1,0,1):
            base.add(block(X-4.3,X+4.3,15.5,16.2,-56.2+i*3.1-.25,-56.2+i*3.1+.25,'armor2',.12,'x'))
        base.add(block(X-.3,X+.3,15.5,16.2,-60,-52.2,'armor2',.12,'z'))
        base.add(cell,[(X+a,15.5,-56.2+b) for a in(-2,2) for b in(-1.55,1.55)])
        base.add(box(X-4.1,X+4.1,15.48,15.52,-60,-52.4,'dark',('-y',)))
        lid=block(0,.35,0,3.6,-59.8,-52.6,lambda n,c:'team' if abs(n[0])>.7 else 'armor2',.12,'z')
        base.add(lid.xf(rot('z',-25*s),(X+4.6*s,15.6,0)) if s>0 else lid.mirror().xf(rot('z',-25*s),(X+4.6*s,15.6,0)))
    # drives
    base.add(waterjet(0,4.2,-40.5,2.2)); base.both(waterjet(14,4.,-66.2,1.9)); base.both(waterjet(45,4.,-45.6,1.6))
    # masts and sensors on the outer hulls, clear of every gun
    for s in(1,-1):
        X=45*s   # tall island towers on the outer hulls aft, out of every gun's reach
        base.add(tower([(X-3.6,-41),(X+3.6,-41),(X+4.6,-35),(X+4.,-27),(X+1.2,-22),(X-1.2,-22),(X-4,-27),(X-4.6,-35)],8.8,19.5,(1.2,1.2,0),side='armor',top='armor2',band=(16.2,17.8),c=.5))
        base.add(tower([(X-2.2,-38.5),(X+2.2,-38.5),(X+2.8,-33),(X+1.4,-28.5),(X-1.4,-28.5),(X-2.8,-33)],19.3,22.6,(.5,.8,0),side='armor2',top='team',c=.4))
        for p in mast(X,22.5,-34,12,((.5,3.),(.75,1.8))): base.add(p)
    for q in dish(45,9.2,-5.8,1.6,30,-60): base.add(q)
    for q in dish(-45,9.2,-5.8,1.6,30,60): base.add(q)

    # 1: main plasma cannon on the bridge roof
    Z=-7; base.add(ring(7.4,.6).xf(t=(0,16.8,Z)))
    T1=base.child('turret1',(0,17.4,Z))
    T1.add(gunhouse([(-6.6,-10.4),(6.6,-10.4),(8.4,-3),(7.8,4.5),(3.8,9.4),(-3.8,9.4),(-7.8,4.5),(-8.4,-3)],0,7.8,top='team',side='armor',c=.8,sl=1.1))
    T1.both(stack([(-9.4,7.),(-6,7.),(5.8,6.2),(5.8,12.8),(-1,12.8),(-7,10.)],[(3.3,.2),(3.7,0),(5.6,0),(6.,.3)],lambda n,c:'team' if n[1]>.5 else 'armor2','x'))
    T1.add(block(-3.,3.,7.,9.4,-10,-4.6,'armor2',.5)); T1.both(block(1.,2.6,9.4,10.,-9.2,-5.4,'heatgrille',.15))
    for p in mast(0,9.3,-7.6,12,((.5,3.4),(.72,2.2),(.9,1.2))): T1.add(p)
    B1=T1.child('barrel1',(0,9.8,-1.8)); B1.add(lathe([(-4.,1.8),(4.,1.8)],['metal'],'x',10))
    B1.add(stack([(-3.2,-2.9),(3.2,-2.9),(3.6,0),(3.,3.),(-3.,3.),(-3.6,0)],[(-6.4,.5),(-5.7,0),(5.6,0),(6.6,.6)],lambda n,c:'amber' if abs(n[2])>.6 and c[2]>0 else 'armor2','z'))
    S1=B1.child('slide1',(0,0,0))
    S1.add(barrel(5.,23.9,1.75,'glowO',True,14,'metal',.3))
    for z in(13,16.4,19.8): S1.add(lathe([(z,2.1),(z+1.,2.1)],['glowO'],'z',14,(True,True)))
    S1.child('flare1',(0,0,29.2))

    # 2-5: twin plasma cannons, one shared body
    tw_body=gunhouse([(-4.2,-3.8),(4.2,-3.8),(4.7,.6),(3.,4.3),(-3,4.3),(-4.7,.6)],0,3.4,'team','armor',.5,.6)
    tw_ring=ring(5.2,.6)
    tw_cradle=block(-2.9,2.9,-1.5,1.6,-3.,3.6,'armor2',.4)
    tw_axle=lathe([(-3.2,.8),(3.2,.8)],['metal'],'x',8)
    tw_tube=barrel(1.,13.6,.72,'glowO',True,8,'metal',.32)
    for N,(x,z) in zip((2,3,4,5),((-24.4,34.9),(-13.9,-35.2),(24.4,34.9),(13.9,-35.2))):
        y=7.0 if z>0 else 8.6
        if z<0: base.add(lathe([(7.,5.6),(8.6,5.6)],['armor2'],n=20,caps=(False,False)).xf(t=(x,0,z)))
        base.add(tw_ring,[(x,y,z)])
        Tn=base.child(f'turret{N}',(x,y+.6,z)); Tn.add(tw_body)
        Bn=Tn.child(f'barrel{N}',(0,4.6,0)); Bn.add(tw_cradle); Bn.add(tw_axle)
        for k,sx in((1,1.5),(2,-1.5)):
            Sn=Bn.child(f'slide{N}_{k}',(sx,0,0)); Sn.add(tw_tube); Sn.child(f'flare{N}_{k}',(0,0,14.9))

    # 6: vertical launchers (fixed)
    base.child('flare6_1',(-14,17,-54.8)); base.child('flare6_2',(14,17,-54.8))

    # 7: twin particle gatlings at the bow
    Z=41.2; base.add(ring(5.,.6).xf(t=(0,7.,Z)))
    T7=base.child('turret7',(0,7.6,Z))
    T7.add(stack(ccw([(-4.4,-3.8),(4.4,-3.8),(5.,0),(3.8,3.6),(-3.8,3.6),(-5,0)]),[(0,.4),(.5,0),(1.8,0),(2.3,.6)],lambda n,c:'armor2','y'))
    T7.both(stack([(-3.,.8),(2.8,.8),(1.8,6.),(-2.,6.)],[(1.8,.3),(2.2,0),(3.4,0),(3.8,.4)],lambda n,c:'team' if n[1]>.4 else 'armor','x'))
    B7=T7.child('barrel7',(0,3.3,0))
    B7.add(lathe([(-5.,1.),(5.,1.)],['metal'],'x',10))
    gh=lathe([(-3.6,1.2),(-3,1.9),(2.2,1.9),(2.2,2.1),(3.4,2.1),(3.8,1.6)],['dark','armor','dark','amber','armor2'],'z',10)
    B7.add(gh,[(5.1,0,0),(-5.1,0,0)])
    L=10.6; g=lathe([(-.2,.42),(L-1.5,.42),(L-1.4,.55),(L,.55),(L,.34),(L-.7,.22)],['metal','dark','dark','metal','glowO'],'z',6,(False,True))
    sp=Part([]);
    for a in np.arange(5)*np.pi*2/5: sp=sp+g.xf(t=(1.05*np.cos(a),1.05*np.sin(a),0))
    sp=sp+lathe([(4.,1.75),(4.9,1.75)],['armor2'],'z',10)+lathe([(-.2,.6),(L-2,.6)],['dark'],'z',6,(False,True))
    for k,x in((1,-5.1),(2,5.1)):
        Sp=B7.child(f'spin7_{k}',(x,0,3.6)); Sp.add(sp)
        B7.child(f'flare7_{k}',(x,0,3.6+L+.3))

    base.child('wake',(0,-2,-38)); base.child('wake1',(-13.8,-2,-65.8)); base.child('wake2',(13.8,-2,-65.8))
    for x in(45,-45): d('text','base',(x,9.7,33),(0,1,0),(0,0,1),6,4.4,False,text='01')
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedharbinger',radius=79.64337158203125,height=38.,mid=(0,7.,0),scale=SC,dirt_top=0,palette=FED)
