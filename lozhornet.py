"""Hornet, Loz Alliance tier 2 strike fighter. Tree as the original lozhornet.s3o.
All blades: a pointed head with two long mandible prongs, thin swept forewings to the trail tips, broad hindwings with a jet pod
at the tip and one mid-span, a long abdomen with two more jets beside the stinger: six engines in all.
Missile ball launchers on the thorax, orange-tipped above, red-tipped below."""
from lzair import *
K=.5
TREE=[('base',None,(0,0,0)),
      ('engine1','base',(24.6,1.7,-9.3)),('engine2','base',(-24.6,1.7,-9.3)),('engine3','base',(14.7,1.8,-11.3)),('engine4','base',(-14.7,1.8,-11.3)),
      ('engine5','base',(8.3,3.5,-23.2)),('engine6','base',(-8.3,3.5,-23.2)),
      ('turretball2','base',(0,-1.4,5.1)),('railgunbarrel2','turretball2',(0,-1.4,5.1)),('railgunfirepoint2','railgunbarrel2',(0,-1.4,10.2)),
      ('turretball1','base',(0,8.4,5.1)),('railgunbarrel1','turretball1',(0,8.4,5.1)),('railgunfirepoint1','railgunbarrel1',(0,8.4,10.2)),
      ('wingtipl','base',(28.0,3.0,7.0)),('wingtipr','base',(-28.0,3.0,7.0))]
def pod(A,piece,c,glow):
    """missile box on a ball turret: four tubes with glowing warheads, facing +z"""
    x,y,z=c
    p=A.blk(-1.9,1.9,y-1.25,y+1.25,z-.6,z+4.3,lambda n,c:'team' if n[1]>.6 else('dark' if n[1]<-.6 else 'armor2'),.3)
    for dx in(-.9,.9):
        for dy in(-.55,.55):
            p=p+A.lathe([(z+4.25,.4),(z+4.55,.36),(z+4.55,0)],['dark',glow],'z',6,(False,False),at=(x+dx,y+dy,0),smooth=False)
    A.add(piece,p)
def build():
    A=Air(K,TREE); b='base'
    # ---------------- head: pointed wedge, eyes on the cheeks, two long prongs
    A.add(b,A.body([(23.4,.6,3.4,4.4),(21.0,2.2,2.4,5.8),(17.6,3.6,1.8,6.8),(15.2,3.4,2.0,6.6)],SIDE))
    A.add(b,A.eye((2.4,5.0,18.6),2.0,mat=['armor2','team','team','glow','glow'],n=10,sq=.9,yaw=35,pitch=12),both=True)
    A.add(b,A.beam((2.6,3.0,19.0),(4.0,3.0,23.0),1.3,1.0,'armor2',taper=.6)+A.beam((4.0,3.0,23.0),(2.4,3.1,26.6),.8,.6,'dark',taper=.3),both=True)
    # ---------------- thorax: armoured, team back with a dorsal crest either side of the top launcher
    A.add(b,A.body([(15.6,3.6,1.4,6.8,.5),(13.2,5.6,.6,7.0,.5),(9.6,5.8,.6,6.7,.5),(1.4,5.8,.6,6.5,.5),(-1.6,4.0,1.4,6.2,.5)],TOP))
    A.add(b,A.blk(-1.6,1.6,-.1,.8,1.2,9.0,'dark',.25))                                                           # belly mount
    A.add(b,A.plate([(4.4,14.2),(5.0,14.2),(5.9,10.4),(5.9,.4),(4.9,.4)],6.0,7.4,'armor2'),both=True)              # crests
    # waist
    A.add(b,A.lathe([(-1.2,2.2),(-4.6,1.7)],['dark'],'z',10,(False,False),at=(0,4.2,0)))
    # ---------------- abdomen: long, chevron segments, stinger
    S=[(-4.0,3.8,1.8,7.0),(-8.8,5.2,1.4,7.4),(-13.4,5.0,1.6,7.0),(-17.8,4.0,2.2,6.4),(-21.4,2.6,2.8,5.8)]
    for k,((z0,w0,b0,t0),(z1,w1,b1,t1)) in enumerate(zip(S,S[1:])):
        A.add(b,A.body([(z0-.1,w0*.84,b0+.4,t0-.4),(z0-.7,w0,b0,t0),(z1+.8,w1*1.02,b1,t1),(z1+.05,w1*.84,b1+.3,t1-.4)],TOP if k%2==0 else SIDE))
    A.add(b,A.lathe([(-21.2,1.5),(-24.2,1.0),(-28.4,.12)],['armor2','dark'],'z',8,at=(0,4.3,0),smooth=False))
    # ---------------- forewings: thin, hard swept blades to the tips
    A.add(b,A.wing([(5.2,15.4,3.4,5.0,1.0),(12.5,13.4,4.4,4.2,.8)],TOP,(True,False))+
          A.wing([(12.5,13.4,4.4,4.2,.8),(20,10.6,5.4,3.5,.55),(26,8.4,6.1,3.1,.34),(28.7,7.4,6.6,3.0,.18)],SIDE,(False,True)),both=True)
    A.add(b,A.beam((5.6,5.55,14.6),(26.6,3.25,8.2),.9,.5,'armor2'),both=True)
    # hindwings: broad, notched behind, carrying two engine pods each
    A.add(b,A.wing([(5.2,1.4,-9.6,3.8,.9),(14.7,-2.4,-10.0,2.6,.7)],TOP,(True,False))+
          A.wing([(14.7,-2.4,-10.0,2.6,.7),(21.0,-4.8,-8.4,2.0,.5),(24.6,-6.0,-8.6,1.8,.4)],SIDE,(False,True)),both=True)
    A.add(b,A.beam((5.6,4.3,.8),(23.6,2.15,-5.6),.8,.45,'armor2'),both=True)
    # tip pods with a spike fin, mid pods, tail pods
    A.add(b,A.nozzle((24.6,1.7,-9.2),1.7,14.0),both=True)
    A.add(b,A.beam((24.6,3.0,-7.8),(24.6,6.0,-9.4),.45,2.4,'armor2',up=(1,0,0),taper=.4),both=True)
    A.add(b,A.nozzle((14.7,1.8,-11.2),1.5,8.0),both=True)
    A.add(b,A.nozzle((8.3,3.5,-23.1),1.6,9.0)+A.beam((7.6,3.8,-17.0),(4.0,4.4,-16.0),1.0,1.6,'armor2'),both=True)
    # ---------------- launchers
    A.add('turretball1',A.ball((0,8.4,5.1),2.2)); pod(A,'railgunbarrel1',(0,8.4,5.1),'glowO')
    A.add('turretball2',A.ball((0,-1.4,5.1),2.2)); pod(A,'railgunbarrel2',(0,-1.4,5.1),'glowR')
    A.decal('text',b,(0,6.9,11.8),(0,1,0),(0,0,1),3.2,2.4,False,text='27')
    return A.out('lozhornet',29.,10.6,(0,4.3,0))
