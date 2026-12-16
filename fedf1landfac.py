"""Fed walker factory (f1landfac): a great bird spreading its wings round the yard. A raptor head and chest rise at the
back; on each side a wing bone carries a tall inner row of covert feathers and a low outer fan of primaries, both
leaning out with team colour on top; engine houses in the rear corners; hooked beaks as gate posts at the open front;
chevrons on the floor point the way out (+z). Four telescoping nano arms pump in the gaps between the coverts.
The yard |x|<38, z>-40 stays free below 85."""
from bldkit import *
SC=.9
ZB,ZF=-80.,79.                 # back, front edge
BP=[(45,-60),(50,-42),(54,-18),(55,10),(53,38),(48,66)]     # wing bone (plan) and its heights
BH=[20,18,17,15,13,11]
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
    # yard floor: slab, pad ring, side bands, chevrons to the front
    base.add(plate([(-40,-44),(40,-44),(40,ZF),(-40,ZF)],0,.7,'armor2',.3))
    base.add(lathe([(.65,22.5),(1.,22.5),(1.15,22.),(1.15,20.2),(.65,19.8)],['dark','amber','amber','dark'],n=40,caps=(False,False)))
    base.add(lathe([(.6,9),(.95,9),(.95,0)],['armor2','armor'],n=20,caps=(False,False)))
    for z,m in((32,'team'),(46,'team'),(60,'team'),(73,'amber')):
        for s in(1,-1): base.add(plate([(s*1.6,z+11),(s*1.6,z+5.5),(s*30,z-8),(s*30,z-2.5)],.6,1.18,m,.25))
    for s in(1,-1): base.add(plate([(s*32,-42),(s*37.6,-42),(s*37.6,ZF-1),(s*32,ZF-1)],.6,1.1,'team',.3))
    base.add(plate([(-26,-42),(26,-42),(26,-34),(-26,-34)],.6,1.,'grille',.25))
    # chest and raptor head at the back
    base.add(stack(ccw([(-30,ZB),(30,ZB),(38,-66),(34,-46),(14,-41),(-14,-41),(-34,-46),(-38,-66)]),[(0,0),(14,0),(24,4),(27,7.5)],
                   lambda n,p:'team' if n[1]>.6 else('armor' if n[2]>.3 else 'armor2'),'y'))
    for s in(1,-1): base.add(plate([(s*9,-43),(s*22,-46),(s*26,-60),(s*9,-62)],26.6,27.6,'armor',.3))
    base.add(lathe([(26,13),(34,11.5),(44,10),(52,9.5)],['armor','team','armor'],n=12,caps=(False,False)).xf(t=(0,0,-63)))
    for y in(33,41): base.add(lathe([(y,11.6-(y-33)*.18),(y+1.4,11.4-(y-33)*.18)],['amber'],n=12,caps=(False,False)).xf(t=(0,0,-63)))
    def hs(z,w,y0,y1):
        h=y1-y0; return [(-w,y0+h*.3,z),(-w*.6,y0,z),(w*.6,y0,z),(w,y0+h*.3,z),(w,y0+h*.65,z),(w*.55,y1,z),(-w*.55,y1,z),(-w,y0+h*.65,z)]
    base.add(loft([hs(-77,7,52,62),hs(-72,10.5,48,68),hs(-63,11.5,47,71),hs(-55,10,49,69),hs(-49,7,51,64),hs(-45,4.6,51,60),hs(-42.2,2.6,48,55),hs(-40.6,.9,45.5,48)],
              lambda n,p:'amber' if p[2]>-48.5 else('team' if n[1]>.55 else('armor' if n[1]>-.4 else 'armor2'))))
    base.both(block(9.6,10.9,59,62.5,-58,-53,'glow',.25,'x'))
    for a,L in((16,10),(0,12),(-16,10)):                                                   # crest swept back
        base.add(feather([(0,0),(L*.5,2.5),(L,4.5)],[2.6,2.2,.5],[1.6,1.2,.8],0,(0,0,0)).xf(Y(90+a)).xf(t=(0,64,-70)))
    for s in(1,-1):
        M=(lambda p:base.add(p)) if s>0 else (lambda p:base.add(p.mirror()))
        # wing bone: machinery housing with vents
        M(ridge(BP,[8,8.5,9,9,8,6.5],BH))
        for z in(-30,-4,24,50): M(block(bx(z)+5.5,bx(z)+8.5,2,7,z-5,z+5,'grille',.5,'x'))
        # outer primaries: low fan rising outward, tips serrate the outline
        for z0,ang in((-46,-50),(-31,-34),(-15,-18),(2,-4),(19,10),(35,24),(51,40)):
            rx=bx(z0)+5; L=min(34,(87-rx)/np.cos(np.radians(ang)),(78-abs(z0))/max(abs(np.sin(np.radians(ang))),.01))
            M(feather([(0,9),(L*.35,14.5),(L*.7,20),(L,24)],[5.2,6,5,.9],[2.6,2.2,1.7,1],ang,(bx(z0)+5,0,z0)))
        # inner coverts: tall, leaning out over the bone
        for z0,H in((-48,66),(-28,62),(-8,57),(12,52),(32,46),(52,40)):
            yb=bh(z0)-2
            M(feather([(0,yb),(1.6,yb+(H-yb)*.35),(5,yb+(H-yb)*.7),(9.5,H)],[6.4,6.8,5.8,.8],[3.2,2.8,2.2,1.2],0,(bx(z0)-4.5,0,z0)))
        # engine house in the rear corner, exhaust stacks
        M(stack(ccw([(44,ZB),(78,ZB),(86,-72),(86,-60),(74,-52),(58,-52),(50,-62)]),[(0,0),(8,0),(11,2)],lambda n,p:'team' if n[1]>.6 else 'armor2','y'))
        M(block(84.5,86.4,2,7,-71,-61,'heat',.4,'z'))
        for x,z in((80,-74),(64,-77)):
            for p in pipe([(x,10,z),(x,26,z),(x+1,29,z)],1.8,'metal',8,(False,True),'amber'): M(p)
            M(lathe([(28.6,2.),(29.6,2.)],['heat'],n=8).xf(t=(x+.5,0,z)))
        # beak gate posts at the front
        bk=blade([(57,1),(60,22),(63,40),(68,52),(74,55.5),(77.5,49)],[4.4,4.6,4.4,3.6,2.4,.6],[13,10,8,6,4,1.4],'team','armor','armor2',.6)
        for f in bk.faces:
            c=f.p.mean(0)
            if c[1]>47 and c[2]>69: f.mat='amber'
        M(bk.xf(t=(45.5,0,0)))
        M(block(40,52,0,12,58,ZF,lambda n,p:'armor' if n[1]>.5 else 'armor2',1.))
        M(block(40,40.6,40,43,64,70,'glow',.2))
    # nano arms: sleeve on the bone, telescoping shaft, boom reaching to the yard edge
    k=1
    for z in(-18,22):
        for s in(1,-1):
            yb=bh(z); xb=bx(z)-2
            sl=block(-2.8,2.8,-3,14,-2.6,2.6,lambda n,p:'armor2' if n[1]<.5 else 'amber',.6,'y')
            base.add((sl if s>0 else sl.mirror()).xf(t=(s*xb,yb,z)))
            a=base.child('arm%d'%k,(s*xb,yb,z))
            arm=[block(-1.8,1.8,8,34,-1.8,1.8,'metal',.5,'y'),
                 block(-xb+40.5,3,31,38,-2.8,2.8,lambda n,p:'team' if n[1]>.5 else 'armor',.8,'x'),
                 lathe([(-xb+40.5,1.8),(-xb+39.9,1.4)],['glow'],'x',8,(False,True)).xf(t=(0,34.5,0))]
            for p in arm: a.add(p if s>0 else p.mirror())
            a.child('nanopoint%d'%k,(s*(-xb+39.6),34.5,0)); k+=1
    base.child('pad',(0,0,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='f1landfac',radius=130.,height=60.,mid=(0,-68.,0),scale=SC,dirt_top=11,palette=FED)
