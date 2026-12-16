"""Ships: shared helpers. Geometry is written in ELMOS and scaled to design units at the end with tree_scale(root,1/SC).
y = 0 is the flat keel, WL (the unit's waterline) is where the sea stands: everything below it is hardly seen."""
from kit import *
from legs import FED, ccw
from fedairkit import tree_scale

def hull(st,WL,x=0.,deck='armor',side='armor2',boot='amber',c=.6,stripe=.9,flip=False):
    """ship hull, lofted. st: stations from stern to bow (z, deck half beam, waterline half beam, keel half beam, deck y, keel y).
    c: chamfer of the deck edge. deck/side may be a function (n,centre). One station less than .2 wide makes a sharp stem."""
    R=[]
    for z,db,wb,kb,dy,ky in st:
        w=WL+stripe; f=(w-WL)/max(dy-c-WL,.01); sb=wb+(db-wb)*f
        h=[(kb,ky),(wb,WL),(sb,w),(db,dy-c),(max(db-c,.02),dy)]
        R.append([(x+a,b,z) for a,b in h]+[(x-a,b,z) for a,b in h[::-1]])
    def m(n,p):
        if p[1]<WL+.02: return 'dark'
        if p[1]<WL+stripe+.02 and abs(n[1])<.8: return boot
        if n[1]>.75: return m_(deck,n,p)
        return m_(side,n,p)
    return loft(R,m)

def plate(poly,y0,y1,top,c=.35,bot='dark',side='armor2'):
    """flat plate in plan (x,z) between heights y0..y1 with a chamfered top edge"""
    h=y1-y0
    return stack(ccw(poly),[(y0,min(c*.5,h*.2)),(y0+h*.3,0),(y1-min(c,h*.4),0),(y1,c)],lambda n,p:bot if n[1]<-.5 else(m_(top,n,p) if n[1]>.5 else m_(side,n,p)),'y')

def tower(poly,y0,y1,lean=(.0,.0,.0),top='armor',side='armor',c=.5,band=None,glow='glow'):
    """deckhouse from a plan polygon (x,z): walls lean inwards, optional window band (y0,y1) right round.
    lean: inset at the top, shift in z at the top, (unused)"""
    p=np.array(ccw(poly),float); ys=[(y0,0.)]
    if band: ys+=[(band[0],0),(band[1],0)]
    ys+=[(y1-c,0),(y1,c)]
    R=[]
    for y,i in ys:
        f=(y-y0)/(y1-y0); q=inset(p,lean[0]*f+i); R.append([(a,y,b+lean[1]*f) for a,b in q])
    def m(n,q):
        if band and band[0]<q[1]<band[1] and abs(n[1])<.7: return glow
        return m_(top,n,q) if n[1]>.6 else m_(side,n,q)
    return loft(R,m,caps=(False,True))

def ring(r,h=.7,mat='amber',n=20):
    """turret ring that stands on a deck, origin on the deck"""
    return lathe([(0,r),(h*.7,r),(h,r-.35)],['dark',mat],n=n,caps=(False,True))

def gunhouse(poly,y0,y1,top='team',side='armor',c=.8,sl=1.2):
    """turret body from a plan polygon: sides slope inwards by sl, chamfered roof"""
    h=y1-y0
    return stack(ccw(poly),[(y0,.5),(y0+h*.22,0),(y0+h*.55,sl*.3),(y1-c*.6,sl),(y1,sl+c)],lambda n,p:'dark' if n[1]<-.3 else(m_(top,n,p) if n[1]>.55 else m_(side,n,p)),'y')

def barrel(z0,L,r,muz='glowO',brake=True,n=10,mat='metal',sleeve=.35):
    """one gun tube along +z from z0 to z0+L: thick sleeve, tube, muzzle brake with a glowing bore"""
    z1=z0+L; a=z0+L*sleeve
    pr=[(z0,r*1.45),(a,r*1.45),(a+.01,r),(z1-r*2.6,r)]; mt=['armor2','armor2',mat]
    if brake: pr+=[(z1-r*2.5,r*1.5),(z1,r*1.5)]; mt+=['dark','dark']
    else: pr+=[(z1,r)]; mt+=[mat]
    pr+=[(z1,r*.75),(z1-r*1.2,r*.5)]; mt+=['metal',muz]
    return lathe(pr,mt,'z',n,(False,True))

def mast(x,y,z,h,arms=((.6,3.),(.82,2.)),r=.28,lamp='glowR'):
    """lattice-free mast with cross arms and a lamp"""
    out=[lathe([(y,r*2.2),(y+h*.12,r*1.4),(y+h,r*.6)],['dark','dark'],n=6).xf(t=(x,0,z))]
    for f,w in arms: out.append(block(x-w,x+w,y+h*f-.22,y+h*f+.22,z-.22,z+.22,'armor2',.12,'x'))
    if lamp: out.append(lathe([(y+h,r*1.2),(y+h+r*2.4,r*1.2)],[lamp],n=6).xf(t=(x,0,z)))
    return out

def dish(x,y,z,r,tilt=35,yaw=0):
    """small radar dish on a post"""
    d=lathe([(-r*.2,r*.2),(0,r*.45),(r*.35,r),(r*.42,r),(r*.1,r*.4)],['armor2','armor','armor','armor2'],'z',10,(True,True))
    return [d.xf(rot('y',yaw)@rot('x',-tilt),(x,y+r,z)),lathe([(y-.2,r*.22),(y+r,r*.16)],['dark'],n=6,caps=(False,False)).xf(t=(x,0,z))]

def waterjet(x,y,z,r,L=2.6):
    """drive nozzle at the stern, mouth at z looking back"""
    return lathe([(z+L,r*1.1),(z+.8,r*1.1),(z,r*.9),(z,r*.65),(z+1.2,r*.5)][::-1],['heat','metal','metal','armor2'],'z',10,(True,False)).xf(t=(x,y,0))

def rail(pts,y,h=.9,r=.11):
    """hand rail along plan points"""
    out=[]
    for (a,b),(c,d) in zip(pts,pts[1:]): out.append(beam((a,y+h,b),(c,y+h,d),r*2,r*2,'dark'))
    for a,b in pts: out.append(beam((a,y,b),(a,y+h,b),r*2,r*2,'dark',up=(0,0,1)))
    return out

def decal(D):
    def d(kind,piece,c,n,up,w,h,mir=True,SC=1.,**k): D.append(dict(kind=kind,piece=piece,c=np.array(c,float),n=nrm(n),up=nrm(up),w=w,h=h,mir=mir,**k))
    return d
def finish(root,D,SC):
    """elmos -> design units, decals included"""
    tree_scale(root,1/SC)
    for q in D: q['c']=q['c']/SC; q['w']/=SC; q['h']/=SC
