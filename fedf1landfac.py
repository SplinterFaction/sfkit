"""Fed walker factory (f1landfac): a nest you walk out of. Two swept wing walls of feathers, tallest at the back,
two hooked beaks flank the open front; chevrons on the floor point the way out (+z). Four nano arms sway on the wings."""
from bldkit import *
SC=.9
XI,XO=38.5,44.     # wall inner face (lane is |x|<38), outer edge (footprint)
def wing_mat(n,p):
    if n[1]>.8: return 'armor'
    if n[0]>.25 and n[1]>.12: return 'team'
    if abs(n[2])>.7: return 'armor2'
    if n[0]<-.5: return 'armor'
    return 'armor2'
def feather(z0,z1,h0,h1):
    """one wall segment on the +x side, outer face slopes up and in (team from above)"""
    S=lambda z,h:[(XI,0,z),(XO,0,z),(XO,5.5,z),(XI+2.2,h-.6,z),(XI+1.6,h,z),(XI,h-1.4,z)]
    return loft([S(z0,h0),S(z0+.8,h0+.4),S(z1-.8,h1+.4),S(z1,h1)],wing_mat)
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    # floor: one slab, rear vent strip, pad ring, chevrons out to the front
    base.add(plate([(-XO,-XO),(XO,-XO),(XO,XO),(-XO,XO)],0,.7,'armor2',.3))
    base.add(lathe([(.65,15.5),(1.,15.5),(1.15,15.),(1.15,13.4),(.65,13.)],['dark','amber','amber','dark'],n=32,caps=(False,False)))
    base.add(lathe([(.6,7),(.95,7),(.95,0)],['armor2','armor'],n=16,caps=(False,False)))
    for z in(17,27.5,38):
        for s in(1,-1):
            q=[(s*1.4,z+9),(s*1.4,z+4.5),(s*30,z-7),(s*30,z-2.5)]
            base.add(plate(q,.6,1.18,'team' if z<38 else 'amber',.25))
    base.add(plate([(-30,-38),(30,-38),(30,-30),(-30,-30)],.6,1.,'grille',.25))
    for x in(-20,0,20): base.add(plate([(x-8,-36.6),(x+8,-36.6),(x+8,-31.4),(x-8,-31.4)],.9,1.15,'dark',.2))
    # wing walls: four feathers, rear tall, stepping down to the front
    H=[(-44,-24.5,62,54),(-23.5,-4.5,55,47),(-3.5,15.5,48,40),(16.5,35,41,33)]
    for z0,z1,h0,h1 in H:
        f=feather(z0,z1,h0,h1); base.both(f)
        base.both(block(XI-.25,XI+.6,6,h1-6,z0+3,z1-3,'line',.2))            # inner light strip
    # rear wall with the nest crest
    R=lambda x,h:[(x,0,-XO),(x,0,-40.3),(x,h-1.2,-40.3),(x,h,-41.2),(x,6,-XO)]
    base.add(loft([R(-XI,30),R(-14,30),R(-9,44),R(9,44),R(14,30),R(XI,30)],lambda n,p:'team' if n[2]<-.25 and n[1]>.1 else('armor' if n[1]>.8 else('armor' if n[2]>.5 else 'armor2'))))
    base.add(block(-5,5,34,38,-40.6,-40.2,'glow',.15))
    for x in(-24,24): base.add(block(x-5,x+5,14,24,-40.5,-40.1,'grille',.2))
    # beaks: hooked gate wings at the front ends
    bk=blade([(34,1),(37,18),(39.5,34),(42.5,45),(46.5,47),(48.5,42.5)],[2.75,2.75,2.6,2.3,1.6,.5],[9,7.5,6,4.6,3,1.2],'team','armor','armor2',.5)
    for f in bk.faces:
        if f.p.mean(0)[1]>43 and f.p.mean(0)[2]>45: f.mat='amber'
    base.both(bk.xf(t=(41.2,0,0)))
    base.both(block(XI,XO,0,8,34,44,'armor2',.6))
    # nano arms: knuckle on the feather ridge, arm up, nozzle looks in
    k=1
    for z,h in((-14,51),(6,44)):
        for s in(1,-1):
            a=base.child('arm%d'%k,(s*40.6,h,z))
            arm=[lathe([(-1.6,2.),(1.6,2.)],['amber'],'x',10),block(-1.,1.,0,11,-1.2,1.2,'armor',.4,'y'),
                 block(-2.2,1.3,10,13.6,-1.7,1.7,lambda n,p:'team' if n[1]>.5 else 'armor2',.5),
                 lathe([(-2.2,1.),(-2.55,.8)],['dark'],'x',8,(False,True))]
            for p in arm: a.add(p if s>0 else p.mirror())
            a.child('nanopoint%d'%k,(-2.6*s,11.8,0)); k+=1
    base.child('pad',(0,0,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='f1landfac',radius=130.,height=60.,mid=(0,-68.,0),scale=SC,dirt_top=11,palette=FED)
