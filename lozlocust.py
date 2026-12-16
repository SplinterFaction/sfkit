"""Locust, Loz Alliance tier 3 heavy bomber. Tree as the original lozlocust.s3o.
A huge grasshopper: a blunt head with big eyes, a saddle-shield thorax, a long banded abdomen; forward-raked forewings,
a broad fan of hindwings, and two giant jumping legs folded back, each ending in a jet at the foot.
Six lightning emitters (violet coils with a prong) at chin, waist top and bottom, both hindwing tips and the tail."""
from lzair import *
K=.8
TREE=[('base',None,(0,0,0)),('bombbay','base',(0,0,0)),
      ('chinfirepoint','base',(0,4.3,55.0)),('topfirepoint','base',(0,9.6,12.5)),('bottomfirepoint','base',(0,0,12.5)),
      ('leftfirepoint','base',(50.0,4.4,-17.0)),('rightfirepoint','base',(-50.0,4.4,-17.0)),('rearfirepoint','base',(0,4.2,-24.0)),
      ('engine1','base',(39.2,4.4,-55.2)),('engine2','base',(-39.2,4.4,-55.2)),
      ('wingtiplf','base',(36.0,4.0,39.0)),('wingtiprl','wingtiplf',(50.0,4.0,-17.0)),
      ('wingtiprf','base',(-36.0,4.0,39.0)),('wingtiprr','wingtiprf',(-50.0,4.0,-16.0))]
EYE=['armor2','team','team','glow','glow']
DIRS={'+z':np.eye(3),'-z':rot('y',180),'+x':rot('y',90),'-x':rot('y',-90),'+y':rot('x',-90),'-y':rot('x',90)}
def coil(A,tip,d,L=7.,r=1.6):
    """lightning emitter: armoured socket, three violet coil rings, a forked prong ending at tip"""
    a=[(-L,r*1.5),(-L*.82,r*1.5),(-L*.82,r*.8)]
    for k in range(3):
        z0=-L*.78+k*L*.17; a+=[(z0,r*.8),(z0,r*1.25),(z0+L*.09,r*1.25),(z0+L*.09,r*.8)]
    a+=[(-L*.25,r*.8),(-L*.25,r*.5),(-.0,r*.12)]
    m=['armor2','armor2']+['metal','glowP','glowP','glowP']*3+['metal','metal','glowP']
    p=A.lathe(a,m,'z',10,(True,False))
    for s in(1,-1): p=p+A.beam((s*r*.5,0,-L*.3),(s*r*1.3,0,.0),.35*r,.35*r,'glowP',taper=.4)
    return p.xf(DIRS[d],A.e(*tip))
