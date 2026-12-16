"""Fed walker factory (f1landfac): a bird spreading its wings round the yard. Each side: four tall separate feather
plates on a machinery spine, stepping down to the front and leaning out; a tail fan of feathers with a glowing eye at
the back; hooked beaks as gate posts at the open front; chevrons on the floor point the way out (+z).
Four telescoping nano arms pump in the gaps between the feathers. The yard |x|<38, z>-40 stays free."""
from bldkit import *
SC=.9
XI,XO=38.5,44.     # wall inner face (lane is |x|<38), outer edge (footprint)
FZ=[(-31,70,-11),(-12.5,62,-4),(6,54,4),(24.5,46,11)]   # feather centre z, height
FW=6.8
def feather(H):
    """feather plate leaning out, outside team; modelled on the +x side round z=0"""
    b=blade([(40.6,.5),(40.9,H*.3),(42.,H*.62),(43.9,H*.9),(44.8,H)],[FW,FW+.3,FW,4.6,.7],[3.4,3.,2.5,1.8,1.],'team','armor','armor2',.6)
    return b.xf(Y(90))
def fan_mat(n,p):
    if n[2]<-.5: return 'team'
    if n[2]>.5: return 'armor'
    return 'armor2'
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    # floor: slab, pad ring, side bands, chevrons out to the front, rear vents
    base.add(plate([(-XI-1,-XO),(XI+1,-XO),(XI+1,XO),(-XI-1,XO)],0,.7,'armor2',.3))
    base.add(lathe([(.65,15.5),(1.,15.5),(1.15,15.),(1.15,13.4),(.65,13.)],['dark','amber','amber','dark'],n=32,caps=(False,False)))
    base.add(lathe([(.6,7),(.95,7),(.95,0)],['armor2','armor'],n=16,caps=(False,False)))
    for z in(17,27.5,38):
        for s in(1,-1):
            q=[(s*1.4,z+9),(s*1.4,z+4.5),(s*30,z-7),(s*30,z-2.5)]
            base.add(plate(q,.6,1.18,'team' if z<38 else 'amber',.25))
    for s_ in(1,-1): base.add(plate([(s_*32,-39),(s_*37.6,-39),(s_*37.6,43),(s_*32,43)],.6,1.1,'team',.3))
    base.add(plate([(-28,-38),(28,-38),(28,-31),(-28,-31)],.6,1.,'grille',.25))
    # wing spine: low machinery housing the feathers stand on
    sp=stack(ccw([(XI,-40.5),(XI+1.5,-44),(41.8,-44),(41.8,36),(XI,36)]),[(0,0),(6,0),(7.2,.6)],lambda n,p:'armor' if n[1]>.5 else('armor2' if n[0]>0 else 'armor'),'y')
    base.both(sp)
    base.both(block(XI-.25,XI+.4,4.2,5.4,-38,33,'glow',.15))
    for zc,H,tl in FZ:
        base.both(feather(H).xf(rot('x',-tl)).xf(t=(0,0,zc)))
        base.both(block(XI,XO,0,9,zc-7.6,zc+7.6,lambda n,p:'armor' if n[1]>.5 else('grille' if n[0]>.5 and p[1]<6.5 and abs(p[2]-zc)<4 else 'armor2'),1.2))
    # exhaust stacks in the gap nearest the front and at the rear corner
    for z in(15.25,-40.5):
        for p in pipe([(42.,9,z),(42.,20,z),(43.,23,z)],1.3,'metal',8,(False,True),'amber'): base.both(p)
        base.both(lathe([(22.6,1.5),(23.4,1.5)],['heat'],n=8).xf(t=(42.6,0,z)))
    # tail fan at the back with a glowing eye
    for ang,L,W,z0 in((0,58,13,-41.6),(28,50,12,-42.2),(-28,50,12,-42.2),(56,40,11,-42.8),(-56,40,11,-42.8)):
        leaf=[(-W*.5,0),(W*.5,0),(W*.62,L*.45),(W*.32,L*.84),(0,L),(-W*.32,L*.84),(-W*.62,L*.45)]
        base.add(stack(leaf,[(-44,0),(-43.6,.4),(z0,.4),(z0+.5,1.)],fan_mat,'z').xf(rot('z',ang),(0,9,0)))
    base.add(stack(ccw([(-XI,0),(XI,0),(XI,10),(-XI,10)]),[(-44,0),(-40.6,0)],lambda n,p:'team' if n[1]>.5 else 'armor2','z'))
    base.add(stack([(-8,0),(8,0),(9,16),(5,24),(-5,24),(-9,16)],[(-44,0),(-40.8,0),(-40.4,.6)],fan_mat,'z'))
    base.add(lathe([(-40.6,4.),(-40.2,3.4)],['glow'],'z',10,(False,True)).xf(t=(0,16,0)))
    # beaks: hooked gate posts at the front ends
    bk=blade([(33,1),(35,20),(37,37),(40,49),(44,52.5),(45.6,47)],[2.75,2.75,2.7,2.4,1.6,.5],[10,8,6.5,5,3,1.2],'team','armor','armor2',.5)
    for f in bk.faces:
        c=f.p.mean(0)
        if c[1]>45 and c[2]>41: f.mat='amber'
    base.both(bk.xf(t=(41.25,0,0)))
    base.both(block(XI,XO,0,10,33,44,lambda n,p:'armor' if n[1]>.5 else 'armor2',.8))
    base.both(block(XI-.2,XI+.3,36,38,38.5,41.5,'glow',.2))
    # nano arms: sleeve on the spine, telescoping shaft, nozzle looks in
    k=1
    for z in(-21.75,-3.25):
        for s in(1,-1):
            sl=block(-2.2,2.2,-2,12,-2.1,2.1,lambda n,p:'armor2' if n[1]<.5 else 'amber',.5,'y')
            base.add((sl if s>0 else sl.mirror()).xf(t=(s*41.3,9,z)))
            a=base.child('arm%d'%k,(s*41.3,9,z))
            arm=[block(-1.3,1.3,8,36,-1.3,1.3,'metal',.4,'y'),
                 block(-2.9,2.2,34,40.5,-2.2,2.2,lambda n,p:'team' if n[1]>.5 else 'armor',.7),
                 lathe([(-2.9,1.4),(-3.25,1.1)],['glow'],'x',8,(False,True)).xf(t=(0,37.2,0))]
            for p in arm: a.add(p if s>0 else p.mirror())
            a.child('nanopoint%d'%k,(-3.35*s,37.2,0)); k+=1
    base.child('pad',(0,0,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='f1landfac',radius=130.,height=60.,mid=(0,-68.,0),scale=SC,dirt_top=11,palette=FED)
