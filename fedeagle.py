"""Eagle, Federation tier 3 heavy gunship transport: a war eagle with its wings spread wide.
An open octagonal cradle ring sits in the middle round `link` (the largest units hang inside it, eight claws grip them);
a broad-browed hooked head in front, a fan tail behind. Gull-kinked wings with an alula spike at the wrist, five slotted primaries,
long trailing secondaries, a big engine at each wrist and two more trailing behind the inner wing.
Two rocket-pod balls sit on the ring's flanks. Built in elmos, scaled by 1/SC at the end.
Build: AIRLIFT=1 python3 -W ignore make.py fedeagle 2048 && python3 fedairfix.py fedeagle 0   (restores the root height and the duplicate piece name canardlr)"""
from fedairkit import *
SC=.8

def rocketball(r):
    out=ball(r)
    out.append(lathe([(r*.55,r*.92),(r*.85,r*.92),(r*.85,0)],['armor2','armor'],'z',8,(False,False)))     # launcher face
    tube=lathe([(r*.3,.78),(r*1.45,.78),(r*1.45,.55),(r*1.25,.45)],['armor2','metal','glowO'],'z',8,(False,True))
    for x in(-1.65,0,1.65):
        for y in(-.85,.85): out.append(tube.xf(t=(x,y,0)))
    out.append(block(-2.6,2.6,-1.9,1.9,r*.75,r*1.3,lambda n,c:'team' if n[1]>.5 else 'armor2',.3))   # clamp band round the tubes
    return out

