"""Fed walkers: palette and legs. All sizes in design units.
biped(pelvis,X,H,W): two bird legs, hips at (+-X, 0) relative to the pelvis piece, whose origin is H above the ground.
crawler(pelvis,feet,...): any number of splayed legs.  Scripts/headers/walker_includes_lus.lua animates both."""
from kit import *
FED={'armor':((.545,.485,.375),.42,0,0),'armor2':((.235,.222,.20),.42,0,0),'line':((.235,.222,.20),.42,0,0),'dark':((.118,.115,.11),.22,0,0),
     'metal':((.37,.36,.34),.75,0,0),'amber':((.80,.30,.055),.35,0,0),'grille':((.17,.163,.15),.5,0,0)}
def ccw(p):
    p=[tuple(map(float,x)) for x in p]
    return p if area2(np.array(p))>0 else p[::-1]
def xjoint(r,w,ring='amber'):
    """joint drum across x, half width w"""
    return lathe([(-w,r*.5),(-w,r*.82),(-w+.18*r,r),(w-.18*r,r),(w,r*.82),(w,r*.5)],['metal',ring,'dark',ring,'metal'],'x',14,(True,True))
def bar2(a,b,w0,w1,h0,h1,mat,c=.25):
    """armoured limb in the yz plane from a to b (y,z): width along x w0->w1, depth h0->h1, chamfered"""
    a,b=np.array(a,float),np.array(b,float); d=nrm(b-a); n=np.array([-d[1],d[0]])
    def ring(p,w,h):
        o=[(-w,-h*(1-2*c)),(-w*(1-c),-h),(w*(1-c),-h),(w,-h*(1-2*c)),(w,h*(1-2*c)),(w*(1-c),h),(-w*(1-c),h),(-w,h*(1-2*c))]
        return [(x,*(p+n*y)) for x,y in o]
    return loft([ring(a,w0/2,h0/2),ring(a+(b-a)*.5,(w0+w1)/4*1.06,(h0+h1)/4*1.08),ring(b,w1/2,h1/2)],mat)
def biped(pelvis,X,H,W,team=True,toes=2,heavy=0.):
    """W = leg width. heavy 0..1 thickens the limbs. Returns nothing; adds lthigh/lleg/lfoot and r..."""
    K=(-.33*H,-.33*H); A=(-.56*H,.40*H); ya=.11*H; t=W*(1+.35*heavy)
    th=[xjoint(t*.54,W*.52),
        bar2((0,0),(K[0]*.9,K[1]*.9),W*.98,W*.8,t*1.15,t*.86,lambda n,c:'dark' if n[1]<-.75 else('team' if team and n[1]>.45 else 'armor'))]
    sh=[xjoint(t*.43,W*.48),
        bar2((A[0]*.04,A[1]*.04),(A[0]*.93,A[1]*.93),W*.82,W*.62,t*.98,t*.6,lambda n,c:'armor' if n[2]>.2 or n[1]>.4 else 'armor2'),
        beam((0,A[0]*.18-t*.52,A[1]*.18-t*.40),(0,A[0]*.86-t*.28,A[1]*.86-t*.22),W*.22,W*.22,'metal',up=(1,0,0))]
    d=nrm(np.array(A)); n=np.array([-d[1],d[0]]);  n=n if n[1]>0 else -n                   # shin plate, forward side
    p=lambda f,h:np.array(A)*f+n*h
    def sp(f0,f1,w0,w1,m):
        h0,h1=t*(.49-.19*f0)*1.03,t*(.49-.19*f1)*1.03; a,b=p(f0,h0),p(f1,h1)
        return slabon([(-w0,*a),(w0,*a),(w1,*b),(-w1,*b)],t*.12,t*.07,m,'armor2')
    ft=[xjoint(t*.36,W*.46),block(-W*.42,W*.42,-ya*.72,ya*.30,-t*.5,t*.55,lambda n,c:'dark' if n[1]<-.3 else 'armor2',W*.1)]
    def toe(x0,x1,z0,z1,w,h):
        return loft([[(x0-w/2,-ya,z0),(x0+w/2,-ya,z0),(x0+w/2*.8,-ya+h,z0),(x0-w/2*.8,-ya+h,z0)],
                     [(x0+(x1-x0)*.6-w/2,-ya,z0+(z1-z0)*.6),(x0+(x1-x0)*.6+w/2,-ya,z0+(z1-z0)*.6),(x0+(x1-x0)*.6+w/2*.8,-ya+h*.78,z0+(z1-z0)*.6),(x0+(x1-x0)*.6-w/2*.8,-ya+h*.78,z0+(z1-z0)*.6)],
                     [(x1-w*.28,-ya,z1),(x1+w*.28,-ya,z1),(x1+w*.2,-ya+h*.22,z1),(x1-w*.2,-ya+h*.22,z1)]],lambda n,c:'dark' if n[1]<-.5 else 'armor' if n[1]>.3 else 'armor2')
    L=t*1.55
    ft+=[toe(x*.75,x*1.15,t*.2,L,W*.40 if toes==2 else W*.32,ya*.95) for x in((-W*.3,W*.3) if toes==2 else (-W*.42,0,W*.42))]
    ft.append(toe(0,0,-t*.2,-t*1.05,W*.40,ya*.8))
    sh.append(sp(.10,.52,W*.30,W*.27,'team' if team else 'armor'))
    for s,x in(('l',X),('r',-X)):
        T=pelvis.child(s+'thigh',(x,0,0)); S=T.child(s+'leg',(0,*K)); F=S.child(s+'foot',(0,*A))
        for pc,ps in((T,th),(S,sh),(F,ft)):
            for q in ps: pc.add(q)
