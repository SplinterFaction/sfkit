"""Guardian, Fed heavy plasma battery: a low fort, four great wings spread on the diagonals like a raptor mantling its prey;
a broad beaked gunhouse between two tall cheeks lifts a twin heavy plasma cannon on one cradle."""
from fed_def_kit import *
SC=.6
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    for p in nest(4,45.,5.,45,26,.64,1.2): base.add(p)
    base.add(neck([(5.8,20.),(9.,19.),(10.,17.6),(17.4,16.),(18.4,14.),(20.4,13.4)],['armor2','armor','armor2','armor2','armor2']))
    # four wings: a big team feather with two smaller ones each side
    for a in(45,135,225,315):
        R=lambda p:base.add(p.xf(Y(a)))
        R(blade([(42.,5.),(40.,9.),(34.,14.),(26.,17.4),(18.,18.6)],[11.,11.6,10.,7.,4.],[3.,2.8,2.4,2,1.6],'team','armor2','armor',.6))
        for s in(1,-1): R(blade([(36.,5.),(34.,8.6),(28.,12.4),(21.,15.)],[5.,5.2,4.,2.],[2.4,2.2,1.8,1.4],'armor','armor2','armor2',.5).xf(Y(s*19)))
        R(block(-5.,5.,5.,9.,42.6,46.2,'armor2',.6)); R(block(-3.8,3.8,6.,8.,46.,46.5,'glowO',.2))
    for a in(0,90,180,270):                                                            # ammunition ducts in the gaps
        for p in pipe([(0,6.,40.),(0,6.,30.),(0,10.,24.),(0,14.,20.5)],2.,'metal',8,(False,True),'amber'): base.add(p.xf(Y(a)))
        base.add(block(-6.,6.,4.6,8.6,36.,42.,'armor2',.7).xf(Y(a))); base.add(block(-4.4,4.4,8.4,9.,37.,41.,'grille',.3).xf(Y(a)))
    base.add(ring(14.,1.).xf(t=(0,20.2,0)))
    T=base.child('turret1',(0,21.2,0))
    T.add(beakhouse(13.,13.,15.,.1,6.,sl=1.6,c=1.))
    cheek=stack([(-12.,0.),(8.,0.),(10.,4.),(7.,17.),(2.,21.),(-6.,21.),(-12.,10.)],[(11.8,.4),(12.4,0),(14.6,0),(15.2,.5)],lambda n,p:'team' if n[1]>.6 else('armor2' if n[2]<-.3 else 'armor'),'x')
    T.add(cheek); T.add(cheek.mirror())
    T.add(block(-7.,7.,.5,9.,-17.,-11.,'armor2',.9)); T.add(block(-5.4,5.4,2.,7.4,-17.4,-16.8,'heat',.2))
    T.both(block(9.,13.,1.,5.,-13.,-6.,'armor2',.6))
    B=T.child('barrel1',(0,16.9,0))
    B.add(lathe([(-12.,2.8),(12.,2.8)],['metal'],'x',12))
    cr=stack([(-8.,-5.6),(6.,-5.6),(12.,-2.),(12.,5.),(8.,8.2),(-4.,8.2),(-8.,4.)],[(-11.4,.5),(-10.8,0),(10.8,0),(11.4,.5)],lambda n,p:'team' if n[1]>.6 else('armor2' if n[2]<-.3 else 'armor'),'x')
    B.add(cr); B.add(block(-1.4,1.4,7.8,9.8,-5.,8.,'armor',.5))
    G=plasma(-2.,38.,2.5,'glowO',3)
    for k,x in((1,6.6),(2,-6.6)):
        S=B.child('slide1_%d'%k,(x,2.6,6.)); S.add(G); S.child('flare1_%d'%k,(0,0,36.4))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedguardian',radius=46.,height=56.,mid=(0,24.,0),scale=SC,dirt_top=17,palette=FED)
