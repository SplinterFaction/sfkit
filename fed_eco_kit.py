"""Fed economy buildings (supply, storage, research): own helpers on top of bldkit. Elmos."""
from bldkit import *

def crate(x0,x1,y0,y1,z0,z1,lid='amber',c=.5):
    """cargo crate: armour box with a slate band and a coloured lid"""
    h=y1-y0
    return [block(x0,x1,y0,y1-h*.12,z0,z1,lambda n,p:'armor' if abs(n[1])<.5 else 'armor2',c,'y',(False,True)),
            box(x0+c,x1-c,y1-h*.12-.1,y1,z0+c,z1-c,lid,('-y',)),
            box(x0-.15,x1+.15,y0+h*.35,y0+h*.5,z0-.15,z1+.15,'armor2',('-y','+y'))]

def pad(r,y,h=2.2,n=16,ring='amber',mid='team',lights='glowO'):
    """round landing pad on top of a column, origin on the axis: deck at y+h"""
    P=[lathe([(y,r*.86),(y+h*.6,r),(y+h,r),(y+h,r*.82)],['armor2','armor2','armor2'],n=n,caps=(True,False),smooth=False),
       lathe([(y+h,r*.82),(y+h+.12,r*.82),(y+h+.12,r*.66)],[ring,ring],n=n,caps=(False,False),smooth=False),
       lathe([(y+h,r*.66),(y+h,r*.4)],['armor2'],n=n,caps=(False,False),smooth=False),
       lathe([(y+h,r*.4),(y+h+.15,r*.4),(y+h+.15,.01)],[mid,mid],n=n,caps=(False,False),smooth=False)]
    if lights: P+=around(4,box(-.7,.7,y+h-.4,y+h+.5,r-.6,r+.2,lights,('-y',)),45)
    return P

def hab(poly,y0,y1,roof='team',band=None,c=.8):
    """living block: walls with a lit window band, chamfered roof"""
    return tower(poly,y0,y1,(1.2,0,0),roof,'armor',c,band,'glow')

def cooler(r0,rm,r1,y0,y1,n=14,band='team'):
    """hyperboloid condensing tower, open top with a dark throat"""
    h=y1-y0
    pr=[(y0,r0),(y0+h*.18,r0*.92+rm*.08),(y0+h*.45,rm*1.04),(y0+h*.62,rm),(y0+h*.78,rm*1.03),(y0+h*.92,r1*.97),(y1,r1),(y1,r1*.86),(y1-h*.3,rm*.82)]
    return lathe(pr,['armor','armor',band,'armor','armor','armor2','armor2','dark'],n=n,caps=(False,True))
