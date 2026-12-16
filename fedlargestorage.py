"""Fed Large Storage: a giant banded tank held by three feathered wings, three silos between them,
and a slowly turning crown of six spherical tanks round a glowing spire."""
from fed_eco_kit import *
SC=.9
def ball(r,y,n=12,mat=('armor2','team','team','armor')):
    """spherical tank on a short collar, origin under it"""
    pr=[(y,r*.45),(y+r*.25,r*.45)]
    for k in range(1,8): a=np.pi*k/8; pr.append((y+r*.25+r-r*np.cos(a),r*np.sin(a)))
    pr.append((y+r*2.25,.01))
    return lathe(pr,['dark',mat[0],mat[0],mat[1],mat[1],mat[2],mat[3],mat[3],mat[3]],n=n,caps=(True,False))
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(3,126,104,44),8,c=1.6,foot=2.6))
    base.add(lathe([(7.9,70),(10.6,70),(12,67)],['armor2','armor2'],n=24,caps=(False,True)))
    # central tank
    base.add(lathe([(11.8,56),(16,56),(18,52),(50,52),(50,55),(58,55),(58,52),(92,52),(92,55),(100,55),(100,52),(118,51),(126,44),(131,30),(132,24)],
                   ['armor2','armor2','armor','team','team','team','armor','amber','amber','amber','armor','armor2','armor2','dark'],n=24,caps=(False,True)))
    for p in around(6,box(-3.6,3.6,60,88,51.4,53.4,lambda n,p:'glow' if n[2]>.9 else 'armor2',('-y','+y')),30): base.add(p)
    wing=blade([(120,7.6),(123,36),(117,72),(104,104),(88,128),(76,146),(69,160),(66,168)],[30,33,31,26,20,14,8,2.6],[6,5.6,5.2,4.6,4,3.4,2.6,1.6],'team','armor2','armor',1.4)
    side=blade([(112,7.6),(114,34),(106,58),(94,72)],[12,13,10,3],[4,3.6,3,1.6],'armor','armor','armor2',1.)
    T=tank(25,112,7.6,'armor','team',18,'armor2')
    strap=box(-2.4,2.4,16,104,24.6,27,'armor2',('-y','+y'))
    for a in(0,120,240):
        base.add(wing.xf(Y(a)))
        for s in(1,-1): base.add(side.xf(Y(a+s*24)))
        base.add(box(-10,10,7.6,20,108,120,'armor2',('-y',)).xf(Y(a))); base.add(box(-7.4,7.4,10.6,16.6,119.8,121.4,'glowO',('-y','-z')).xf(Y(a)))
        b=a+60
        base.add(T.xf(t=(0,0,84)).xf(Y(b)))
        for c in(-50,50): base.add(strap.xf(Y(c)).xf(t=(0,0,84)).xf(Y(b)))
        for p in pipe([(0,60,50),(0,64,58),(0,64,62)],4,'metal',8,(False,False),'amber'): base.add(p.xf(Y(b)))
    base.add(lathe([(131.5,14),(136,14),(137,11)],['metal','metal'],n=12,caps=(False,True)))               # bearing
    # turning crown
    top=base.child('topspin',(0,138,0))
    top.add(collar(10,60,-2,6,'armor2',24,1.4,top='team'))
    top.add(lathe([(-2.1,60.4),(6.1,60.4)],['amber'],n=24,caps=(False,False)))
    B=ball(15,6,14,('armor2','armor2','amber','armor'))
    for p in around(6,B.xf(t=(0,0,44)),0): top.add(p)
    for p in around(6,box(-3,3,6,10,14,30,'armor2',('-y',)),0): top.add(p)
    top.add(lathe([(5.9,14),(30,13),(30,15.4),(34,15.4),(34,13),(52,11.6),(56,8),(58,4)],['armor','amber','amber','amber','armor','armor2','armor2'],n=16,caps=(False,False)))
    for p in core(7,30,58,'glow',10,'dark',6,.75): top.add(p)
    top.add(lathe([(87.6,9),(92,9),(97,5),(104,1.2)],['armor2','team','armor2'],n=12,caps=(False,True)))
    fin=blade([(12,58),(22,64),(30,76),(32,88)],[3,6,6,1.6],[2.2,2,1.8,1],'team','armor2','armor',.6)
    for p in around(3,fin,30): top.add(p)
    base.child('sfxpoint1',(0,211,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedlargestorage',radius=131.,height=260.,mid=(0,123.,0),scale=SC,dirt_top=20/SC,palette=FED)
