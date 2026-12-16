"""Loz power buildings: shared hive pieces (own helper file). Elmos; everything modelled towards +z, put in place with .xf(Y(a))."""
from bldkit import *
GLOWG={'glowG':((.22,1,.42),.2,.12,1)}          # cold fusion green, added through the palette key
def put(pc,parts,a=0.,t=(0,0,0)):
    if not isinstance(parts,(list,tuple)): parts=[parts]
    for p in parts: pc.add(p.xf(Y(a),t))
def capcell(r,h,dh,glow='glowB',y0=0.,rim='amber',body='armor',cap=('armor','team','team'),vent=True):
    """capped hive cell: hexagonal wall to h, carapace dome dh on top, a lit vent on the outside (+z)"""
    o=[stack(hexa(r,False),[(y0,0),(h-1,0),(h,.9)],lambda n,p:body if abs(n[1])<.5 else 'armor2',caps=(False,True)),
       dome(r*.83,dh,6,h-.2,cap,3,rim,0)]
    if vent: o+=[block(-r*.25,r*.25,h*.45,h*.8,r*.8,r*.95,'armor2',.4),block(-r*.18,r*.18,h*.52,h*.73,r*.93,r*.99,glow,.15)]
    return o
def opencell(r,h,glow='glowB',fins=3,y0=0.,fin='team'):
    """open hive cell: low hexagonal wall, glowing floor and upright fins"""
    o=[stack(hexa(r,False),[(y0,0),(h-.8,0),(h,.8),(h,1.6),(h-1.2,2.2)],lambda n,p:'armor2' if n[1]<.5 else 'dark',caps=(False,True)),
       box(-r*.62,r*.62,h-1.1,h-.5,-r*.62,r*.62,glow,('-y',))]
    w=r*1.25/fins
    for k in range(fins):
        x=-r*.62+w*(k+.5); L=r*.62*np.sqrt(max(.25,1-(x/r)**2))
        o.append(block(x-w*.26,x+w*.26,h-1.2,h+r*.55,-L,L,lambda n,p:fin if n[1]>.5 else 'metal',.4))
    return o
def mandible(path,widths,t,out='team',inn='dark',edge='armor2',c=.6,spikes=0):
    """curved insect pincer in the z-y plane (blade with team colour outside)"""
    return [blade(path,widths,t,out,inn,edge,c)]
def cuffs(path,widths,t,at,mat='amber',L=1.6,grow=1.):
    """segment cuffs round a mandible at fractions 'at' of its path (insect joints)"""
    p=np.array(path,float); seg=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; s=seg/seg[-1]; T=np.broadcast_to(t,(len(p),)).astype(float); o=[]
    for f in at:
        i=min(np.searchsorted(s,f),len(p)-1); i=max(i,1); u=(f-s[i-1])/(s[i]-s[i-1]); q=p[i-1]+(p[i]-p[i-1])*u; d=nrm(p[i]-p[i-1])
        w=widths[i-1]+(widths[i]-widths[i-1])*u; th=T[i-1]+(T[i]-T[i-1])*u
        a=np.array([0,q[1]-d[1]*L/2,q[0]-d[0]*L/2]); b=np.array([0,q[1]+d[1]*L/2,q[0]+d[0]*L/2])
        o.append(beam(a,b,w*2+.8*grow,th+.9*grow,mat,up=(0,0,1)))
    return o
def thorns(pts,w,mat='armor2'):
    """inward pincer teeth: list of ((z,y) root, (z,y) tip)"""
    return [beam((0,a[1],a[0]),(0,b[1],b[0]),w,w*.8,mat,up=(1,0,0),taper=.2) for a,b in pts]