def build():
    A=Air(K,TREE); b='base'
    # ---------------- head: blunt, big compound eyes, mandible plates
    A.add(b,A.body([(50.8,5.0,2.4,8.6),(48.8,9.4,1.8,12.6),(45.0,11.0,1.6,15.0),(41.0,10.0,2.2,14.6)],SIDE))
    A.add(b,A.eye((8.4,10.2,45.6),5.4,mat=EYE,n=12,sq=.9,yaw=25,pitch=15),both=True)
    A.add(b,A.beam((4.2,3.4,47.6),(6.6,2.8,53.4),3.0,2.4,'armor2',taper=.5),both=True)
    A.add(b,A.beam((3.0,14.0,46.0),(7.0,17.0,53.0),.9,.9,'armor2')+A.beam((7.0,17.0,53.0),(12.0,15.0,59.0),.8,.8,'armor2',taper=.5),both=True)
    # ---------------- thorax: saddle shield (pronotum) in team colour, violet conduits down its flanks, a spine of coils
    A.add(b,A.body([(42.4,10.6,1.8,15.4,.5),(38.6,14.0,1.0,18.4,.5),(20.4,14.4,1.0,18.6,.5),(15.4,11.6,1.8,15.6,.5)],TOP))
    A.add(b,A.slab([(-4.0,18.5,37),(4.0,18.5,37),(4.0,18.6,21),(-4.0,18.6,21)],.8,.4,'armor2','armor2'))
    A.add(b,A.blk(14.2,15.0,7.0,8.6,21,37,'glowP',.3),both=True)
    for z in(34.5,29,23.5): A.add(b,coil(A,(0,23.6,z),'+y',4.6,1.3))
    # waist: a glowing violet reactor ring between thorax and abdomen, prongs up and down
    A.add(b,A.lathe([(15.6,4.6),(9.4,4.6)],['dark'],'z',12,(False,False),at=(0,6.4,0)))
    for z in(14.2,12.5,10.8): A.add(b,A.lathe([(z-.55,5.6),(z+.55,5.6)],['glowP'],'z',12,(True,True),at=(0,6.4,0)))
    # ---------------- abdomen: long, segmented, team bands, tapering to the tail emitter
    S=[(10.0,10.0,2.4,15.0),(4.0,13.0,1.2,17.0),(-4.0,13.4,1.0,17.2),(-12.0,12.0,1.4,16.0),(-18.0,8.6,2.4,13.0),(-22.4,4.6,3.0,8.6)]
    for k,((z0,w0,b0,t0),(z1,w1,b1,t1)) in enumerate(zip(S,S[1:])):
        A.add(b,A.body([(z0-.1,w0*.9,b0+.4,t0-.4),(z0-.9,w0,b0,t0),(z1+.9,w1*1.02,b1,t1),(z1+.05,w1*.9,b1+.4,t1-.4)],
                       (lambda n,c:'dark' if n[1]<-.4 else 'team') if k%2==0 else SIDE))
    for x in(5.0,-5.0): A.add(b,coil(A,(x,20.6,-12.6),'+y',4.6,1.3))
    # bomb bay doors under the abdomen
    A.add(b,A.blk(-6.6,6.6,.7,1.4,-14,6,'dark',.3))
    A.add(b,A.blk(.4,6.2,.4,.8,-13.4,5.4,'armor2',.12),both=True)
    A.add(b,A.blk(6.4,7.0,.3,1.0,-14.4,6.4,'amber',.15)+A.blk(-7.0,-6.4,.3,1.0,-14.4,6.4,'amber',.15))
    # ---------------- forewings: long heavy blades raked forward to the front tips
    A.add(b,A.wing([(13.4,37,16,12.6,2.0),(22,38.4,24,9.0,1.5)],TOP,(True,False))+
          A.wing([(22,38.4,24,9.0,1.5),(31,39.6,32,6.0,1.0),(36.8,40.0,37.4,4.0,.5)],SIDE,(False,True)),both=True)
    A.add(b,A.beam((13.6,13.4,34),(34,4.8,39.4),1.8,1.1,'armor2'),both=True)
    A.add(b,A.beam((13.6,13.0,22),(29,7.2,32),1.2,.8,'armor2'),both=True)
    # hindwings: a broad fan out to the rear tips, ribbed
    A.add(b,A.wing([(12.8,12,-12,11.0,2.0),(25,6,-18,8.0,1.5),(38,-5,-19.6,5.8,1.0),(45,-11.6,-19.0,4.6,.7)],SIDE,(True,True)),both=True)
    for zr,zt in((10,-3.6),(2,-9.4),(-6,-14)):
        A.add(b,A.beam((13,12.0,zr),(43.4,5.4,zt),1.2,.8,'armor2'),both=True)
    A.add(b,A.lathe([(42.4,3.0),(46.2,3.0),(47.2,2.0)],['armor2','armor2'],'x',12,(False,True),at=(0,4.4,-17.0)),both=True)
    # ---------------- jumping legs: thick femur up to a high knee, tibia down and back to the foot jet
    hip,knee,ank=(13.0,6.0,3.0),(28,21.0,-15),(38.6,8.0,-40)
    leg=lambda n,c:'dark' if n[1]<-.4 else('team' if n[1]>.55 else 'armor')
    A.add(b,A.lathe([(11,0),(11,5.4),(16.4,5.4),(16.4,0)],['dark','metal','armor2'],'x',12,(False,False),at=(0,6,3)),both=True)
    A.add(b,A.beam(hip,(20.4,15.4,-5),6.6,8.6,leg)+A.beam((20.4,15.4,-5),knee,6.6,8.6,leg,taper=.6),both=True)
    A.add(b,A.lathe([(-3.0,3.2),(3.0,3.2)],['amber'],'x',12,at=knee),both=True)
    A.add(b,A.beam(knee,ank,4.4,4.6,SIDE,taper=.8),both=True)
    for f in(.25,.45,.65):
        p=np.array(knee)+(np.array(ank)-knee)*f
        A.add(b,A.beam(p+(0,1.6,0),p+(2.0,5.6,-3.4),1.4,1.4,'dark',taper=.2),both=True)          # tibia spines
    A.add(b,A.nozzle((39.2,4.4,-55.1),4.4,17.0)+A.beam(ank,(39.2,7.6,-44),3.8,4.0,'armor2'),both=True)
    # ---------------- lightning emitters at the six firepoints
    A.add(b,coil(A,(0,4.3,55.0),'+z',7.6,2.3))
    A.add(b,coil(A,(0,9.6,12.5),'+y',3.4,1.4))
    A.add(b,coil(A,(0,0,12.5),'-y',3.0,1.4))
    A.add(b,coil(A,(50.0,4.4,-17.0),'+x',6.0,2.0),both=True)
    A.add(b,coil(A,(0,4.2,-24.0),'-z',6.0,2.0))
    A.decal('text',b,(-6.4,18.5,30),(0,1,0),(0,0,1),3.6,3.0,False,text='73')
    return A.out('lozlocust',70.,24.,(0,5,0))