def build():
    base=Piece('base',(0,0,0)); D=[]
    sec=lambda z,*h:[(x,y,z) for x,y in h]+[(-x,y,z) for x,y in h[::-1]]
    def hm(n,c):
        if n[1]<-.45: return 'armor2'
        if n[1]>.7: return 'team'
        if n[1]>.25: return 'armor'
        return 'armor2'
    # ================= cradle ring round link, open from above
    RO,RI=14.6,8.6
    base.add(lathe([(.8,RI+.6),(.8,RO-.8),(1.6,RO),(3.8,RO),(4.6,RO-.8),(4.6,RI+.6),(3.8,RI),(1.6,RI),(.8,RI+.6)],
                   ['dark','armor2','armor2','armor2','armor','metal','metal','metal'],'y',8,(False,False),phase=0,smooth=False))
    claw=[lathe([(-.8,.9),(.8,.9)],['amber'],'z',8,(True,True)),
          beam((0,0,0),(-1.0,-3.0,0),1.4,1.4,'metal',up=(0,0,1)),
          beam((-1.0,-3.0,0),(-2.8,-3.8,0),1.3,1.3,'armor2',up=(0,0,1),taper=.55)]
    for k in range(8):
        a=np.radians(22.5+45*k)
        for p in claw: base.add(p.xf(rot('y',np.degrees(a)-90),(np.sin(a)*(RI-.2),1.6,np.cos(a)*(RI-.2))))
    # ================= head: heavy brow, hooked beak, on a short neck
    base.add(loft([sec(11,(5.6,.9),(6.4,3.4),(4.6,5.0)),
                   sec(16,(6.2,.6),(7.0,4.2),(5.2,7.2)),
                   sec(22,(5.8,.8),(6.6,4.6),(4.6,9.2)),
                   sec(27,(3.8,1.4),(4.4,4.6),(3.0,7.6)),
                   sec(30.5,(1.8,1.6),(2.4,4.4),(1.4,6.2)),
                   sec(33.2,(.4,1.4),(.5,3.6),(.3,4.4))],hm))
    base.add(beam((0,4.0,32.6),(0,1.0,34.2),.9,1.0,'armor2',taper=.35))                          # hook
    tri=lambda z,xc,yc,k:[(xc-1.9*k,yc-.05,z),(xc+.7*k,yc-1.0*k,z),(xc-.2*k,yc+.95*k,z)]
    br=loft([tri(16.6,5.1,7.4,.5),tri(19.5,4.9,8.4,1.),tri(23.5,4.3,9.0,1.05),tri(26.8,3.2,7.9,.75),tri(28.4,2.5,7.0,.3)],
            lambda n,c:'armor2' if n[1]<.5 else 'armor')
    base.both(br)                                                                                     # brow ridges lying on the head
    base.both(block(3.4,5.6,5.9,6.9,23,26.4,'glowO',.15,'x'))                                     # eyes under the brow
    base.add(slabon([(-2.4,9.2,22.2),(2.4,9.2,22.2),(3.6,7.4,16.4),(-3.6,7.4,16.4)],.45,.2,'armor','armor2'))
    # ================= tail spine and fan tail
    base.add(loft([sec(-12.6,(4.6,1.2),(5.2,3.4),(3.6,4.6)),sec(-20,(4.2,1.4),(4.8,3.4),(3.2,4.4)),sec(-25,(3,1.8),(3.4,3.2),(2.2,3.8))],hm))
    for a in(-44,-22,0,22,44):
        r=np.radians(a); base.add(feather((np.sin(r)*1.5,-21.5),(np.sin(r)*13.0,-21.5-np.cos(r)*12.5),3.4,3.6,2.2-abs(a)*.006,.9,'team' if a==0 else 'armor'))
    # ================= wings
    inner=[(9.6,2.6),(12.5,4.5),(22,9),(33,16),(37,18.5),(41,16),(48,10.5),(52.5,7.5),(52.5,-6.4),(50,-10.6),(48.4,-11.4),(46.4,-14.6),(42.6,-13.0),(40.6,-16.2),(36.4,-14.6),(28,-16.6),(20,-17.6),(12.5,-15),(9.6,-11.2)]
    base.both(plate(inner,1.9,3.9,'armor',.5,bot='armor2'))
    base.both(underplate([(16,6),(44,8),(44,-9),(16,-13)],1.9,.35))
    base.both(stack(ccw([(12.4,-3.6),(17.0,-3.2),(17.2,-12.6),(13.0,-14.6),(10.8,-12)]),[(1.4,.4),(2.0,0),(4.4,0),(5.0,.6)],lambda n,c:'armor' if n[1]>.5 else 'armor2','y'))   # root shoulder on the ring
    def fp(q,m='team',y=3.9): base.both(slabon([(x,y,z) for x,z in q],.4,.22,m,'armor2'))
    fp([(16,6.8),(22,9.8),(31,14.6),(31,-13.6),(16,-13.4)])
    for j,(x,z0) in enumerate(((35.5,14.5),(39.5,13.4),(43.5,10.2),(47.5,7.2))):                     # coverts, two stepped rows
        base.both(feather((x,z0),(x+.9,z0-11),3.8,3.6,4.25,.6,'armor2'))
        base.both(feather((x+.4,z0-9),(x+1.4,z0-19.5),3.8,3.6,3.95,.5,'armor'))
    for i,(b,t) in enumerate((((50,5.6),(64,9.6)),((51,2.2),(65.4,2.0)),((51,-1.6),(64,-4.8)),((50.5,-5),(61,-11)),((48.6,-8.4),(56.2,-16.4)))):
        base.both(feather(b,t,3.6,3.2,2.1-.22*i,1.0,'team' if i%2==0 else 'armor'))
    for b,t in(((47,-10),(48.8,-24.2)),((42,-12),(44.6,-31.0)),((37,-12.4),(38.8,-27.2))):              # long trailing secondaries
        base.both(feather(b,t,3.6,3.4,1.5,.9,'armor'))
    base.both(feather((34.4,15.6),(38.4,22.4),2.6,2.0,2.4,.9,'team'))                                    # alula spike at the wrist
    # engines: wrist pods and two trailing heavy engines
    E1=(49.9,3.2,-7.9); E3=(30.7,3.2,-32.2)
    base.both(nacelle(17.5,3.1).xf(t=(E1[0],E1[1],E1[2]+.3)))
    base.both(nacelle(20.5,3.5).xf(t=(E3[0],E3[1],E3[2]+.3)))
    base.both(block(29.9,31.5,6.2,7.4,-22,-13.4,'armor2',.35))                                       # pylon spine on the rear pod
    base.child('engine1',E1); base.child('engine2',(-E1[0],E1[1],E1[2]))
    base.child('engine3',E3); base.child('engine4',(-E3[0],E3[1],E3[2]))
    # ================= rocket balls on the ring flanks, in amber sockets
    for i,s in enumerate((1,-1)):
        base.add(lathe([(3.4,4.4),(4.8,4.4),(4.8,3.0)],['amber','dark'],'y',14,(False,False)).xf(t=(s*12.7,0,1.6)))
        T=base.child('turretball%d'%(i+1),(s*12.7,3.2,1.6))
        for p in rocketball(3.6): T.add(p)
    base.child('link',(0,0,0))
    base.child('canardlf',(38.4,2.9,22.4)); base.child('canardrf',(-38.4,2.9,22.4))
    base.child('wingtiplf',(65.4,2.2,2.0)); base.child('wingtiprf',(-65.4,2.2,2.0))
    base.child('canardlr',(44.6,1.9,-31.0)); base.child('canardlx',(-44.6,1.9,-31.0))   # renamed to canardlr in the s3o after export (make.py keys pieces by name)
    # put the children in the original order
    order=['link','engine1','engine2','engine3','engine4','turretball1','turretball2','canardlf','wingtiplf','canardlr','canardrf','wingtiprf','canardlx']
    ch=base.children[:]; base.children=[]
    for nm in order:
        c=[x for x in ch if x.name==nm][0]; ch.remove(c); base.children.append(c)
    tree_scale(base,1/SC); airlift(base,SC)
    return dict(root=base,decals=D,name='fedeagle',radius=63.6,height=10.0,mid=(0,0,0),scale=SC,dirt_top=0,palette=FED)

if __name__=='__main__':
    p='build/fedeagle/fedeagle.s3o'; d=open(p,'rb').read()
    assert d.count(b'canardlx\0')==1; open(p,'wb').write(d.replace(b'canardlx\0',b'canardlr\0')); print('canardlx -> canardlr')
