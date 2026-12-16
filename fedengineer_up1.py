"""Federation engineer Lifter (fedengineer_up1): a squat work cab on two legs. On the roof a turning work deck: a tool crane with a hook,
two nano arms in front, material canisters on the flanks and the back, hazard stripes. No gun.
The tier table below is left from a four-stage draft; only tier(1) is built."""
from kit import *
from legs import *
from fedcom import nanorack

SCs=[.35,.5,.65,.7]; HIP=[14,24,37,37]; HX=[7,11,23,24]
G=[1,1.1,1.5,1.55]; YT=[22,30,38,40]

def tier(t):
    SC=SCs[t]; H=HIP[t]/SC; X=HX[t]/SC; g=G[t]; Yt=YT[t]; D=[]
    base=Piece('pelvis',(0,H,0)); W=[10,11,13,13.5][t]
    px=X-W*.55
    base.add(block(-px,px,-6,5,-7,7,lambda n,c:'dark' if n[1]<-.3 else 'armor2',1.4,'x'))
    base.child('dirt',(0,-H+3,-6))
    biped(base,X,H,W,True,2,.3+.15*t)
    T=base.child('torso',(0,0,0))
    def hm(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.6: return 'armor'
        return 'armor2'
    # ================= the cab: a chamfered box, front window, flat roof for the work deck
    U=[(.7,1),(1,.7),(1,-.75),(.75,-1),(-.75,-1),(-1,-.75),(-1,.7),(-.7,1)]
    ring=lambda y,hx,hz,dz=0:[(x*hx,y,z*hz+dz) for x,z in U]
    T.add(loft([ring(4,11*g,9*g),ring(9,16*g,13*g,1),ring(Yt-3,16*g,14*g,1),ring(Yt,14.5*g,12.5*g,1)],hm))
    T.add(block(-10*g,10*g,Yt-8,Yt-6,14*g,15.6*g,'glow',.3,'x'))
    T.both(block(3*g,9*g,Yt-11.5,Yt-9.8,14*g,15.5*g,'glow',.3,'x'))
    T.both(slabon([(16*g+.1,10,4.5*g),(16*g+.1,10,13*g),(16*g+.1,Yt-4,13*g),(16*g+.1,Yt-4,4.5*g)],1.,.4,'team','armor2'))
    T.both(slabon([(16*g+.1,10,-13*g),(16*g+.1,10,-4.5*g),(16*g+.1,Yt-4,-4.5*g),(16*g+.1,Yt-4,-13*g)],1.,.4,'armor','armor2'))
    T.add(block(-12*g,12*g,Yt-15,Yt-12.2,13*g,16*g,'armor2',.5,'x'))
    T.add(lathe([(Yt-.3,9.5*g),(Yt+.4,9.5*g),(Yt+.4,8.7*g)],['metal','amber'],n=24,caps=(False,False)))
    T.both(slabon([(4*g,Yt,-10*g),(12*g,Yt,-10*g),(12*g,Yt,9*g),(4*g,Yt,11*g)],1.,.4,'team','armor2'))
    # bumper with hazard stripes (stage 1+)
    if t>0:
        T.add(block(-13*g,13*g,6,10,14*g,17.5*g,lambda n,c:'dark' if n[1]<-.3 else 'armor',1.,'x'))
    # ================= flank canisters: upright tanks in cradles
    can=lambda r,h:lathe([(0,r*.6),(.6,r),(h-.8,r),(h-.3,r*.8),(h,r*.45),(h+.8,r*.4),(h+1,0)],['metal','armor','armor','metal','dark','team'],'y',12,(False,False))
    cr=[4.2,4.6,5,5.2][t]; ch=Yt-8
    sides=[(0,)] if t<2 else [(-5.5*g,),(5.5*g,)]
    for (zc,) in sides:
        for s in(1,-1):
            T.add(can(cr,ch).xf(t=(s*(16*g+cr+.4),6,zc)))
    for s in(1,-1):
        zz=[z for (z,) in sides]; z0,z1=min(zz)-cr-1,max(zz)+cr+1
        T.add(block(s*16*g-.5 if s>0 else -16*g-2.5,s*16*g+2.5 if s>0 else -16*g+.5,8,12,z0,z1,'armor2',.5))
        T.add(block(s*16*g-.5 if s>0 else -16*g-2.5,s*16*g+2.5 if s>0 else -16*g+.5,Yt-9,Yt-5,z0,z1,'armor2',.5))
    # ================= rear canister rack (stage 1+): horizontal tanks across the back
    if t>0:
        nr=[0,2,2,3][t]; hr=[0,3.4,3.8,3.6][t]
        for i in range(nr):
            y=8+hr+i*(2*hr+1.2)
            if y+hr>Yt-.5: break
            T.add(lathe([(-10*g,hr*.6),(-9.4*g,hr),(9.4*g,hr),(10*g,hr*.6)],['metal','team' if i%2 else 'armor','metal'],'x',12,(True,True)).xf(t=(0,y,-15*g-hr-.6)))
        ytop=8+2*hr+(nr-1)*(2*hr+1.2); zc=-15*g-hr-.6
        T.both(block(10*g,11.4*g,6,ytop,zc-hr-.9,-14*g,'armor2',.4))           # short side cheeks, no higher than the canisters
        strap=lathe([(-.9,hr+.5),(-.6,hr+.75),(.6,hr+.75),(.9,hr+.5)],['armor2','amber','armor2'],'x',14,(False,False))
        for i in range(nr):
            y=8+hr+i*(2*hr+1.2)
            for x in(-5.5*g,5.5*g): T.add(strap.xf(t=(x,y,zc)))
        T.add(block(-10*g,10*g,6,8.2,zc-hr-.6,-14*g,'armor2',.4,'x'))           # cradle floor
    # ================= hip pods (stage 2+): beside the pelvis, outside the thigh swing
    if t>1:
        T.add(block(-9*g,9*g,-3,6,-10*g,10*g,lambda n,c:'dark' if n[1]<-.3 else 'armor2',1.2))
    # ================= the work deck: nano turret with the crane in the middle, a nano arm either side of it
    NT=T.child('nanoturret',(0,Yt+.4,-1*g))
    NT.add(stack(ccw([(-8*g,-9*g),(8*g,-9*g),(9*g,-3*g),(7*g,5*g),(-7*g,5*g),(-9*g,-3*g)]),[(0,.8),(.8,0),(3.6*g,0),(4.6*g,[1.]*6)],
                  lambda n,c:'dark' if n[1]<-.3 else('armor' if n[1]>.6 else 'armor2'),'y'))
    n=t+1; k=[.9,1.5,1.15,1.15][t]*g; s=16*g
    NT.add(block(-(n-1)/2*s-3.4*k,(n-1)/2*s+3.4*k,4.6*g,4.6*g+3.4*k,-1*g,4.8*g,'armor2',.5*k,'x'))
    nanorack(NT,n,k,4.6*g+1.7*k,5*g,s)
    # crane: mast at the rear centre, boom swung forward between the arms, hook on a cable
    mx=0; mz=-6*g; mh=[13,16,19,20][t]*g; bl=[17,19,21,24][t]*g
    NT.add(block(mx-2.8*g,mx+2.8*g,4.6*g,mh,mz-2.8*g,mz+2.8*g,lambda n,c:'armor' if n[1]>.5 else 'armor2',.6*g,'y'))
    NT.add(lathe([(-3.4*g,2.8*g),(3.4*g,2.8*g)],['amber'],'x',12,(True,True)).xf(t=(mx,mh,mz)))
    tip=np.array([mx,mh+.25*bl,mz+.95*bl])
    NT.add(beam((mx,mh,mz),tip,4*g,3.6*g,lambda n,c:'team' if n[1]>.4 else 'armor2',up=(0,1,0),taper=.55))
    NT.add(beam((mx,mh+1*g,mz-1*g),(mx,mh+2.4*g,mz-8*g),4*g,4*g,'armor2'))                    # counter-jib
    if t>1: NT.add(block(mx-2.4*g,mx+2.4*g,mh-.5*g,mh+4.6*g,mz-11*g,mz-6.5*g,lambda n,c:'team' if n[1]>.5 else 'armor2',.5*g))
    cy=tip[1]-[6,7,8,9][t]*g
    NT.add(box(mx-.35*g,mx+.35*g,cy,tip[1]-1*g,tip[2]-.35*g,tip[2]+.35*g,'dark'))
    NT.add(stack([(-2*g,-1.7*g),(2*g,-1.7*g),(2*g,1.7*g),(-2*g,1.7*g)],[(cy-2.4*g,0),(cy,0)],'amber','y').xf(t=(mx,0,tip[2])))
    NT.add(beam((mx,cy-2.4*g,tip[2]),(mx,cy-4.4*g,tip[2]+2*g),1.1*g,1.1*g,'metal'))
    if t>1:                                                                  # work lights on the deck
        for x in(5.8*g,):
            NT.add(block(x-1.6*g,x+1.6*g,4.6*g,7.4*g,-7*g,-4.4*g,'armor2',.4*g)); NT.add(block(x-1.2*g,x+1.2*g,5.2*g,6.8*g,-4.5*g,-4.2*g,'glow',.2*g))
    if t>2: NT.add(lathe([(0,.9*g),(5*g,.7*g),(5.4*g,.3*g),(14*g,.12*g)],['metal','dark','dark'],n=5).xf(t=(6.5*g,4.6*g,-8*g)))
    d=lambda kind,piece,c,n,up,w,h,mir=True,**q: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**q))
    Fz,Uy=(0,0,1),(0,1,0)
    d('hazard','torso',(0,Yt-13.6,16.01*g),Fz,Uy,20*g,2.2,False)
    if t>0: d('hazard','torso',(0,8,17.51*g),Fz,Uy,22*g,3,False)
    d('hazard','nanoturret',(mx,4.6*g+(mh-4.6*g)*.45,mz+2.81*g),Fz,Uy,3.4*g,5*g,False)
    d('vent','torso',(0,Yt+.01,-9*g),Uy,Fz,8*g,3*g,False)
    top=Yt+max(mh+.25*bl+1.3*g,4.6*g+5*k)
    return dict(root=base,decals=D,name='fedengineer'+('_up%d'%t if t else ''),radius=[15.,30.,43.,50.][t],
                height=round((H+top)*SC,1),mid=(0,round((H+top)*SC/2,1),0),scale=SC,dirt_top=H*.55,palette=FED)

def build(): return tier(1)
