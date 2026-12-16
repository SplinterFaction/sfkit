"""Fed large cloaking tower: a tall perch. Three feather buttresses lift a slim team-coloured column that holds a dark
purple orb; three swept antenna vanes circle the orb slowly."""
from bldkit import *
SC=.42
OY=88.; OR=16.5           # orb centre, radius
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(3,23.,17.5,36,60),3.4,c=.8,foot=.8))
    base.add(lathe([(3.3,13),(4.6,13),(5.2,12.2)],['armor2','armor2'],n=18,caps=(False,True)))
    # feather buttresses
    for p in around(3,blade([(21.5,3.),(18.5,14),(13,30),(8.6,46),(7.2,58)],[5.2,5.6,4.8,3.4,2.2],[4.6,4,3.4,2.6,2],'team','armor2','armor',.6)): base.add(p)
    for p in around(3,blade([(17,3.),(19.8,10),(21,18),(20.4,24)],[3,3,2.4,.8],[2.2,1.8,1.5,1],'armor','armor2','armor2',.4),60): base.add(p)
    for p in around(3,block(-3.2,3.2,3,8.5,17.5,21,lambda n,p:'glowP' if n[2]>.5 else 'armor2',.6),60): base.add(p)
    # column
    base.add(lathe([(5,9),(10,8),(40,6.2),(60,5.6),(64,6.6),(66,6.6),(67,5.4),(70.5,5.4)],['armor','team','team','armor2','amber','armor2','metal'],n=12,caps=(False,True)))
    for y in(24,44): base.add(lathe([(y,7.8),(y+2.2,7.4)],['glowP'],n=12,caps=(False,False)))
    # orb: dark with a purple belt and lit seams, cradle underneath
    pr=[(OY-OR*np.cos(np.radians(a)),OR*np.sin(np.radians(a))) for a in range(0,181,15)]
    pr[0]=(pr[0][0],0.); pr[-1]=(pr[-1][0],0.)
    m=['armor2','armor2','dark','dark','dark','glowP','glowP','dark','dark','dark','armor2','armor2']
    base.add(lathe(pr,m,n=18,caps=(False,False)))
    # vanes on a slow ring under the orb
    v=base.child('vanes',(0,70.5,0))
    v.add(collar(5.8,9.6,0,1.8,'armor2',12,.4,top='amber'))
    vane=blade([(8.6,1.),(15.5,6.5),(19.2,13),(20.8,20),(20.3,29),(17.2,38),(12.5,45)],[1.9,1.8,1.7,1.6,1.4,1.1,.5],[1.8,1.7,1.5,1.4,1.2,1,.8],'team','armor2','armor',.35)
    for p in around(3,vane): v.add(p)
    for p in around(3,lathe([(-1.2,0),(-.9,1.),(.9,1.),(1.2,0)],['glowP']*3,n=6).xf(t=(0,45.8,12.2))): v.add(p)
    base.child('sfxpoint1',(0,OY,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedlargecloakingtower',radius=45.8,height=64.,mid=(0,30.,0),scale=SC,dirt_top=24,palette=FED)
