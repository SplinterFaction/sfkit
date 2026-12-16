"""Loz air builder (tier 1): a hovering three-armed seed pod. A round segmented hub with a glowing crown, three swept blade wings
in a pinwheel, a pair of down-facing lift fans flanking each wing root, and under each wing tip a mantis arm that ends in the
Loz nano claw (commander / builder truck look). The script moves nothing; pivots are kept as in the original.
Modelled in elmos (lozairkit.scaled). Pieces: base > wingN > nanoarmN > nanoN > nanopointN, wingNthrust1/2"""
from lozairkit import *
K=.35
def build():
    base=Piece('base',(0,0,0)); D=[]; d=deco(D)
    # ---------------- hub: segmented dome, team band, crown light; a short keel spool below
    base.add(lathe([(4.6,1.2),(5.0,3.0),(5.6,4.6),(6.6,5.1),(7.6,5.1),(8.0,4.7),(8.8,4.7),(9.8,3.9),(10.6,2.6),(11.0,1.4)],
                   ['dark','armor2','armor2','team','armor2','armor','armor','team','armor'],'y',18,(True,False)))
    base.add(lathe([(10.9,1.5),(11.25,1.1),(11.45,0)],['glow','glow'],'y',12,(False,False)))
    base.add(lathe([(2.6,0),(3.0,.9),(4.0,1.3),(4.7,1.5)],['heat','metal','dark'],'y',10,(False,False)))
    # ---------------- one wing in the wing1 frame (radial = +x), rotated for wings 2 and 3
    def wm(n,c):
        if n[1]<-.3: return 'armor2'
        if n[1]>.8: return 'team'
        return 'armor2'
    WG=ccw([(3.6,4.4),(6.5,4.0),(8.2,1.7),(12.6,1.7),(15,2.6),(19.5,2.0),(23.4,.2),(24.4,-1.6),(23,-2.8),(19,-3.0),(15.5,-3.4),(12.6,-1.7),(8.2,-1.7),(6.5,-4.0),(3.6,-4.4)])
    W=[stack(WG,[(7.6,.25),(7.85,0),(8.25,0),(8.55,[.3]*15)],wm,'y')]
    W.append(stack(ccw([(4.5,-.9),(4.5,.9),(15,.6),(22.5,-.6),(22.5,-1.4),(15,-.6)]),[(8.45,.1),(8.55,0),(9.2,.25),(9.5,.45)],
                   lambda n,c:'armor' if n[1]>.6 else 'armor2','y',(False,True)))          # dorsal ridge
    W.append(block(13.4,16.4,6.6,7.9,-1.4,1.4,'armor2',.35,'x'))                                   # shoulder for the mantis arm
    W.append(block(23.0,24.2,7.9,8.3,-2.2,-.2,'glow',.12,'x'))
    fn=fan(1.55,2.4,6,grille=True)
    pod=block(8.4,12.4,7.6,8.4,-5.4,5.4,'armor2',.3,'x')                                         # cross spar carrying the two fans
    for z in(3.4,-3.4):
        for p in fn: W.append(p.xf(t=(10.4,6.3,z)))
    # mantis arm (nanoarm piece) and claw (nano piece, pointing outwards)
    A=[lathe([(-1.,.75),(1.,.75)],['amber'],'z',10).xf(t=(15,7.0,0)),
       beam((15,7.0,0),(18.6,4.0,0),1.5,1.3,lambda n,c:'team' if n[1]>.5 else 'armor',up=(0,0,1)),
       lathe([(-.8,.62),(.8,.62)],['amber'],'z',10).xf(t=(18.6,4.0,0)),
       beam((18.6,4.0,0),(20.6,2.4,0),1.15,1.0,'armor2',up=(0,0,1)),
       beam((15.6,6.0,.0),(19.8,3.0,0),.35,.35,'metal',up=(0,0,1)).xf(t=(0,0,.9))]
    k=.62; C=[p.xf(rot('y',90),(-8.6*k,0,0)) for p in claw(k)]                                # tip at the nano origin
    for i in range(3):
        R=rot('y',120*i); O=np.array([0,8.,0]); w=base.child('wing%d'%(i+1),tuple(O))
        for p in W: w.add(p.xf(R,-O))
        a=w.child('nanoarm%d'%(i+1),(0,-.7,0)); OA=np.array([0,7.3,0])
        for p in A: a.add(p.xf(R,-OA))
        tip=R@np.array([25.8,2.4,0]); n_=a.child('nano%d'%(i+1),tuple(tip-OA))
        for p in C: n_.add(p.xf(R))
        n_.child('nanopoint%d'%(i+1),(0,0,0))
        for j,z in((1,3.4),(2,-3.4)):
            q=R@np.array([10.4,6.2,z]); w.child('wing%dthrust%d'%(i+1,j),tuple(q-O))
    root,D=scaled(base,D,1/K)
    return dict(root=root,decals=D,name='lozairengineer',radius=24.,height=11.5,mid=(0,7.,0),scale=K,dirt_top=0)
