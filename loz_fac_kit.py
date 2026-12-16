"""Loz factories and shields: own helpers (hive look: hex carapaces, ribs, claws, mandibles)."""
from bldkit import *
from bldkit import _look

def hexplan(w,l,a=.5):
    """elongated hexagon, pointy towards +-z: half width w, half length l, a = how far the points stick out (part of w)"""
    return [(0,l),(w,l-w*a),(w,-l+w*a),(0,-l),(-w,-l+w*a),(-w,l-w*a)]

def carapace(poly,h,top='team',side='armor',crown='armor',foot=1.,sl=None,y0=0.):
    """insect body segment from a plan polygon: skirt, upright wall, sloping team shell, flat crown"""
    p=np.asarray(poly,float); s=sl if sl is not None else min(np.ptp(p,0))*.22
    def m(n,c):
        if n[1]<-.3: return 'dark'
        if n[1]>.97: return m_(crown,n,c)
        if n[1]>.3: return m_(top,n,c)
        return m_(side,n,c) if c[1]>y0+h*.2 else 'armor2'
    return stack(ccw(p),[(y0,-foot),(y0+h*.18,-foot*.2),(y0+h*.2,0),(y0+h*.55,0),(y0+h*.6,s*.12),(y0+h*.92,s*.85),(y0+h,s)],m,'y',(False,True))

def rib(path,w,t,top='team'):
    """curved rib in the x-y plane going from the outside towards the axis (path [(x,y)], x>0)"""
    return blade([(-x,y) for x,y in path],w,t,'dark',top,'armor2',.4).xf(Y(-90))

def nanoarm(L1=16.,L2=13.,r=2.2,glow='glow'):
    """factory nano arm modelled with its pivot at 0, reaching towards -x: turret drum, upper arm, forearm, nozzle. Returns parts and nozzle tip"""
    e=np.array([-L1*.45,L1*.9,0]); t=e+np.array([-L2*.6,-L2*.8,0])
    out=[lathe([(-1.5,r*2.2),(0,r*2.2),(1.6,r*1.7),(2.4,r*1.2)],['armor2','armor2','amber'],n=8,caps=(False,True))]
    out.append(beam((0,1.5,0),e,r*2.,r*2.4,lambda n,c:'team' if n[1]>.4 else 'armor2',taper=.8))
    out.append(lathe([(-r*1.3,r*1.2),(r*1.3,r*1.2)],['metal'],'z',8).xf(t=e))
    out.append(beam(e,t,r*1.4,r*1.8,lambda n,c:'armor' if n[1]>.4 else 'armor2',taper=.75))
    d=nrm(t-e); noz=lathe([(0,r*.9),(r*1.6,r*.9),(r*2.2,r*.6),(r*2.2,r*.35)],['dark','metal',glow],'z',8,(False,True))
    out.append(noz.xf(_look(d),t)); tip=t+d*r*2.6
    return out,tip

def orb(r,n=12,shell='team'):
    """shield emitter ball: glowing cyan core in a hexagonal carapace that leaves a lit belt; origin in the middle"""
    out=[lathe([(-r*.86,0),(-r*.62,r*.6),(0,r*.86),(r*.62,r*.6),(r*.86,0)],['glowC']*4,n=n,caps=(False,False))]
    for s in(1,-1):
        pr=[(r*.22,r*.95),(r*.34,r),(r*.6,r*.86),(r*.68,r*.74),(r*.66,r*.66)]
        pr=[(a*s,b) for a,b in pr]
        out.append(lathe(pr,['armor2',shell,shell,'armor2'],n=6,caps=(False,False),phase=0,smooth=False))
        out.append(lathe([(r*.22*s,r*.95),(r*.22*s,r*.72)],['dark'],n=6,caps=(False,False),phase=0,smooth=False))
    for k in range(3):
        out.append(block(-r*.12,r*.12,-r*.3,r*.3,r*.78,r*1.08,'glowB',r*.05).xf(Y(k*120+30)))
    return out

def hexring(r0,r1,h,n=12,mat='armor',top='team',inner='glowC'):
    """flat ring round y with a chamfered section, origin in the middle; inside face lit"""
    c=min(h*.35,(r1-r0)*.3)
    return lathe([(-h/2,r0),(-h/2,r1-c),(-h/2+c,r1),(h/2-c,r1),(h/2,r1-c),(h/2,r0),(-h/2,r0)],['armor2',mat,mat,mat,top,inner],n=n,caps=(False,False),phase=0,smooth=False)

def belly(poly,y0,y1,k,mat='armor2'):
    """underside of a floating carapace: tapers in by k towards the bottom y0, closed"""
    return stack(ccw(poly),[(y0,k),(y0+(y1-y0)*.4,k*.35),(y1,0)],lambda n,c:'dark' if n[1]<-.9 else mat,'y',(True,False))
