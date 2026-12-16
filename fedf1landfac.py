"""Fed walker factory (f1landfac): a great bird spreading its wings round the yard. A raptor head and chest rise at the
back; on each side a wing bone carries a tall inner row of covert feathers and a low outer fan of primaries, both
leaning out with team colour on top; engine houses in the rear corners; hooked beaks as gate posts at the open front;
chevrons on the floor point the way out (+z). Four telescoping nano arms pump in the gaps between the coverts.
The yard |x|<97, z -72..128 stays free at every height: room for the Juggernaut (182 wide, 154 long). Footprint 18 x 16."""
from bldkit import *
SC=1.15
PZ=22.                         # build pad, forward of the middle
ZB,ZF=-127.,127.                 # back, front edge
BP=[(106,-100),(111,-70),(114,-30),(115,14),(112,60),(108,108)]     # wing bone (plan) and its heights
BH=[27,25,23,20,17,14]
bx=lambda z:np.interp(z,[p[1] for p in BP],[p[0] for p in BP])
bh=lambda z:np.interp(z,[p[1] for p in BP],BH)
def topteam(part,top='team',under='armor'):
    """recolour a blade: broad faces looking up (or out to +x) team, the others sand"""
    for f in part.faces:
        if f.mat=='_b': f.mat=top if f.n[1]+.45*f.n[0]>0 else under
    return part
def feather(path,widths,t,ang,at,top='team',under='armor'):
    """blade along (r,y) path, pointed outward in plan at angle ang (deg from +x towards +z), root at 'at'"""
    b=blade(path,widths,t,'_b','_b','armor2',.5)
    return topteam(b.xf(Y(90-ang)),top,under).xf(t=at)
