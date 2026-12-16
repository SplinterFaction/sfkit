"""Condor, Federation tier 2 gunship transport: a soaring bird of prey.
Hooked beak head on twin booms that frame an open cargo slot over `link`, cradle claws round it.
Broad wings with sawtooth secondary feathers and four splayed primary feathers past the wing engines; a fan tail with the rear engines.
Four orange gatling balls hang under the wings and tail. Built in elmos, scaled by 1/SC at the end."""
from fedairkit import *
SC=.5

def build():
    base=Piece('base',(0,0,0)); D=[]
    def hm(n,c):
        if n[1]<-.45: return 'armor2'
        if n[1]>.75 and abs(c[0])<4: return 'team'
        if n[1]>.3: return 'armor'
        return 'armor2'
    sec=lambda z,*h:[(x,y,z) for x,y in h]+[(-x,y,z) for x,y in h[::-1]]
    # ================= head: hooked beak, deep cheeks, eye slits; joins the boom fronts
    base.add(loft([sec(21.2,(.25,1.2),(.3,1.55),(.25,1.9)),
                   sec(19.2,(1.1,.4),(1.4,2.6),(.8,3.4)),
                   sec(15.5,(2.6,.3),(3.4,3.2),(2.2,5.0)),
                   sec(11.5,(4.0,.6),(5.0,3.6),(3.2,6.2)),
                   sec(7.5,(4.6,.9),(5.4,3.8),(3.6,6.0)),
                   sec(4.0,(4.6,1.2),(5.0,3.8),(3.4,5.4)),
                   sec(1.8,(4.6,1.6),(4.8,3.6),(3.0,4.6))],hm))
    base.add(slabon([(-1.6,5.05,14.5),(1.6,5.05,14.5),(2.6,5.95,10.5),(-2.6,5.95,10.5)],.4,.18,'team','armor2'))
    base.both(block(1.9,2.85,3.6,4.1,14.6,16.4,'glowO',.12,'x'))                                   # eyes
    base.add(beam((0,2.7,20.6),(0,.7,21.4),.45,.5,'armor2',taper=.4))                           # beak hook
    # ================= twin booms, open slot between them (the cargo bay)
    def boom(s):
        r=lambda z,w,y0,y1:[(s*6.5+x,y,z) for x,y in((-w,y0+.4),(-w+.5,y0),(w-.5,y0),(w,y0+.4),(w,y1-.6),(w-.7,y1),(-w+.7,y1),(-w,y1-.6))]
        return loft([r(12,1.9,.9,4.1),r(6,2.1,.6,4.6),r(-8,2.1,.6,4.6),r(-18,1.9,.7,4.2),r(-24.6,1.4,1.0,3.4)],hm)
    for s in(1,-1):
        base.add(boom(s))
        base.add(slabon([(s*5.0,4.6,5),(s*8.0,4.6,5),(s*8.0,4.6,-9),(s*5.0,4.6,-9)],.5,.2,'team','armor2'))
        base.add(slabon([(s*5.3,4.33,11.4),(s*7.7,4.33,11.4),(s*7.7,4.6,5.6),(s*5.3,4.6,5.6)],.35,.16,'armor','armor2'))
        base.add(slabon([(s*5.3,4.6,-9.6),(s*7.7,4.6,-9.6),(s*7.7,4.25,-17.4),(s*5.3,4.25,-17.4)],.35,.16,'armor','armor2'))
        base.add(stack(ccw([(s*8.2,7.4),(s*10.6,4.6),(s*11.4,-2),(s*10.6,-10.4),(s*8.2,-11.6)]),[(.7,.4),(1.2,0),(3.2,0),(3.9,[.6,.9,.9,.9,.6])],
                       lambda n,c:'armor2' if n[1]<-.3 else('armor' if n[1]>.5 else 'armor2'),'y'))          # wing shoulder
    # cross members: winch yoke over link, rear spar, tail spar
    base.add(block(-5,5,3.2,4.5,-1.2,1.2,lambda n,c:'dark' if n[1]<-.3 else 'armor2',.3,'x'))
    base.add(block(-1.6,1.6,1.8,4.8,-1.6,1.6,lambda n,c:'dark' if n[1]<-.3 else 'armor',.35))
    base.add(lathe([(1.2,1.3),(1.8,1.3)],['amber'],'y',12,(True,False)))                          # hoist ring
    base.add(block(-5,5,2.6,4.2,-13.5,-11.5,lambda n,c:'dark' if n[1]<-.3 else 'armor2',.3,'x'))
    base.add(block(-5,5,1.6,3.4,-24,-21.5,lambda n,c:'dark' if n[1]<-.3 else 'armor2',.3,'x'))
    # cradle claws round the slot
    claw=[lathe([(-.6,.7),(.6,.7)],['amber'],'z',10,(True,True)),
          beam((0,0,0),(-.7,-2.6,0),1.1,1.1,'metal',up=(0,0,1)),
          beam((-.7,-2.6,0),(-2.1,-3.3,0),1.0,1.0,'armor2',up=(0,0,1),taper=.55),
          lathe([(-.55,.55),(.55,.55)],['amber'],'z',8,(True,True)).xf(t=(-.7,-2.6,0))]
    for z in(5,-8.5):
        for s in(1,-1):
            for p in claw: base.add(p.xf(rot('y',0 if s>0 else 180),(s*4.6,1.4,z)))
    # ================= wings: inner plate with sawtooth secondaries, wrist engine pod, four primaries
    inner=[(4.6,6.0),(12,4.8),(20,2.6),(25.6,0.6),(25.6,-5.2),(22,-8.4),(20.2,-7.4),(18.4,-10.6),(16.6,-8.8),(14.6,-11.4),(12.6,-9.4),(10.4,-12),(8.4,-10.2),(4.6,-10.2)]
    W=plate(inner,1.35,2.35,'armor',.4,bot='armor2')
    base.both(W)
    base.both(underplate([(9,3.4),(21,2.4),(21,-6.8),(9,-8.2)],1.35,.35))
    def fp(q,m='team'): base.both(slabon([(x,2.35,z) for x,z in q],.3,.16,m,'armor2'))
    fp([(9,4.6),(16,3.6),(16,-7.6),(9,-8.4)])
    fp([(16.9,2.9),(21.0,1.9),(21.0,-6.6),(16.9,-7.2)],'armor')
    # primaries, each one a step lower than the one in front of it
    for i,(b,t,w) in enumerate((((24.4,.2),(33.2,1.8),2.4),((24.8,-2.0),(33.0,-3.4),2.3),((24.4,-4.2),(31.0,-8.8),2.2),((23.2,-6.2),(27.2,-12.4),2.1))):
        base.both(feather(b,t,w,w*.92,1.55-.18*i,.75,'armor' if i%2 else 'team'))
    E1=(23,2.2,-6.5)
    nac=nacelle(11.2,2.0)
    base.both(nac.xf(t=(E1[0],E1[1],E1[2]+.3)))
    base.child('engine1',E1); base.child('engine2',(-E1[0],E1[1],E1[2]))
    # ================= tail: fan of feathers between the rear engines, twin canted fins
    tail=[(4.6,-14.2),(12,-14.8),(18,-16.2),(23,-18.8),(24.8,-21.4),(22.6,-22.2),(21,-21.2),(19.4,-23.6),(17.6,-22.4),(16.4,-23.0),(12,-23.0),(10.4,-22.0),(8.6,-24.8),(4.6,-24.2)]
    base.both(plate(tail,1.5,2.4,'armor',.35,bot='armor2'))
    base.both(underplate([(9.5,-15.2),(19,-17),(19,-21),(9.5,-22.6)],1.5,.3))
    base.both(feather((19.6,-18.0),(24.8,-21.4),2.2,1.8,1.6,.75,'team'))
    E3=(14.3,2.1,-23.3)
    nac2=nacelle(10.5,1.8)
    base.both(nac2.xf(t=(E3[0],E3[1],E3[2]+.3)))
    base.child('engine3',E3); base.child('engine4',(-E3[0],E3[1],E3[2]))
    fin=ccw([(-16.5,3.6),(-24.6,3.6),(-26.2,9.2),(-24.4,9.4),(-20,4.6)])
    F=stack([(z,y) for z,y in fin],[(-.45,.12),(-.3,0),(.3,0),(.45,.12)],lambda n,c:'team' if abs(n[0])>.6 else 'armor2','x')
    for s in(1,-1): base.add(F.xf(rot('z',-s*14),(s*6.5,0,0)))
    # canards on the boom fronts
    base.both(plate([(7.6,12.4),(12,11.2),(14.8,9.6),(13.4,8.9),(7.6,8.2)],2.0,2.8,'team',.3))
    # ================= gatling balls under the wings and tail
    pyl=block(-.55,.55,.5,1.6,-1.0,1.0,'dark',.2)
    for i,(x,y,z) in enumerate(((17.8,-.8,0),(-17.8,-.8,0),(8.6,-.8,-19.2),(-8.6,-.8,-19.2))):
        base.add(pyl,[(x,0,z)])
        T=base.child('turretball%d'%(i+1),(x,y,z))
        for p in ball(1.4): T.add(p)
        G=T.child('gatlingspins%d'%(i+1),(0,0,0))
        for p in gatling(5.5,.8): G.add(p)
        G.child('gatlingfirepoint%d'%(i+1),(0,0,5.5))
    # ================= transport link and trail points
    base.child('link',(0,0,0))
    base.child('canardlf',(14.8,2.4,9.6)); base.child('canardrf',(-14.8,2.4,9.6))
    base.child('wingtiplf',(33.2,1.9,1.8)); base.child('wingtiprf',(-33.2,1.9,1.8))
    base.child('canardlr',(24.8,2.0,-21.4)); base.child('canardrr',(-24.8,2.0,-21.4))
    tree_scale(base,1/SC); airlift(base,SC)
    k=1/SC
    d=lambda kind,piece,c,n,up,w,h,mir=True,**q: D.append(dict(kind=kind,piece=piece,c=V(*c)*k,n=nrm(n),up=nrm(up),w=w*k,h=h*k,mir=mir,**q))
    d('vent','base',(0,4.21,-12.5),(0,1,0),(0,0,1),7,1.2,False)
    d('hazard','base',(0,3.41,-22.75),(0,1,0),(0,0,1),8,1.6,False)
    d('vent','base',(9.8,3.91,-2.5),(0,1,0),(0,0,1),1.6,5.5)
    return dict(root=base,decals=D,name='fedcondor',radius=27.,height=9.4,mid=(0,2.6,-3.),scale=SC,dirt_top=0,palette=FED)
