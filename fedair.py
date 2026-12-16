"""Fed aircraft helpers (own file for fedswift/fedsparrow/fedcrow/fedhawk/fedfalcon).
Design in ELMOS, then finish(root,SC) scales every part and offset to design units (1/SC)."""
from kit import *
from legs import FED, ccw
import numpy as np

def _sc(part,k):
    return Part([Face(f.p*k,f.mat,f.cn,None if f.uvc is None else f.uvc*k,f.grp) for f in part.faces],part.ao,part.density)
def finish(root,SC,decals=()):
    k=1/SC; memo={}
    def rec(pc):
        pc.off=tuple(float(x)*k for x in pc.off)
        it=[]
        for part,at in pc.items:
            if id(part) not in memo: memo[id(part)]=_sc(part,k)
            it.append((memo[id(part)],[tuple(np.array(a,float)*k) for a in at]))
        pc.items=it
        for c in pc.children: rec(c)
    rec(root)
    for d in decals: d['c']=d['c']*k; d['w']*=k; d['h']*=k
    return root
def topbot(top='armor',side='armor2',bot='armor2',lim=.35):
    return lambda n,c: bot if n[1]<-lim else (top if n[1]>lim else side)
def plate(outline,y,t,mat,c=None,bc=None):
    """flat wing/plate: outline (x,z) any winding, centred at height y, thickness t, top chamfer c, bottom chamfer bc"""
    c=t*.5 if c is None else c; bc=c*.5 if bc is None else bc
    return stack(ccw(outline),[(y-t/2,bc),(y-t*.1,0),(y+t*.1,0),(y+t/2,c)],mat,'y')
def tilt(part,deg,pivot=(0,0,0),ax='z'):
    p=np.array(pivot,float); return Part([Face((f.p-p)@rot(ax,deg).T+p,f.mat,None if f.cn is None else f.cn@rot(ax,deg).T,f.uvc,f.grp) for f in part.faces],part.ao,part.density)
def sec(z,*h):
    """symmetric section at z from half-profile points (x,y), x>=0, given top..bottom or any order on the left side"""
    return [(x,y,z) for x,y in h]+[(-x,y,z) for x,y in h[::-1]]
def nacelle(z0,z1,r,mat='armor2',noz='heat',n=10,inlet=True,lip='metal'):
    """engine pod along z centred on the axis, front z1, rear (nozzle) z0. Returns Part around origin."""
    L=z1-z0
    prof=[(z0+L*.02,r*.62),(z0,r*.78),(z0+L*.08,r*.98),(z0+L*.7,r),(z1-L*.06,r*.9),(z1,r*.74)]
    mats=[lip,mat,mat,mat,lip]
    P=lathe(prof,mats,'z',n,(False,not inlet))
    P=P+lathe([(z0+L*.18,r*.55),(z0+L*.02,r*.62)],['heat'],'z',n,(True,False))
    if inlet: P=P+lathe([(z1,r*.74),(z1-L*.05,r*.55)],['dark'],'z',n,(False,True))
    return P
def eng_noz(r,L,mat='armor2',n=10):
    """just a nozzle can, mouth at z=0, extending forward to z=L"""
    return lathe([(-L,r*.9),(-L*.25,r),(0,r*.82),(0,r*.62),(-L*.3,r*.5)],[mat,'metal','metal','heat'],'z',n,(True,True)).xf(rot('y',180))
