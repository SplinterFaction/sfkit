"""Fed aircraft plant: a floating nest. A round flight deck (about 104 flat across) on a ribbed bowl hull, four talon
pods with twin jets reach out at the diagonals, two feathered nano wings rise at the sides, a beak prow marks the
front (+z) and a tail fan the back. Everything floats at y 50..105."""
from bldkit import *
SC=.6
Y0=65.                         # base origin (world); everything below in base coordinates
DK=77.2-Y0                     # deck top
R=56.                          # deck radius
ENG=[(39.8,47.9),(-39.1,47.9),(56.1,39.1),(56.1,-39.5),(-55.1,39.1),(-55.2,-39.5),(39.8,-48.2),(-39.1,-48.2)]
def build():
    base=Piece('base',(0,Y0,0)); D=[]; d=decal(D)
    # deck: rim lip, flat disc, pad ring, lamps, markings
    base.add(lathe([(DK-7.5,R-6),(DK-2.6,R),(DK+.5,R),(DK+1.1,R-.7),(DK+1.1,R-2.),(DK,R-2.6)],['armor2','team','armor','armor','armor2'],n=40,caps=(False,False),smooth=False))
    base.add(lathe([(DK,R-2.6),(DK,0)],['armor2'],n=40,caps=(False,False),smooth=False))
    base.add(lathe([(DK-.05,19.5),(DK+.3,19.5),(DK+.3,16.6),(DK-.05,16.6)],['amber']*3,n=40,caps=(False,False)))
    base.add(lathe([(DK-.05,37),(DK+.25,37),(DK+.25,35.6),(DK-.05,35.6)],['armor']*3,n=40,caps=(False,False)))
    for k in range(8): base.add(plate([(-1.6,22),(1.6,22),(1.6,26),(-1.6,26)],DK-.05,DK+.3,'glow' if k%2 else 'armor').xf(Y(45*k)))
    for z in(30,40):                                                                      # chevrons to the front
        for s in(1,-1): base.add(plate([(s*1.2,z+10),(s*1.2,z+5),(s*27,z-7.5),(s*27,z-2.5)],DK-.05,DK+.35,'team',.2))
    for s in(1,-1): base.add(plate([(s*39,-30),(s*49,-19),(s*49,19),(s*39,30)],DK-.05,DK+.35,'team',.2))   # side bands under the wings
    base.add(plate([(-17,-50),(17,-50),(13,-40),(-13,-40)],DK-.05,DK+.3,'grille',.2))
    # rim feathers: low team plates on the lip between the talons
    for a in(0,90,180,270):
        for da in(-12,12):
            if a==0 or a==180: continue
            base.add(slabon([(-5,DK+1.1,R-2.2),(5,DK+1.1,R-2.2),(4,DK+1.1,R-.6),(-4,DK+1.1,R-.6)],.5,.3,'team','armor2').xf(Y(a+da)))
    # bowl hull with ribs and a hot core underneath
    base.add(lathe([(DK-7.5,R-6),(-2,44),(-6,32),(-9,20),(-10,12),(-10,5)],['armor','armor2','armor','armor2','dark'],n=32,caps=(False,False)))
    base.add(lathe([(-10,5),(-11.5,4),(-11.5,0)],['heat','heat'],n=16,caps=(False,False)))
    for p in around(12,block(-1.4,1.4,-6,4,33,49,'armor2',.5),15): base.add(p)
    # talon pods with twin jets at the original engine places
    for sx in(1,-1):
        for sz in(1,-1):
            a=np.degrees(np.arctan2(sx*np.sin(np.radians(48)),sz*np.cos(np.radians(48))))
            pod=[block(-5,5,-5,2.5,36,58,lambda n,p:'team' if n[1]>.5 else('dark' if n[1]<-.5 else 'armor2'),1.),
                 block(-13,13,-8,2.2,56,74,lambda n,p:'team' if n[1]>.5 else('dark' if n[1]<-.5 else 'armor'),2.),
                 stack([(-9,0),(9,0),(0,9)],[(-7.6,0),(1.6,0),(2.6,.8)],lambda n,p:'amber' if n[1]>.5 else 'armor2','y').xf(t=(0,0,73.5))]
            for p in pod: base.add(p.xf(Y(a)))
    for i,(x,z) in enumerate(ENG):
        base.add(lathe([(-7.5,3.4),(-11.5,3.4),(-13.4,3.),(-13.4,2.1),(-12.4,1.6)],['armor2','dark','metal','heat'],n=12,caps=(False,True)).xf(t=(x,0,z)))
        base.child('engine%d'%(i+1),(x,-15.,z))
    # beak prow at the front, tail fan at the back
    base.add(stack([(-16,R-8),(16,R-8),(5,R+8),(0,R+10),(-5,R+8)],[(DK-6,0),(DK-1,0),(DK+.6,0),(DK+1.4,.8)],lambda n,p:'team' if n[1]>.5 else('amber' if p[2]>R+5 else 'armor'),'y'))
    base.add(block(-1.8,1.8,DK-5,DK-1,R+6,R+9,'glow',.3))
    for k in(-1,0,1):
        base.add(blade([(-(R-6),DK-1),(-(R+2),DK-4),(-(R+9),DK-9)],[4,4,1.6],[3,2.4,1.4],'team','armor2','armor',.5).xf(Y(k*12)))
    # nano wings: feathered, swaying, nozzle at the tip
    for i,s in((1,1),(2,-1)):
        w=base.child('wing%d'%i,(s*57.5,DK,0))
        wing=[blade([(-24,.5),(-15,11),(-2,19.5),(12,25),(19,25.5)],[4.2,4.4,4.,3.,1.8],[10,8.5,6.5,4.4,2.8],'team','armor','armor2',.6),
              blade([(-26,.5),(-16,8.5),(-3,14.5),(9,17.5),(14,17)],[3.,3.2,2.8,1.8,.6],[7,6,4.6,3,1.6],'team','armor2','armor2',.5).xf(t=(5.,0,0)),
              blade([(-27,.5),(-19,5.5),(-8,9.5),(2,10.5)],[2.6,2.6,2,.6],[5,4,2.8,1.4],'team','armor2','armor2',.4).xf(t=(8.8,0,0)),
              block(-4.4,10.6,-1.4,2.4,-29,12,'armor2',.8),
              lathe([(-2.,3.),(2.,3.)],['amber'],'x',12).xf(t=(0,1.2,-24))]
        for p in wing: w.add(p if s>0 else p.mirror())
        hd=block(-3.,1.8,22.4,28.4,12.5,20.5,lambda n,p:'team' if n[1]>.5 else 'armor2',.7); w.add(hd if s>0 else hd.mirror())
        nz=lathe([(-3.,1.4),(-3.9,1.)],['glow'],'x',8,(False,True)).xf(t=(0,25.4,16.5)); w.add(nz if s>0 else nz.mirror())
        w.child('nanopoint%d'%i,(-4.1*s,25.4,16.5))
    r=base.child('ring1',(0,-9.5,0)); r.add(collar(27.,32.5,-1.2,1.2,'armor2',32,.4,top='amber'))
    for p in around(4,block(-2.6,2.6,-1.8,1.8,32,34.4,'team',.5),45): r.add(p)
    base.child('pad',(0.5,DK,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedairplant',radius=75.4,height=107.,mid=(0,65.,0),scale=SC,dirt_top=0,palette=FED)
