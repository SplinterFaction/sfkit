"""Fed Metal Extractor: a nest of four talons clutching a spinning drill head over a glowing ore bore.
The base with its four corner pads is the same at every level. Level k (tierK pieces) fills one more pad with a drill rig and adds a layer, glowing in that level's effect colour:
1 rig (orange), 2 converter ring round the talons (purple), 3 wing fans at the talon feet (green), 4 crown ring with spires and drill vanes (red)."""
from bldkit import *
import os
from loz_power_kit import GLOWG
SHOW=int(os.environ.get('MEXTIER','4'))            # preview only: build with fewer tiers
SC=.62
FREE=20.6                                                                  # spinner swing radius

GLOW=['glowO','glowP','glowG','glowR']
def rig(gl):
    """one corner drill rig, modelled towards +z (put on a diagonal)"""
    P=[]; z=37.5
    P.append(lathe([(3.2,5.4),(5,5.4),(5.6,4.6),(13,4.2),(13,4.9),(15.4,4.9),(15.4,3.6),(19.6,3.2),(20.6,2.2)],
                   ['armor2','armor2','metal','amber','amber','amber','metal','armor2'],n=10,caps=(False,True)).xf(t=(0,0,z+1.5)))
    P.append(lathe([(19.9,2.25),(21.6,1.6)],[gl],n=10,caps=(False,True)).xf(t=(0,0,z+1.5)))
    # feathered wing arching over the rig: team outside
    P.append(blade([(25.5,4.2),(28.5,12.5),(33.5,19.5),(40.5,22.5),(46,21)],[4.2,7.6,8.6,6.4,1.8],[2.,1.9,1.7,1.4,.8],'armor','armor2','armor2',.5))
    for s in(1,-1):
        P.append(blade([(27,3.6),(30,9.6),(35,13.6)],[3,3.4,1.2],[1.6,1.4,.8],'armor','armor','armor2',.4).xf(Y(s*24)).xf(t=(0,0,4)))
    P.append(block(-2.6,2.6,3.,7.4,44.4,47.6,lambda n,p:gl if n[1]>.8 else 'armor2',.5))           # ore hopper, hot load
    P+=pipe([(0,6.2,21.5),(0,6.2,25),(0,4.6,29)],1.4,'metal',8,(True,False),'amber')
    return P

def auger(r0,r1,y0,y1,turns,a0,t=.9,seg=9):
    """helical drill flight round the y axis"""
    N=int(turns*seg); S=[]
    for i in range(N+1):
        f=i/N; a=np.radians(a0+360*turns*f); y=y0+(y1-y0)*f; c,s=np.sin(a),np.cos(a)
        S.append([(c*r0,y-t,s*r0),(c*r1,y-t*.5,s*r1),(c*r1,y+t*.5,s*r1),(c*r0,y+t,s*r0)])
    return loft(S,lambda n,p:'amber' if np.hypot(p[0],p[2])>r1-1. else 'metal')