def ridge(P,W,H,top='team',side='armor2'):
    """long housing along plan points P [(x,z)], half widths W, heights H"""
    P=np.array(P,float); R=[]
    for i,(x,z) in enumerate(P):
        d=nrm(P[min(i+1,len(P)-1)]-P[max(i-1,0)]); s=np.array([d[1],-d[0]]); w,h=W[i],H[i]
        sec=[(-w,0),(w,0),(w,h*.55),(w*.55,h),(-w*.45,h),(-w,h*.7)]
        R.append([(x+s[0]*a,b,z+s[1]*a) for a,b in sec])
    return loft(R,lambda n,p:top if n[1]>.55 else(side if n[1]>-.5 else 'dark'))
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    # yard floor: slab, pad rings, side bands, chevrons to the front
    base.add(plate([(-98,-84),(98,-84),(98,ZF),(-98,ZF)],0,.7,'armor2',.3))
    base.add(lathe([(.65,58),(1.1,58),(1.3,57),(1.3,53.5),(.65,53)],['dark','amber','amber','dark'],n=48,caps=(False,False)).xf(t=(0,0,PZ)))
    base.add(lathe([(.6,24),(1.,24),(1.,0)],['armor2','armor'],n=24,caps=(False,False)).xf(t=(0,0,PZ)))
    for k in range(4): base.add(plate([(-3.4,31),(3.4,31),(5,47),(-5,47)],.6,1.2,'team',.3).xf(Y(45+90*k),(0,0,PZ)))
    for z,m in((86,'team'),(100,'team'),(114,'amber')):
        for s in(1,-1): base.add(plate([(s*2.5,z+12),(s*2.5,z+4),(s*70,z-15),(s*70,z-7)],.6,1.2,m,.3))
    for s in(1,-1):
        base.add(plate([(s*87,-80),(s*95,-80),(s*95,ZF-1),(s*87,ZF-1)],.6,1.2,'team',.3))
        for z in(-58,-22): base.add(plate([(s*56,z),(s*80,z),(s*80,z+5),(s*56,z+5)],.6,1.2,'amber',.3))
    base.add(plate([(-50,-82),(50,-82),(50,-70),(-50,-70)],.6,1.,'grille',.25))
    # chest and raptor head at the back, a third bigger than the body parts round them
    G=1.36
    def big(p,t=(0,0,0)): base.add(Part([Face(f.p*G+np.array(t,float),f.mat,f.cn,None if f.uvc is None else f.uvc*G,f.grp) for f in p.faces],p.ao,p.density))
    base.add(stack(ccw([(-52,ZB),(52,ZB),(64,-112),(60,-90),(30,-81),(-30,-81),(-60,-90),(-64,-112)]),[(0,0),(19,0),(32,5),(36,10)],
                   lambda n,p:'team' if n[1]>.6 else('armor' if n[2]>.3 else 'armor2'),'y'))
    for s in(1,-1): base.add(plate([(s*18,-92),(s*40,-95),(s*46,-112),(s*18,-115)],35.6,37,'armor',.4))
    HT=(0,0,-25.5)
    big(lathe([(26,13),(34,11.5),(44,10),(52,9.5)],['armor','team','armor'],n=12,caps=(False,False)).xf(t=(0,0,-63)),HT)
    for y in(33,41): big(lathe([(y,11.6-(y-33)*.18),(y+1.4,11.4-(y-33)*.18)],['amber'],n=12,caps=(False,False)).xf(t=(0,0,-63)),HT)
    def hs(z,w,y0,y1):
        h=y1-y0; return [(-w,y0+h*.3,z),(-w*.6,y0,z),(w*.6,y0,z),(w,y0+h*.3,z),(w,y0+h*.65,z),(w*.55,y1,z),(-w*.55,y1,z),(-w,y0+h*.65,z)]
    big(loft([hs(-74.5,7,52,62),hs(-71,10.5,48,68),hs(-63,11.5,47,71),hs(-55,10,49,69),hs(-49,7,51,64),hs(-45,4.6,51,60),hs(-42.2,2.6,48,55),hs(-40.6,.9,45.5,48)],
              lambda n,p:'amber' if p[2]>-48.5 else('team' if n[1]>.55 else('armor' if n[1]>-.4 else 'armor2'))),HT)
    for s in(1,-1):
        e=block(9.6,10.9,59,62.5,-58,-53,'glow',.25,'x'); big(e if s>0 else e.mirror(),HT)
    for a in(16,0,-16): big(feather([(0,0),(3,2.5),(6,4.5)],[2.6,2.2,.5],[1.6,1.2,.8],0,(0,0,0)).xf(Y(90+a)).xf(t=(0,64,-69)),HT)
    for s in(1,-1):
        M=(lambda p:base.add(p)) if s>0 else (lambda p:base.add(p.mirror()))
        # wing bone: machinery housing with vents
        M(ridge(BP,[8,9,9.5,9.5,8.5,7],BH))
        M(ridge([(58,-108),(84,-109),(104,-104)],[11,9,8],[25,23,20]))                       # shoulder: joins chest and wing
        for x,H in((68,62),(86,70)): M(feather([(0,20),(2,20+(H-20)*.35),(5.5,20+(H-20)*.7),(10,H)],[7.6,8.2,7,.9],[3.6,3.2,2.5,1.3],-90,(x,0,-109)))
        for z in(-52,-14,28,70): M(block(bx(z)+6,bx(z)+10,2,9,z-6.5,z+6.5,'grille',.5,'x'))
        # outer primaries: low fan rising outward, tips serrate the outline
        for z0,ang in((-74,-46),(-54,-34),(-34,-22),(-13,-10),(9,2),(31,13),(53,24),(75,36)):
            rx=bx(z0)+5; L=min(38,(143.5-rx)/np.cos(np.radians(ang)),(126-abs(z0))/max(abs(np.sin(np.radians(ang))),.01))
            M(feather([(0,bh(z0)*.5),(L*.35,17.5),(L*.7,24),(L,29)],[6.6,7.6,6.3,1.1],[3.,2.6,2.,1.1],ang,(rx,0,z0)))
        # inner coverts: tall, leaning out over the bone
        for z0,H in((-84,92),(-57,87),(-30,81),(-3,74),(24,67),(51,60),(78,53)):
            yb=bh(z0)-2
            M(feather([(0,yb),(1.6,yb+(H-yb)*.35),(5.5,yb+(H-yb)*.7),(11,H)],[8.8,9.4,8,1.],[3.8,3.3,2.6,1.4],0,(bx(z0)-5,0,z0)))
        # engine house in the rear corner, exhaust stacks
        M(stack(ccw([(96,ZB),(133,ZB),(143,-117),(143,-100),(131,-90),(112,-90),(102,-104)]),[(0,0),(10,0),(14,2.5)],lambda n,p:'team' if n[1]>.6 else 'armor2','y'))
        M(block(141.5,143.6,2.5,9,-115,-102,'heat',.4,'z'))
        for x,z in((135,-119),(117,-121)):
            for p in pipe([(x,12,z),(x,36,z),(x+1,40,z)],2.3,'metal',8,(False,True),'amber'): M(p)
            M(lathe([(39.6,2.6),(41,2.6)],['heat'],n=8).xf(t=(x+.5,0,z)))
        # beak gate posts at the front
        bk=blade([(101,1),(104,30),(108,55),(114,71),(121.5,75.5),(126,67)],[5.6,5.8,5.6,4.6,3,.7],[16,13,10,7.5,5,1.8],'team','armor','armor2',.6)
        for f in bk.faces:
            c=f.p.mean(0)
            if c[1]>64 and c[2]>115: f.mat='amber'
        M(bk.xf(t=(106,0,0)))
        M(block(98.5,114,0,15,100,ZF,lambda n,p:'armor' if n[1]>.5 else 'armor2',1.))
        M(block(99.6,100.4,54,58,108,116,'glow',.2))
    # nano arms: sleeve on the bone, telescoping shaft, boom reaching to the yard edge
    k=1
    for z in(-43.5,10.5,64.5):
        for s in(1,-1):
            yb=bh(z); xb=bx(z)-2
            sl=block(-3.3,3.3,-3,18,-3,3,lambda n,p:'armor2' if n[1]<.5 else 'amber',.6,'y')
            base.add((sl if s>0 else sl.mirror()).xf(t=(s*xb,yb,z)))
            a=base.child('arm%d'%k,(s*xb,yb,z))
            arm=[block(-2.1,2.1,10,48,-2.1,2.1,'metal',.5,'y'),
                 block(-xb+101,3.6,44,53,-3.6,3.6,lambda n,p:'team' if n[1]>.5 else 'armor',.8,'x'),
                 lathe([(-xb+101,2.4),(-xb+100.2,1.9)],['glow'],'x',8,(False,True)).xf(t=(0,48.5,0))]
            for p in arm: a.add(p if s>0 else p.mirror())
            a.child('nanopoint%d'%k,(s*(-xb+99.8),48.5,0)); k+=1
    base.child('pad',(0,0,PZ))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='f1landfac',radius=215.,height=75.,mid=(0,-140.,0),scale=SC,dirt_top=11,palette=FED)
