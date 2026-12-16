"""Loz economy buildings: shared helpers (crates, barracks cells, honey-pot tanks, cranes). Geometry in elmos."""
from bldkit import *
def crate(w,h,d,top='team',side='armor2',y=0.):
    """cargo crate, origin on its bottom centre: chamfered box, raised lid plate, dark corner straps"""
    out=[block(-w/2,w/2,y,y+h,-d/2,d/2,lambda n,p:'armor' if n[1]>.6 else(m_(side,n,p)),min(w,h,d)*.08,'y')]
    out.append(slabon([(-w*.4,y+h,-d*.4),(w*.4,y+h,-d*.4),(w*.4,y+h,d*.4),(-w*.4,y+h,d*.4)],.5,.3,top,'armor2'))
    for s in(-1,1): out.append(box(-w/2-.15,w/2+.15,y+h*.25,y+h*.4,s*d*.3-.45,s*d*.3+.45,'dark',('-y',)))
    return out
def barracks(r,h,y=0.,roof='team',lights='glow'):
    """hexagonal barracks cell: walls with a light slit, sloped hex roof with a flat crest (NOT a dome: domes are storage)"""
    out=[stack(hexa(r,False),[(y,-.4),(y+1.,0),(y+h*.42,0),(y+h*.5,0),(y+h*.72,0),(y+h*.8,.6)],
        lambda n,p:'dark' if n[1]<-.3 else(lights if h*.42+y<p[1]<y+h*.5 and abs(n[1])<.5 else 'armor2'),caps=(False,False))]
    out.append(stack(hexa(r-.6,False),[(y+h*.8,0),(y+h*.86,0),(y+h,r*.42),(y+h+.4,r*.5)],lambda n,p:m_(roof,n,p) if .3<n[1]<.97 else 'armor',caps=(False,True)))
    return out
def honeypot(r,h,y=0.,top='team',band='amber',n=12,ribs=6):
    """storage tank: a fat honey-pot body with a neck and a domed lid, vertical ribs"""
    pr=[(y,r*.7),(y+h*.06,r*.92),(y+h*.22,r),(y+h*.5,r*.98),(y+h*.66,r*.88),(y+h*.72,r*.66),(y+h*.78,r*.62),(y+h*.78,r*.74),(y+h*.82,r*.74),(y+h*.88,r*.66),(y+h*.95,r*.46),(y+h,r*.2)]
    m=['dark','armor','armor','armor','armor2','armor2','dark',band,top,top,top]
    out=[lathe(pr,m,n=n,caps=(False,True),smooth=False)]
    if ribs: out+=around(ribs,blade([(r*.98,y+h*.12),(r*1.06,y+h*.36),(r*1.02,y+h*.56),(r*.88,y+h*.7)],[r*.07]*4,r*.1,'armor2','dark','armor2',r*.03))
    return out
def tankp(r,h,y=0.,mat='armor',band='amber',n=12,cap='armor2'):
    """upright tank like bldkit.tank but faceted, so the panel lines show"""
    pr=[(y,r*.8),(y+h*.04,r),(y+h*.42,r),(y+h*.42,r*1.05),(y+h*.5,r*1.05),(y+h*.5,r),(y+h*.86,r),(y+h*.96,r*.78),(y+h,r*.42)]; m=['dark',mat,band,band,band,mat,cap,cap]
    return lathe(pr,m,n=n,caps=(False,True),smooth=False)
