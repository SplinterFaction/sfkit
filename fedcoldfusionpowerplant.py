"""Fed Cold Fusion Energy Generator: a nest grown into a whirl. Six wing shells set in a spiral round a frozen green pool and a tall cryo column, a big ring turning between them."""
from bldkit import *
SC=.9
GLOW={'glowG':((.2,1,.62),.2,.12,1)}
def skew(p,a,z):
    """turn a part modelled towards +z about the vertical line through (0,0,z)"""
    return p.xf(t=(0,0,-z)).xf(Y(a),(0,0,z))
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(6,121,104,21,30),8.,c=1.6,foot=2.4))
    base.add(lathe([(7.9,82),(11.5,82),(13,80)],['armor2','armor2'],n=48,caps=(False,True)))
    for a in range(0,360,60):
        R=lambda p:base.add(p.xf(Y(a)))
        R(skew(blade([(104,8),(110,28),(108,50),(98,72),(84,90),(70,102)],[30,35,34,27,18,6],[6,5.6,5,4.2,3.4,2],'team','armor2','armor',1.3),24,100))   # spiral shell
        R(tank(11,42,8,'armor','amber',16,'team','glowC').xf(t=(np.sin(np.radians(-31))*90,0,np.cos(np.radians(-31))*90)))   # cryo tank
        R(block(-4,4,10,16,66,80,'armor2',.8).xf(Y(-31)))
        R(block(-9,9,10,22,108,118,'armor2',1.4)); R(block(-6.5,6.5,13.5,18.5,117.4,118.6,'glowC',.4))
        R(block(-5,5,12,17,70,98,'armor2',1))                                                                                                       # walkway to the shell foot
        for p in pipe([(0,13,62),(0,22,72),(0,14,84),(0,9,96)],3,'metal',8,(False,False),'amber'): R(p.xf(Y(30)))
    # frozen pool
    base.add(lathe([(12.9,66),(22,66),(23.5,64),(23.5,62),(19,62),(19,40),(23.5,40),(23.5,38),(12.9,36)],['armor2','armor','armor2','dark','glowG','dark','armor2','armor'],n=36,caps=(False,False),smooth=False))
    for p in around(6,block(-3.4,3.4,18,25,34,66,lambda n,q:'team' if n[1]>.7 else 'armor2',1),0): base.add(p)
    # reactor
    base.add(lathe([(12.9,38),(20,36),(28,28),(40,24),(42,22)],['armor2','armor','team','armor2'],n=24,caps=(False,False)))
    for p in core(15,46,40,'glowG',16,'dark',8,.8): base.add(p)
    for p in around(4,blade([(22,40),(26,58),(22,80),(18,88)],[4,4.4,4,3],3,'armor','dark','armor2',.6),45): base.add(p)
    base.add(lathe([(86,13),(88,21),(94,21),(96,16),(96,10)],['armor2','armor','armor2','dark'],n=24,caps=(False,False),smooth=False))
    base.add(lathe([(95.8,10),(100,11),(104,8),(106,0)],['glowG']*3,n=16,caps=(False,False)))
    r=base.child('ring1',(0,64,0)); r.add(collar(34,46,-2.6,2.6,'armor2',36,.8,top='amber'))
    for p in around(3,blade([(45,.4),(66,.4)],[6,3],3,'team','dark','armor',.6)): r.add(p)
    for p in around(3,block(-2.4,2.4,-2.2,2.2,52,62,'glowC',.5)): r.add(p)
    base.child('sfxpoint1',(0,104,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedcoldfusionpowerplant',radius=138.,height=128.,mid=(0,44.,0),scale=SC,dirt_top=11,palette={**FED,**GLOW})
