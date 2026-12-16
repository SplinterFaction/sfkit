"""Fed cloaking tower: three feather petals cup a dark purple orb; purple emitter crystals stand between the petals;
the orb head with three swept antennae turns slowly."""
from bldkit import *
SC=.42
def upteam(part,top='team',under='armor'):
    """recolour a blade modelled towards +z: broad faces looking up or out team"""
    for f in part.faces:
        if f.mat=='_b': f.mat=top if f.n[1]+.45*f.n[2]>0 else under
    return part
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(3,15.,11.,34,60),2.6,c=.6,foot=.5))
    base.add(lathe([(2.55,10.5),(2.9,10.5),(2.9,9.6),(2.55,9.6)],['glowP']*3,n=24,caps=(False,False)))
    pet=upteam(blade([(7.6,2.2),(12.2,6.5),(14.,13),(13.,19.5),(10.4,24.5)],[5,6.2,6.2,4.6,1.2],[2.4,2.2,1.8,1.4,1],'_b','_b','armor2',.45))
    for p in around(3,pet): base.add(p)
    for p in around(3,block(-1.2,1.2,2,8.5,7.6,12.4,'armor2',.4)): base.add(p)               # petal roots
    for p in around(3,lathe([(2.4,1.5),(6,1.5),(9.5,0)],['glowP','glowP'],n=6).xf(t=(0,0,10.2)),60): base.add(p)
    for p in around(3,lathe([(2.4,2.4),(3.4,2.4)],['armor2'],n=6).xf(t=(0,0,10.2)),60): base.add(p)
    base.add(lathe([(2.4,5.),(5,4.4),(11,3.2),(13.8,4.6),(14.8,4.6)],['armor','armor2','armor','amber'],n=12,caps=(False,True)))
    h=base.child('head',(0,21.5,0))
    R=6.5
    pr=[(-np.cos(np.radians(a))*R,np.sin(np.radians(a))*R) for a in range(0,181,20)]
    pr[0]=(pr[0][0],0.); pr[-1]=(pr[-1][0],0.)
    h.add(lathe(pr,['armor2','dark','dark','glowP','glowP','dark','dark','team','team'],n=14,caps=(False,False)))
    ant=blade([(2.4,5.2),(4.6,8.6),(5.8,12.4),(4.6,15.4)],[1.,.9,.7,.4],[1.3,1.1,.9,.7],'armor','armor2','armor2',.25)
    for p in around(3,ant,60): h.add(p)
    for p in around(3,lathe([(-.6,.45),(0,.9),(1.1,.75),(2.4,0)],['glowP']*3,n=8).xf(t=(0,15.6,4.5)),60): h.add(p)
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedcloakingtower',radius=19.4,height=30.,mid=(-.1,12.1,.1),scale=SC,dirt_top=4,palette=FED)
