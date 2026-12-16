"""Fed cloaking tower: three feather petals cup a dark purple orb; the orb head with three swept antennae turns slowly."""
from bldkit import *
SC=.42
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(3,7.6,5.8,34,60),2.2,c=.5,foot=.4))
    for p in around(3,blade([(4.2,1.8),(6.4,6.5),(7.2,13),(6.8,19.5),(5.7,23.2)],[2.6,3.,3.,2.3,.6],[1.6,1.4,1.2,1.,.7],'team','armor2','armor',.35)): base.add(p)
    base.add(lathe([(2,3.6),(6,3.),(12,2.4),(14.5,3.4),(15.2,3.4)],['armor','armor2','armor','amber'],n=10,caps=(False,True)))
    for p in around(3,block(-.5,.5,2,9,2.6,5.4,'glowP',.15),60): base.add(p)
    h=base.child('head',(0,20.5,0))
    R=5.
    pr=[(np.sin(np.radians(a))*-R*-1*0+(-np.cos(np.radians(a))*R),np.sin(np.radians(a))*R) for a in range(0,181,20)]
    pr[0]=(pr[0][0],0.); pr[-1]=(pr[-1][0],0.)
    m=['armor2','dark','dark','glowP','glowP','dark','dark','team','team']
    h.add(lathe(pr,m,n=12,caps=(False,False)))
    ant=blade([(1.8,4.2),(3.4,7),(4.1,10.5),(3.2,13.5)],[.75,.7,.55,.35],[1.,.85,.7,.55],'armor','armor2','armor2',.2)
    for p in around(3,ant,60): h.add(p)
    for p in around(3,lathe([(-.5,.35),(0,.7),(.9,.6),(2.,0)],['glowP','glowP','glowP'],n=8).xf(t=(0,13.6,3.2)),60): h.add(p)
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedcloakingtower',radius=19.4,height=30.,mid=(-.1,12.1,.1),scale=SC,dirt_top=4,palette=FED)
