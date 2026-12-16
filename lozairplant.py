"""Loz air plant: a floating hive raft. Hex flight deck with chevrons to the front, a domed thorax behind it,
two carapace wings carrying four nano arms, four down-firing jets underneath. Everything relative to base at y 65."""
from loz_fac_kit import *
SC=.6
def build():
    base=Piece('base',(0,65,0)); D=[]
    DK=11.4
    deck=ngon(6,40,0)
    base.add(belly(deck,-9,6,10,'armor'))
    base.add(stack(ccw(deck),[(6,0),(DK-.8,0),(DK,.8)],lambda n,c:'armor2' if n[1]>.5 else 'armor','y',(False,True)))
    base.add(collar(17,20,DK-.3,DK+.3,'amber',6,.15,phase=0))
    for z in(19,29): base.add(plate([(0,z+7),(14,z-3),(14,z-8),(0,z+2),(-14,z-8),(-14,z-3)],DK-.3,DK+.35,'glow',.15))
    base.both(plate([(30.5,-14),(32.5,-14),(32.5,14),(30.5,14)],DK-.3,DK+.35,'glow',.15))
    # wings either side
    wing=[(38,-36),(38,40),(48,48),(64,40),(70,20),(70,-24),(62,-40),(48,-46)]
    base.both(belly(wing,-6,2,6))
    base.both(carapace(wing,16,sl=6,y0=2,foot=0))
    man=[(39,36),(66,38),(67,50),(60,62),(48,72),(40,73),(45,64),(50,54),(48,44)]
    base.both(belly(man,-4,2,4))
    base.both(stack(ccw(man),[(2,0),(13,0),(16,1.6)],lambda n,c:'team' if n[1]>.5 else('dark' if n[1]<-.3 else 'armor'),'y',(False,True)))
    for z in(-24,26): base.both(block(64,70,5,13,z-6,z+6,'armor2',1.).xf(t=(2,0,0)))
    base.both(block(52,60,17,18.6,-8,10,'glowB',.5))
    # thorax behind the deck
    th=[(-26,-36),(26,-36),(38,-50),(26,-68),(-26,-68),(-38,-50)]
    base.add(belly(th,-8,4,8))
    base.add(carapace(th,24,sl=8,y0=4,foot=0))
    base.add(dome(15,12,6,27.5,('team','team','armor'),3,'amber',0).xf(t=(0,0,-52)))
    base.add(stack(hexa(5,False),[(39,0),(40.5,0),(41.4,.8)],'glowB',caps=(False,True)).xf(t=(0,0,-52)))
    base.add(block(-16,16,8,22,-38,-34.5,'armor2',1.2)); base.add(block(-12,12,10,20,-35.6,-33.8,'glow',.8))
    # four hover jets
    jet=lathe([(-3,6.6),(3,8.2),(6.5,7.4),(8.5,4.5),(9,0)],['armor2','armor','team','armor'],n=6,caps=(True,True),phase=0,smooth=False)
    noz=lathe([(-13.6,6.8),(-11,7.4),(-3,6.6)],['metal','armor2'],n=12,caps=(False,False))
    glow=lathe([(-13,5.6),(-12.4,5.8)],['heat'],n=12,caps=(True,False))
    for k,(x,z) in enumerate([(32,32),(-32,32),(32,-32),(-32,-32)]):
        for p in(jet,noz,glow): base.add(p,[(x,0,z)])
        base.add(block(-1.8,1.8,-8,0,-9,9,'armor2',.6),[(x,0,z)])
        base.child('engine%d'%(k+1),(x,-15,z))
    # nano arms on the wings
    arm,tip=nanoarm(24,14,2.6)
    k=0
    for z in(24,-22):
        for s in(1,-1):
            k+=1; A=base.child('arm%d'%k,(56*s,18,z))
            for p in arm: A.add(p if s>0 else p.mirror())
            A.child('nanopoint%d'%k,(tip[0]*s,tip[1],tip[2]))
    base.child('pad',(0,DK,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozairplant',radius=74.9,height=107.,mid=(0,65.,0),scale=SC,dirt_top=0)
