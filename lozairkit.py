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
def fan(r,h,blades=7,top='armor',lip='armor2',team=False):
    """down-facing ducted lift fan about y: mouth at y=0, closed top at y=h. Glowing heat disc behind the blades."""
    P=[]
    P.append(lathe([(0,r*1.04),(h*.18,r*1.18),(h*.8,r*1.18),(h,r*1.02)],[lip,'team' if team else lip,top],'y',20,(False,True),smooth=True))
    P.append(lathe([(0,r*.93),(0,r*1.04)],['metal'],'y',20,(False,False),smooth=False))           # bottom lip ring
    P.append(lathe([(h*.62,r*.90),(0,r*.93)],['dark'],'y',20,(False,False)))                                # inner duct, faces inwards
    P.append(lathe([(h*.6,r*.34),(h*.6,r*.9)],['heat'],'y',20,(False,False),smooth=False))                # glow disc (faces down)
    P.append(lathe([(h*.08,0),(h*.12,r*.14),(h*.3,r*.3),(h*.58,r*.34)],['heat','metal','armor2'],'y',10,(False,False)))
    for k in range(blades):
        b=beam((0,h*.42,r*.2),(0,h*.42,r*.88),r*.26,r*.05,'metal',up=(0,1,0)).xf(rot('y',k*360/blades))
        P.append(b)
    for p in P: p.ao=False
    return P
def addall(pc,parts,at=None):
    for p in parts: pc.add(p,at)
def ball(r,mat='armor2'):
    """ball turret about its own origin: a sphere lathed about x (the pitch axis), amber pitch band"""
    pr=[(-r,0),(-r*.93,r*.38),(-r*.72,r*.7),(-r*.4,r*.92),(-r*.12,r),(r*.12,r),(r*.4,r*.92),(r*.72,r*.7),(r*.93,r*.38),(r,0)]
    return [lathe(pr,['dark',mat,'team','armor','amber','armor','team',mat,'dark'],'x',16,(False,False))]
def railbarrel(r,L):
    """short violet railgun on a ball of radius r, pointing +z"""
    z0=r*.55; P=[]
    P.append(lathe([(z0-.2,r*.52),(r*1.08,r*.52),(r*1.08,r*.42)],['armor2','armor2'],'z',10,(False,True)))
    w=r*.2
    P.append(block(-r*.42,-r*.42+w,-r*.3,r*.3,r*.9,r+L,'metal',w*.25))
    P.append(block(r*.42-w,r*.42,-r*.3,r*.3,r*.9,r+L,'metal',w*.25))
    P.append(box(-r*.22,r*.22,-r*.16,r*.16,r*1.0,r+L-.15,'glowP'))
    P.append(box(-r*.44,r*.44,-r*.38,-r*.3,r*.9,r+L*.7,'armor2'))
    return P
def heatbarrel(r,L):
    """short orange heat ray on a ball of radius r, pointing +z"""
    P=[]
    P.append(lathe([(r*.55,r*.55),(r*1.1,r*.55),(r*1.15,r*.45),(r+L*.55,r*.4),(r+L*.55,r*.5),(r+L*.7,r*.5),(r+L*.7,r*.4),(r+L*.92,r*.42),(r+L,r*.5),(r+L,r*.28)],
                   ['armor2','armor2','metal','metal','amber','metal','metal','armor2','dark'],'z',12,(False,False)))
    P.append(lathe([(r+L*.3,r*.24),(r+L-.05,r*.24)],['glowO'],'z',10,(False,True)))
    fin=lathe([(0,r*.4),(0,r*.62),(r*.12,r*.62),(r*.12,r*.4)],['armor2','metal','armor2'],'z',10,(False,False))
    P+= [fin.xf(t=(0,0,r+L*f)) for f in(.12,.28)]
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