def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(4,27.5,21.5,27),4.2,c=.8))
    base.add(lathe([(4.1,17.2),(5.8,17.2),(6.4,16.2)],['armor2','armor2'],n=24,caps=(False,True)))
    base.add(lathe([(6.2,16.3),(6.2,9.6)],['glowO'],n=24,caps=(False,False)))                            # hot bore
    for p in around(8,box(-.8,.8,6.2,7.6,9.4,16.6,'dark',('-y',)),22.5): base.add(p)                          # grate over it
    # drill derrick column
    base.add(lathe([(6,10.4),(9.4,10.4),(9.4,11),(11,11),(12,10)],['armor2','amber','amber','armor2'],n=12,caps=(False,True)))
    # four talons clutching the head, team outside
    tal=blade([(29.5,3.8),(31.6,14),(30.8,27),(27.8,38.5),(24.6,47),(23.6,54.5),(21.8,61),(18.6,64.5)],
              [6.6,7.4,7.2,6,4.6,3.6,2.4,1.],[2.6,2.4,2.3,2.1,1.9,1.7,1.3,.8],'team','armor2','armor',.5)
    side=blade([(26,3.8),(27.6,11),(26.4,20),(23.6,25.5)],[3.4,3.8,3,1.],[1.8,1.6,1.4,.8],'armor','armor2','armor2',.4)
    for a in(0,90,180,270):
        R=lambda p:base.add(p.xf(Y(a)))
        R(tal)
        for s in(1,-1): R(side.xf(Y(s*17)))
        R(box(-3.6,3.6,4,8.4,25.6,29.8,'armor2',('-y',))); R(box(-2.6,2.6,5.2,7.2,29.6,30.3,'glowO',('-y','-z')))
    for a in(45,135,225,315):                                                                               # rig sockets: capped on the bare base
        base.add(box(-3,3,4,7.4,18.4,23.4,'armor2',('-y','-z')).xf(Y(a))); base.add(lathe([(21.4,1.9),(22.2,1.9)],['amber'],'z',8).xf(Y(a),(0,6.2,0)))
    for a in(45,135,225,315):                                                                               # corner pads, there at every level
        base.add(plinth(ngon(8,9.6,22.5),3.4,c=.6,foot=.9).xf(t=(0,0,37.5)).xf(Y(a)))
        base.add(block(-5,5,-.1,2.8,20,30.5,lambda n,p:'armor' if n[1]>.8 else 'armor2',.6).xf(Y(a)))
        base.add(lathe([(3.3,6.6),(4.2,6.6),(4.2,5.4),(3.6,5.4)],['amber','amber','dark'],n=10,caps=(False,True)).xf(t=(0,0,39)).xf(Y(a)))
    # spinning drill head
    sp=base.child('spinner',(0,50,0))
    sp.add(lathe([(-42,3.6),(-9.4,3.6),(-6,7.2),(-4,8.4)],['metal','metal','armor2'],n=10,caps=(True,False)))
    for k in(0,1): sp.add(auger(4,9.2,-37,-11,1.6,180*k))
    sp.add(collar(5.4,19.8,-4,1.6,'amber',16,.7,top='armor2'))
    sp.add(lathe([(-3.9,5.5),(-1.,5.5)],['dark'],n=12,caps=(False,False)))
    sp.add(lathe([(-.6,5.4),(-.6,.01)],['glowO'],n=12,caps=(False,False)))
    sp.add(lathe([(1.5,5.4),(3.6,5.4),(4.4,4.4)],['armor','armor'],n=12,caps=(False,False)))
    pet=blade([(5.6,2.4),(10,4.6),(15,4.6),(19,2.4)],[2.6,5.6,6.4,3.6],[1.5,1.5,1.3,1.],'team','dark','armor',.45).xf(rot('z',-14))
    for p in around(4,pet,45): sp.add(p)
    T=[base.child('tier%d'%(k+1),(0,0,0)) for k in range(SHOW)]
    for k,a in enumerate((45,225,135,315)[:SHOW]):
        for p in rig(GLOW[k]): T[k].add(p.xf(Y(a)))
    if SHOW>1:                                                             # converter ring: coils between the talons, pods on them
        t=T[1]; t.add(collar(30.6,35.4,25.6,29.4,'armor2',24,.8,top='amber'))
        t.add(lathe([(26.4,35.3),(26.4,36.3),(28.6,36.3),(28.6,35.3)],['glowP']*3,n=24,caps=(False,False)))
        for a in(0,90,180,270):
            t.add(block(-4.6,4.6,23.6,31.6,33.2,38.8,lambda n,p:'team' if n[1]>.7 else 'armor',.9).xf(Y(a))); t.add(box(-3,3,25.6,29.4,38.7,39.3,'glowP',('-z',)).xf(Y(a)))
        for a in(22.5,67.5,112.5,157.5,202.5,247.5,292.5,337.5): t.add(block(-1.7,1.7,24.4,30.8,30,36.4,'armor2',.5).xf(Y(a)))
    if SHOW>2:                                                             # wing fans at the talon feet, with heat cells
        t=T[2]
        for a in(0,90,180,270):
            for q,w,h in((31,1.,0),(-31,1.,0)):
                t.add(blade([(29.6,3.),(35.4,11),(39.4,20),(42,30),(43.6,39)],[4.2,6,5.8,4.2,1.],[2,1.9,1.7,1.4,.8],'team','armor2','armor',.45).xf(Y(a+q*.62)))
        for a in(22.5,67.5,112.5,157.5,202.5,247.5,292.5,337.5):              # cells standing on the converter ring, bright caps seen from above
            t.add(lathe([(30.6,3.3),(32,3.6),(34.4,3.6),(34.4,3.2),(38,3.2),(38,3.6),(39.6,3.2),(39.6,2.5),(41.4,1.7)],['armor2','armor2','dark','glowG','dark','team','team','glowG'],n=8,caps=(False,True)).xf(t=(0,0,33.2)).xf(Y(a)))
    if SHOW>3:                                                             # crown: ring on the talon tips, spires, extra vanes on the drill
        t=T[3]; t.add(collar(17.2,22.2,62,65.4,'armor2',24,.7,top='team'))
        t.add(lathe([(62.8,22.1),(62.8,23),(64.6,23),(64.6,22.1)],['glowR']*3,n=24,caps=(False,False)))
        for a in(0,90,180,270):
            t.add(blade([(22,61),(24.6,67.5),(24.4,74.5),(21.4,81.5)],[3.6,4,2.8,.6],[2,1.8,1.5,.8],'team','armor2','armor',.45).xf(Y(a)))
            t.add(block(-2,2,60.6,67,20.6,24.4,lambda n,p:'glowR' if n[1]>.8 else 'armor2',.5).xf(Y(a+45))); t.add(beam((0,62.4,21.4),(0,30.5,33.6),1.8,1.8,'metal',up=(0,0,1)).xf(Y(a+45)))
        q=sp.child('tier4b',(0,0,0))
        for p in around(4,blade([(5.6,6),(10,8.6),(14.4,9.4)],[1.4,2.2,.8],[1.2,1.2,.8],'armor','dark','amber',.3),0): q.add(p)
        q.add(lathe([(4.2,4.4),(7.5,3.4),(9.6,1.2)],['armor2','glowR'],n=10,caps=(False,True)))
    base.child('sfxpoint1',(0,53,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedmetalextractor'+('' if SHOW==4 else '_t%d'%SHOW),radius=45.,height=77.,mid=(0,37.,0),scale=SC,dirt_top=18,palette={**FED,**GLOWG})
