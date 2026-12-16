"""Shared parts for the Loz air transports and air builder (lozdragonfly, lozcrane, loztitan, lozairengineer).
Everything here is modelled in ELMOS; scaled() turns the finished tree into design units (elmos / scale) at the end."""
from kit import *
def ccw(p):
    p=[tuple(map(float,x)) for x in p]
    return p if area2(np.array(p))>0 else p[::-1]
def scaled(root,decals,f):
    memo={}
    def sp(part):
        if id(part) not in memo:
            memo[id(part)]=Part([Face(c.p*f,c.mat,c.cn,None if c.uvc is None else c.uvc*f,c.grp) for c in part.faces],part.ao,part.density)
        return memo[id(part)]
    def rec(pc):
        pc.off=tuple(float(x)*f for x in pc.off); pc.items=[(sp(p),[tuple(np.array(a,float)*f) for a in at]) for p,at in pc.items]
        for c in pc.children: rec(c)
    rec(root)
    for d in decals: d['c']=d['c']*f; d['w']*=f; d['h']*=f
    return root,decals
def fan(r,h,blades=6,top='armor',lip='armor2',team=False,n=12,grille=True):
    """down-facing ducted lift fan about y: mouth at y=0, top at y=h with a spoked intake. Orange glow disc behind the blades."""
    P=[]
    P.append(lathe([(0,r*.93),(0,r*1.1),(h*.25,r*1.18),(h,r*1.18),(h,r*.84)],['metal',lip,'team' if team else lip,top],'y',n,(False,False)))
    P.append(lathe([(h*.66,r*.90),(0,r*.93)],['dark'],'y',n,(False,False)))
    P.append(lathe([(h*.62,r*.30),(h*.62,r*.9)],['glowO'],'y',n,(False,False),smooth=False))
    P.append(lathe([(h*.1,0),(h*.3,r*.3),(h*.6,r*.32)],['heat','armor2'],'y',6,(False,False)))
    for k in range(blades):
        P.append(beam((0,h*.42,r*.2),(0,h*.42,r*.88),r*.3,r*.05,'metal',up=(.35,1,0)).xf(rot('y',k*360/blades)))
    if grille:
        for k in range(2): P.append(box(-r*.06,r*.06,h-.13*r,h,-r*.86,r*.86,'armor2').xf(rot('y',45+k*90)))
        P.append(lathe([(h-.12*r,r*.26),(h+.12*r,r*.18)],['amber'],'y',6,(False,True)))
    for p in P: p.ao=False
    return P
def addall(pc,parts,at=None):
    for p in parts: pc.add(p,at)
def ball(r,mat='armor2',n=16):
    """ball turret about its own origin: a sphere lathed about x (the pitch axis), amber pitch band"""
    pr=[(-r,0),(-r*.93,r*.38),(-r*.72,r*.7),(-r*.4,r*.92),(-r*.12,r),(r*.12,r),(r*.4,r*.92),(r*.72,r*.7),(r*.93,r*.38),(r,0)]
    return [lathe(pr,[mat,mat,'team','armor','amber','armor','team',mat,mat],'x',n,(False,False))]
def railbarrel(r,L):
    """short violet railgun on a ball of radius r, pointing +z"""
    P=[lathe([(r*.5,r*.5),(r*1.08,r*.5),(r*1.08,r*.4)],['armor2','armor2'],'z',8,(False,True))]
    w=r*.2
    P.append(box(-r*.42,-r*.42+w,-r*.3,r*.3,r*.9,r+L,'metal',('-z',)))
    P.append(box(r*.42-w,r*.42,-r*.3,r*.3,r*.9,r+L,'metal',('-z',)))
    P.append(box(-r*.22,r*.22,-r*.14,r*.14,r*1.0,r+L-.12,'glowP',('-z',)))
    P.append(box(-r*.44,r*.44,-r*.4,-r*.3,r*.9,r+L*.7,'armor2',('-z',)))
    return P
def heatbarrel(r,L,n=10):
    """short orange heat ray on a ball of radius r, pointing +z"""
    P=[lathe([(r*.55,r*.55),(r*1.1,r*.5),(r+L*.55,r*.4),(r+L*.55,r*.54),(r+L*.75,r*.54),(r+L*.75,r*.4),(r+L,r*.47),(r+L,r*.26)],
             ['armor2','metal','amber','team','amber','metal','dark'],'z',n,(False,False))]
    P.append(lathe([(r+L*.4,r*.26),(r+L-.05,r*.26)],['glowO'],'z',n,(False,True)))
    return P
def claw(k):
    """the Loz nano head (commander / builder truck look), pointing +z, base at z=0"""
    head=[lathe([(0,1.4*k),(1.6*k,2.2*k),(2.2*k,3.2*k),(4.2*k,3.2*k),(4.8*k,2.6*k)],['armor2','armor2','metal','armor2'],'z',12,(True,True)),
          lathe([(4.6*k,2*k),(6*k,2.2*k),(7.4*k,1.6*k),(8.2*k,0)],['rail','rail','rail'],'z',12,(False,False))]
    for a in(62,-62,180):
        q=rot('z',a); head.append(beam((0,2.8*k,3*k),(0,4*k,6.8*k),1.9*k,1.1*k,'armor').xf(q)); head.append(beam((0,4.05*k,6.5*k),(0,2.2*k,10.8*k),1.7*k,1.*k,'armor2',taper=.5).xf(q))
    return head
def deco(D):
    return lambda kind,piece,c,n,up,w,h,mir=True,**q: D.append(dict(kind=kind,piece=piece,c=V(*c),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**q))
