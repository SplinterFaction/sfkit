"""Fed Fusion Energy Generator: a nest grown into a bud. Four tall wing petals curve inwards round a purple plasma column, a turning ring at the mouth."""
from bldkit import *
SC=.6
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(4,68,55,26,45),6.,c=1.2,foot=1.8))
    base.add(lathe([(5.9,40),(8.6,40),(9.8,38)],['armor2','armor2'],n=32,caps=(False,True)))
    for a in(0,90,180,270):
        R=lambda p:base.add(p.xf(Y(a)))
        R(blade([(56,6),(60,22),(59.5,44),(53,70),(42,94),(33,108)],[23,27,27,23,16,10],[4.4,4,3.6,3.2,2.6,2],'team','armor2','armor',.9))   # main petal
        R(blade([(46.5,86),(38,104),(28,118),(19,129)],[15,13,8,1.5],[2.6,2.4,2,1.2],'armor','armor2','armor2',.7))          # beak tip over it
        R(blade([(62.6,12),(63,22),(62.4,44.5),(55.8,71),(48.6,85)],[1.6,1.8,1.8,1.6,1.2],[2.6,2.6,2.4,2.2,1.8],'armor2','armor2','armor2',.4)) # spine
        for s in(1,-1): R(blade([(51,6),(55,20),(54,38),(48,56)],[9,10,8,2.5],[2.8,2.6,2.2,1.4],'armor','armor2','armor2',.6).xf(Y(s*27)))  # side feathers
        R(block(-7,7,6,16,58,64,'armor2',1)); R(block(-5,5,9,13,63.6,64.6,'glowP',.3))
        R(block(-3,3,9.5,13.5,44,57,'armor2',.6))                                        # struts petal to core
        for p in pipe([(0,9.8,16),(0,11,30),(0,6,46),(0,3,52)],2.2,'metal',8,(False,False),'amber'): R(p.xf(Y(45)))
    for p in core(10.5,30,10,'glowP',12,'dark',8,.85): base.add(p)
    for p in core(9,40,82,'glowP',12,'dark',8,.85): base.add(p)
    base.add(lathe([(38,10),(42,17),(50,22),(60,24),(70,22),(78,17),(82,9)],['glowP']*6,n=16,caps=(False,False)))           # plasma bulb
    for p in around(4,blade([(14,40),(23,50),(25,60),(23,70),(14,80)],[2.4,3,3,3,2.4],2.4,'armor2','dark','armor',.5),45): base.add(p)   # cage ribs
    base.add(lathe([(9.6,15),(12,17),(16,17),(18,13)],['armor2','armor','armor2'],n=16,caps=(False,False)))
    base.add(lathe([(121,9.6),(123,14),(127,14),(129,11),(129,6.5)],['armor2','armor','armor2','dark'],n=16,caps=(False,False),smooth=False)); base.add(lathe([(128.8,6.5),(127,0)],['glowP'],n=16,caps=(False,False)))
    r=base.child('ring1',(0,100,0)); r.add(collar(11,20,-2,2,'armor2',20,.6,top='amber'))
    for p in around(4,blade([(19,.3),(30,.3)],[4,2],2,'team','dark','armor',.5),45): r.add(p)
    r2=base.child('ring2',(0,30,0)); r2.add(collar(13,20,-1.6,1.6,'armor2',20,.5,top='amber'))
    for p in around(4,blade([(19,.2),(30,.2)],[3.4,1.6],1.8,'armor','dark','armor2',.4)): r2.add(p)
    base.child('sfxpoint1',(0,134,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedfusionpowerplant',radius=87.,height=157.,mid=(0,60.,0),scale=SC,dirt_top=17,palette=FED)
