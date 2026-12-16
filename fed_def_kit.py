"""Fed defense turrets: shared family parts (geometry in elmos). A nest on a lobed plinth, feather petals rising round a
neck, and a gun head with a beak prow so the front reads from above."""
from bldkit import *

def nest(n,R,h,a0=0.,w=30,deep=.74,c=.7):
    """lobed plinth + a dark inner deck"""
    return [plinth(notched(n,R,R*deep,w,a0),h,c=c),lathe([(h-.05,R*.5),(h+.6,R*.47),(h+.9,R*.42)],['armor2','armor2'],n=18,caps=(False,True))]

def petals(n,r0,r1,y0,y1,w0,w1,a0=0.,t=1.6,out='team',lean=.5):
    """n feather plates rising from (r1,y0) at the rim up and in to (r0,y1) against the neck; team colour outside"""
    zs=np.linspace(0,1,5); P=[(r1+(r0-r1)*(f**(1+lean)),y0+(y1-y0)*np.sin(f*np.pi/2)) for f in zs]
    W=[w0+(w1-w0)*f for f in zs]
    b=blade(P,W,[t*(1-.35*f) for f in zs],out,'armor2','armor',.4)
    return around(n,b,a0)

def neck(prof,mats,n=12):
    """turned column: prof [(y,r)] bottom to top"""
    return lathe(prof,mats,n=n,caps=(False,True),smooth=False)

def beakhouse(w,back,front,y0,y1,top='team',side='armor',sl=.8,c=.6):
    """turret body: wide at the back, a pointed beak forward (+z)"""
    P=[(-w*.7,-back),(w*.7,-back),(w,-back*.35),(w*.92,front*.35),(w*.35,front*.85),(0,front),(-w*.35,front*.85),(-w*.92,front*.35),(-w,-back*.35)]
    return gunhouse(P,y0,y1,top,side,c,sl)

def gatling(L,r,n=6,muz='glowO'):
    """barrel cluster along +z from 0 to L about its own axis (for a spin piece)"""
    rr=r*.3; g=lathe([(-.2,rr),(L-1.6,rr),(L-1.5,rr*1.3),(L,rr*1.3),(L,rr*.8),(L-.8,rr*.55)],['metal','dark','dark','metal',muz],'z',6,(False,True))
    out=[(g,[(r*.62*np.cos(a),r*.62*np.sin(a),0) for a in np.arange(n)*2*np.pi/n])]
    for z in(L*.3,L*.68): out.append((lathe([(z,r*1.02),(z+.9,r*1.02)],['armor2'],'z',12),None))
    out.append((lathe([(-.2,r*.32),(L-2.4,r*.32)],['dark'],'z',6,(False,True)),None))
    return out

def plasma(z0,L,r,muz='glowO',coils=3,n=12):
    """heavy plasma tube: sleeve, amber coil rings, flared glowing muzzle"""
    z1=z0+L; pr=[(z0,r*1.5),(z0+L*.32,r*1.5),(z0+L*.32+.01,r)]; m=['armor2','armor2']
    for k in range(coils):
        a=z0+L*(.42+.14*k); pr+=[(a,r),(a,r*1.32),(a+r*.8,r*1.32),(a+r*.8,r)]; m+=['metal','amber','amber','amber']
    pr+=[(z1-r*2.4,r),(z1-r*2.2,r*1.55),(z1,r*1.7),(z1,r*1.2),(z1-r*1.4,r*.8)]; m+=['metal','dark','dark','metal',muz]
    return lathe(pr,m,'z',n,(False,True),smooth=False)

def tube(L,r,tip='glowP',n=8):
    """missile in its cell, nose just inside the mouth"""
    return lathe([(0,r*1.25),(L,r*1.25),(L,r*1.05),(L-.3,r),(L-r*1.6,r*.35)],['dark','metal','dark',tip],'z',n,(False,True),smooth=False)

def missile(L,r,tip='glowP',body='armor',n=8):
    """missile along +z from 0 to L: motor, body, glowing warhead; four small tail fins"""
    m=lathe([(0,r*.7),(.3,r),(L*.18,r),(L*.2,r*1.08),(L*.26,r*1.08),(L*.28,r),(L*.74,r),(L*.76,r*.96),(L,r*.12)],['heat','dark','amber','amber','amber',body,'dark',tip],'z',n,(True,False),smooth=False)
    f=[block(-.12,.12,r*.6,r*1.7,.3,L*.2,'dark',.06).xf(rot('z',a)) for a in(45,135,225,315)]
    return sum(f,m)
