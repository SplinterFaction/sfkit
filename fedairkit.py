"""Shared helpers for the Fed transports and the Fed air builder (fedcondor, fedeagle, fedairengineer).
Geometry is written in ELMOS and scaled to design units at the end with tree_scale(root, 1/SC)."""
from kit import *
from legs import FED, ccw

def _sf(f,k): return Face(f.p*k,f.mat,f.cn,None if f.uvc is None else f.uvc*k,f.grp)
def tree_scale(pc,k):
    """elmos -> design units: scale every part, instance offset and piece offset by k (normals kept)"""
    pc.off=tuple(float(x)*k for x in pc.off)
    pc.items=[(Part([_sf(f,k) for f in p.faces],p.ao,p.density),[tuple(np.array(a,float)*k) for a in at]) for p,at in pc.items]
    for c in pc.children: tree_scale(c,k)

def plate(poly,y0,y1,top,c=.35,bot='armor2',side='armor2'):
    """flat wing plate in plan (x,z) between heights y0..y1, chamfered top edge c"""
    p=ccw(poly)
    return stack(p,[(y0,c*.4),(y0+(y1-y0)*.35,0),(y1-(y1-y0)*.2,0),(y1,c)],lambda n,_:bot if n[1]<-.5 else(top if n[1]>.5 else side),'y')

def feather(base,tip,w0,w1,y,t,mat):
    """a single feather plate from base to tip (x,z), widths w0 at the base, w1 near the tip, rounded point"""
    a,b=np.array(base,float),np.array(tip,float); d=nrm(b-a); n=np.array([-d[1],d[0]])
    pts=[a+n*w0/2,a+(b-a)*.72+n*w1/2,b-d*w1*.35+n*w1*.18,b,b-d*w1*.35-n*w1*.18,a+(b-a)*.72-n*w1/2,a-n*w0/2]
    return plate([tuple(p) for p in pts],y,y+t,mat,min(w1*.22,.3))

def nacelle(L,R,mat='armor',front=None):
    """engine pod along z, nozzle mouth at z=0, intake at z=L; returns parts (origin = nozzle centre)"""
    front=front or [(L,R*.62),(L-.3,R*.95)]
    pr=front+[(L-1.2,R),(L-1.2,R*1.07),(L*.55,R*1.07),(L*.55,R),(1.3,R),(.25,R*.86),(.25,R*.66),(1.6,R*.5)]
    mats=['dark','armor2','armor2',mat,'armor2','armor2','metal','metal','heat']
    return lathe(pr[::-1],mats[::-1],'z',10,(True,True))

def ball(r,ring=True):
    """turret ball about its own origin"""
    pr=[(-r,0),(-r*.87,r*.5),(-r*.5,r*.87),(0,r),(r*.5,r*.87),(r*.87,r*.5),(r,0)]
    out=[lathe(pr,['dark','armor2','armor2','armor2','armor2','dark'],'z',10,(False,False))]
    if ring: out.append(lathe([(-r*.2,r*1.06),(r*.2,r*1.06)],['amber'],'x',10,(True,True)))
    return out

def gatling(L,r=.85,nb=3,muz='glowO'):
    """gatling along +z from the ball centre: housing, nb barrels, muzzles at z=L"""
    out=[lathe([(.2,r*.95),(r*1.9,r*.95),(r*2.3,r*.7)],['metal','armor2'],'z',10,(False,True))]
    br=lathe([(r*2.2,r*.24),(L-.45,r*.24),(L-.45,r*.3),(L,r*.3)],['dark','metal','glowO' if muz=='glowO' else muz],'z',6,(False,True))
    for i in range(nb):
        a=2*np.pi*i/nb; out.append(br.xf(t=(np.cos(a)*r*.48,np.sin(a)*r*.48,0)))
    out.append(lathe([(L*.62,r*.82),(L*.62+.5,r*.82)],['armor2'],'z',10,(True,True)))
    return out

def underplate(poly,y,t,mat='armor'):
    """thin plate hung under a surface at height y (plan polygon), for readable undersides"""
    return stack(ccw(poly),[(y-t,min(t*.8,.3)),(y-t*.4,0),(y+.05,0)],lambda n,_:mat if n[1]<-.5 else 'armor2','y',(True,False))

import os
def airlift(base,SC):
    """AIRLIFT=1 raises the whole craft 60 elmos for the build, so bake_ao's ground plane does not black out the underside.
    fedairfix.py puts the root offset back afterwards (UVs and textures do not depend on the offset)."""
    if os.environ.get('AIRLIFT'): base.off=(base.off[0],base.off[1]+60/SC,base.off[2])
