"""Fed aircraft plant: a floating nest. Round flight deck on a bowl hull, four talon nacelles with twin jets underneath,
two feathered nano wings rising at the sides, a beak prow marks the front (+z). Everything floats at y 50..110."""
from bldkit import *
SC=.6
Y0=65.                         # base origin (world); everything below in base coordinates
DK=77.2-Y0                     # deck top
def build():
    base=Piece('base',(0,Y0,0)); D=[]; d=decal(D)
    # deck: rim lip, flat disc
    base.add(lathe([(DK-7.5,29),(DK-2.6,34.6),(DK+.5,34.6),(DK+1.1,33.9),(DK+1.1,33.1),(DK,32.7)],['armor2','team','armor','armor','armor2'],n=32,caps=(False,False),smooth=False))
    base.add(lathe([(DK,32.7),(DK,0)],['armor2'],n=32,caps=(False,False),smooth=False))
    base.add(lathe([(DK-.05,13.6),(DK+.3,13.6),(DK+.3,11.2),(DK-.05,11.2)],['amber','amber','amber'],n=32,caps=(False,False)))
    for k in range(8): base.add(plate([(-1.2,15),(1.2,15),(1.2,18),(-1.2,18)],DK-.05,DK+.3,'armor').xf(Y(45*k)))
    for z in(19,26):                                                                      # chevrons to the front
        for s in(1,-1): base.add(plate([(s*.9,z+7.5),(s*.9,z+3.6),(s*19,z-5.5),(s*19,z-1.6)],DK-.05,DK+.35,'team',.2))
    for s in(1,-1):                                                                       # side bands under the wings
        base.add(plate([(s*24,-20),(s*30.5,-14),(s*30.5,14),(s*24,20)],DK-.05,DK+.35,'team',.2))
    base.add(plate([(-12,-31),(12,-31),(9,-24),(-9,-24)],DK-.05,DK+.3,'grille',.2))
    # bowl hull with a hot core underneath
    base.add(lathe([(DK-7.5,29),(-2,26),(-6,19),(-9,12),(-10,7),(-10,3)],['armor','armor2','armor','armor2','dark'],n=24,caps=(False,False)))
    base.add(lathe([(-10,3),(-11,2.4),(-11,0)],['heat','heat'],n=12,caps=(False,False)))
    # talon nacelles, two jets each, under the four corners
    E={}
    for sx in(1,-1):
        for sz in(1,-1):
            a=np.degrees(np.arctan2(sx,sz)) if True else 0
            def P(r,ang): t=np.radians(ang); return (sx*np.sin(t)*r,sz*np.cos(t)*r)
            pod=[block(-7.5,7.5,-6,2.5,25.5,36.,lambda n,p:'team' if n[1]>.5 else('dark' if n[1]<-.5 else 'armor'),1.2),
                 block(-5.5,5.5,-9.5,-5.5,27,35,'armor2',1.)]
            for p in pod: base.add(p.xf(Y(np.degrees(np.arctan2(sx*np.sin(np.radians(47.5)),sz*np.cos(np.radians(47.5)))))))
            for ang,r,idx in((40,30.5,None),(55,31.5,None)):
                x,z=P(r,ang)
                base.add(lathe([(-9.4,3.),(-12,3.),(-13.4,2.6),(-13.4,1.8),(-12.4,1.4)],['armor2','dark','metal','heat'],n=10,caps=(False,True)).xf(t=(x,0,z)))
                E[(sx,sz,ang)]=(x,-14.6,z)
    order=[(1,1,40),(-1,1,40),(1,1,55),(1,-1,55),(-1,1,55),(-1,-1,55),(1,-1,40),(-1,-1,40)]
    for i,k in enumerate(order): base.child('engine%d'%(i+1),E[k])
    # beak prow at the front, tail fan at the back
    bk=stack([(-9,29),(9,29),(3,36.5),(0,37.6),(-3,36.5)],[(DK-6,0),(DK-1,0),(DK+.6,0),(DK+1.4,.8)],lambda n,p:'team' if n[1]>.5 else('amber' if p[2]>35 else 'armor'),'y')
    base.add(bk); base.add(block(-1.4,1.4,DK-5,DK-1,35,37.2,'glow',.3))
    for k in(-1,0,1):
        base.add(blade([(-30,DK-1),(-34,DK-4),(-36.4,DK-9)],[3,3,1.4],[2.6,2,1.2],'team','armor2','armor',.4).xf(Y(k*14)))
    # nano wings: feathered, swaying, nozzle at the tip
    for i,s in((1,1),(2,-1)):
        w=base.child('wing%d'%i,(s*33.,DK,0))
        wing=[blade([(-15,.5),(-9,11),(-1,19.5),(8,25),(13,25.5)],[2.2,2.2,2,1.8,1.4],[8,7,5.5,3.8,2.4],'team','armor','armor2',.5),
              blade([(-17,.5),(-13,6.5),(-7,10)],[1.6,1.6,1],[4,3,1.6],'armor','armor2','armor2',.4).xf(t=(s*-.3,0,0)),
              block(-2.8,2.8,-1.2,2.2,-17,7,'armor2',.6),
              lathe([(-1.6,2.6),(1.6,2.6)],['amber'],'x',10).xf(t=(0,1,-14))]
        for p in wing: w.add(p if s>0 else p.mirror())
        hd=block(-2.4,1.4,22.4,27.2,8.5,14.5,lambda n,p:'armor2',.6); w.add(hd if s>0 else hd.mirror())
        nz=lathe([(-2.4,1.2),(-3.2,.9)],['glow'],'x',8,(False,True)).xf(t=(0,25,11.5)); w.add(nz if s>0 else nz.mirror())
        w.child('nanopoint%d'%i,(-3.4*s,25,11.5))
    r=base.child('ring1',(0,-8,0)); r.add(collar(20.,24.,-1.1,1.1,'armor2',24,.4,top='amber'))
    for p in around(4,block(-2,2,-1.6,1.6,23.5,25.4,'team',.4),45): r.add(p)
    base.child('pad',(0.5,DK,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedairplant',radius=75.4,height=107.,mid=(0,65.,0),scale=SC,dirt_top=0,palette=FED)