def crawler(pelvis,H,hips,r1,up,reach,W,ya=None,team=True):
    """hips: [(x,y,z,azimuth degrees from +z towards +x)] for the LEFT side (x>0), front to back; the right side is mirrored.
    y is relative to the pelvis origin, which is H above ground. Knee is r1 outwards and `up` above the hip, foot lands `reach` out from the hip.
    Pieces hip1,hip2 = front left, front right, and so on, each with kneeN and footN."""
    ya=ya or W*.5; i=0
    for x,y,z,az in hips:
        hy=H+y; K=(up,r1); A=(ya-hy-up,reach-r1)                                          # (y,outwards)
        up_=lambda n,c:'dark' if n[1]<-.55 else('team' if team and n[1]>.45 else 'armor')
        T0=[xjoint(W*.6,W*.62),bar2((0,0),(K[0]*.94,K[1]*.94),W*1.0,W*.86,W*1.2,W*.95,up_)]
        S0=[xjoint(W*.54,W*.60),bar2((0,0),(A[0]*.5,A[1]*.5),W*.95,W*.98,W*1.0,W*1.15,lambda n,c:'armor' if n[2]>.2 or n[1]>.3 else 'armor2'),
            bar2((A[0]*.45,A[1]*.45),(A[0]*.97,A[1]*.97),W*.62,W*.46,W*.7,W*.46,'armor2')]
        a=np.array(A); d=nrm(a); n=np.array([-d[1],d[0]]); n=n if n[1]>0 else -n; q=lambda f,h:a*f+n*h
        S0.append(slabon([(-W*.36,*q(.08,W*.53)),(W*.36,*q(.08,W*.53)),(W*.36,*q(.44,W*.60)),(-W*.36,*q(.44,W*.60))],W*.13,W*.07,'team' if team else 'armor','armor2'))
        F0=[lathe([(-ya,W*.80),(-ya*.55,W*.72),(-ya*.1,W*.42),(ya*.35,W*.3)],['dark','armor2','metal'],n=8,caps=(False,True),smooth=False)]
        for k in range(3): F0.append(block(-W*.2,W*.2,-ya,-ya*.35,W*.5,W*1.15,lambda n,c:'dark' if n[1]<-.3 else 'armor',W*.06).xf(rot('y',-60+60*k)))
        for s in(1,-1):
            i+=1; az_=az if s>0 else -az; R=rot('y',az_); dv=np.array([np.sin(np.radians(az_)),0,np.cos(np.radians(az_))]); P=lambda v:tuple(dv*v[1]+np.array([0,v[0],0]))
            T=pelvis.child('hip%d'%i,(s*x,y,z)); S=T.child('knee%d'%i,P(K)); F=S.child('foot%d'%i,P(A))
            for p in T0: T.add(p.xf(R))
            for p in S0: S.add(p.xf(R))
            for p in F0: F.add(p.xf(R))
