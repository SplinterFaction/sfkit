"""Loz defense turrets: shared helpers (one family). Geometry in elmos.
Language: hex plinth with a dark skirt, insect claw feet, a ribbed abdomen column of overlapping hex carapace
segments, team-coloured carapace head, amber turret ring, weapon glow in the shot's colour."""
from bldkit import *
GREEN={'glowG':((.30,1,.18),.2,.12,1)}

def seg(r,y0,y1,mat='armor',lip='armor2',n=6,a0=0.,flare=.7):
    """one abdomen segment: hex prism that flares out at its upper lip like an overlapping carapace plate"""
    h=y1-y0
    return stack(ngon(n,r,a0),[(y0,flare),(y0+h*.15,flare*.85),(y1-h*.25,0),(y1-h*.08,0),(y1,flare*.9)],
                 lambda nn,p:'dark' if nn[1]<-.3 else(lip if nn[1]>.3 else(mat if p[1]<y1-h*.25 else lip)),'y',(False,True))

def column(rs,ys,mats=None,**k):
    """stacked abdomen: radii rs and break heights ys (len(ys)=len(rs)+1)"""
    return [seg(r,a,b,(mats[i] if mats else 'armor'),**k) for i,(r,a,b) in enumerate(zip(rs,ys,ys[1:]))]

def lens(z0,r,L,glow,mat='armor2',n=8):
    """emitter mouth along +z: collar, recessed glowing lens"""
    return lathe([(z0,r*.8),(z0+L*.2,r),(z0+L,r),(z0+L,r*.78),(z0+L-r*.5,r*.55)],[mat,mat,'metal',glow],'z',n,(False,True))

def coil(z0,z1,r,glow,n=8,k=3,mat='metal'):
    """tube with k glowing rings, along z"""
    out=[lathe([(z0,r),(z1,r)],[mat],'z',n,(False,False))]
    for i in range(k):
        z=z0+(z1-z0)*(i+.5)/k; out.append(lathe([(z-.35*r,r*1.35),(z+.35*r,r*1.35)],[glow],'z',n,(False,False)))
    return out
