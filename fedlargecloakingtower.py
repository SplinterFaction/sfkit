"""Fed large cloaking tower: a tall perch on a wide three-lobed nest of feathers and purple crystals. Three feather buttresses lift a slim team-coloured column that holds a dark
purple orb; three swept antenna vanes circle the orb slowly."""
from bldkit import *
def upteam(part,top='team',under='armor'):
    """recolour a blade modelled towards +z: broad faces looking up or out team"""
    for f in part.faces:
        if f.mat=='_b': f.mat=top if f.n[1]+.45*f.n[2]>0 else under
    return part
SC=.5
OY=88.; OR=16.5           # orb centre, radius
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(3,43.5,33.,30,60),4.2,c=1.,foot=1.))
    base.add(lathe([(4.1,17),(6.5,16),(7.5,14.5),(9.5,12.5)],['armor2','team','armor'],n=24,caps=(False,True)))
    base.add(lathe([(4.15,22.5),(4.5,22.5),(4.5,21.),(4.15,21.)],['glowP']*3,n=36,caps=(False,False)))
    # feather buttresses, team on the faces that look up and out
    for p in around(3,upteam(blade([(41,3.5),(33,12),(24,26),(14.5,42),(8.8,58)],[8.5,9.5,8,5,2.6],[6,5,4,3,2],'_b','_b','armor2',.8))): base.add(p)
    for p in around(3,block(-6,6,3.5,9,34,44,lambda n,p:'armor' if n[1]>.5 else 'armor2',1.)): base.add(p)
    # low side feathers and purple emitter crystals between the buttresses
    for da in(-17,17):
        for p in around(3,upteam(blade([(27,4),(34,10),(37.5,18),(37,25)],[4.5,5.4,4.4,1.2],[2.6,2.2,1.6,1],'_b','_b','armor2',.5)),60+da): base.add(p)
    for p in around(3,lathe([(4,3.2),(13,3.2),(19,0)],['glowP','glowP'],n=6).xf(t=(0,0,24)),60): base.add(p)
    for p in around(3,lathe([(4,2.),(9,2.),(12.5,0)],['glowP','glowP'],n=6).xf(t=(4.5,0,29)),60): base.add(p)
    for p in around(3,lathe([(4,2.),(9,2.),(12.5,0)],['glowP','glowP'],n=6).xf(t=(-4.5,0,29)),60): base.add(p)
    for p in around(3,lathe([(4,5.),(5.5,5.)],['armor2'],n=8).xf(t=(0,0,24)),60): base.add(p)
    # column
    base.add(lathe([(5,9),(10,8),(40,6.2),(60,5.6),(64,6.6),(66,6.6),(67,5.4),(70.5,5.4)],['armor','team','team','armor2','amber','armor2','metal'],n=12,caps=(False,True)))
    for y in(24,44): base.add(lathe([(y,7.8),(y+2.2,7.4)],['glowP'],n=12,caps=(False,False)))
    # orb: dark with a purple belt and lit seams, cradle underneath
    pr=[(OY-OR*np.cos(np.radians(a)),OR*np.sin(np.radians(a))) for a in range(0,181,15)]
    pr[0]=(pr[0][0],0.); pr[-1]=(pr[-1][0],0.)
    m=['armor2','armor2','dark','dark','dark','glowP','glowP','dark','dark','armor2','team','glowP']
    base.add(lathe(pr,m,n=18,caps=(False,False)))
    # vanes on a slow ring under the orb
    v=base.child('vanes',(0,70.5,0))
    v.add(collar(5.8,9.6,0,1.8,'armor2',12,.4,top='amber'))
    vane=blade([(8.6,1.),(15.5,6.5),(19.2,13),(20.8,20),(20.3,29),(17.2,38),(12.5,45)],[3.,3.2,3.2,3.,2.6,1.9,.7],[1.8,1.7,1.5,1.4,1.2,1,.8],'team','armor2','armor',.35)
    for p in around(3,vane): v.add(p)
    for p in around(3,lathe([(-1.2,0),(-.9,1.),(.9,1.),(1.2,0)],['glowP']*3,n=6).xf(t=(0,45.8,12.2))): v.add(p)
    base.child('sfxpoint1',(0,OY,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedlargecloakingtower',radius=45.8,height=64.,mid=(0,30.,0),scale=SC,dirt_top=24,palette=FED)
