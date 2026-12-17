"""Unwrap, pack, paint and export a unit built with kit.py.
tex1: rgb paint, a team colour. tex2: r glow, g reflectivity, b roughness (for a later true PBR bin). normal: +Y up."""
import sys,os
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib')]
import numpy as np
from scipy import ndimage as ndi
from PIL import Image,ImageDraw,ImageFont
import s3o
from kit import *
PAD=3
#            colour              reflect  team  glow
PAL={'armor':((.455,.475,.49),.50,0,0),'armor2':((.215,.235,.26),.46,0,0),'team':((.05,.05,.06),.40,.95,.10),
 'dark':((.115,.12,.13),.22,0,0),'metal':((.36,.37,.385),.75,0,0),'rubber':((.085,.08,.075),.08,0,0),'lug':((.20,.185,.165),.16,0,0),
 'amber':((.93,.58,.07),.35,0,0),'glow':((.9,.95,1),.15,.95,.5),'rail':((.9,.95,1),.15,.97,.5),'glowP':((.60,.14,1),.2,.16,1),'glowR':((1,.06,.02),.2,.10,1),'glowO':((1,.42,.04),.2,.12,1),'glowC':((.25,.85,1),.2,.12,.9),'glowB':((.10,.42,1),.2,.12,1),'line':((.215,.235,.26),.46,0,0),
 'heat':((1,.36,.0),.2,.12,1),'heatgrille':((.1,.1,.1),.3,0,0),'grille':((.16,.17,.185),.5,0,0),'guts':((.15,.125,.105),.12,0,0)}
FLAT={'heatgrille','line','armor','armor2','team','dark','metal','grille'}

class Isl: pass
def islands(root):
    """unique islands plus the list of pieces that use them"""
    seen={}; use=[]; out=[]
    def rec(pc,off):
        off=np.add(off,pc.off)
        for part,ats in pc.items:
            if id(part) not in seen:
                L=[]; edges={}
                for f in part.faces:
                    for a,b in zip(f.p,np.roll(f.p,-1,0)): edges.setdefault((tuple(np.round(b,3)+0.),tuple(np.round(a,3)+0.)),f)
                grp={}
                for f in part.faces:
                    if f.grp is not None: grp.setdefault(f.grp,[]).append(f)
                    else: L.append(flat(f,edges))
                for g in grp.values(): L.append(strip(g))
                for i in L: i.sw=getattr(i.faces[0],'sw',None); i.part=part; i.piece=pc.name; i.off=off+np.array(ats[-1]); i.loc=np.array(ats[-1],float); i.idx=len(out); out.append(i)
                seen[id(part)]=L
                if any(i.sw for i in L): out[:]=[i for i in out if not i.sw]
            for at in ats: use.append((pc.name,seen[id(part)],np.array(at,float)))
        for c in pc.children: rec(c,off)
    rec(root,(0,0,0)); return out,use
def flat(f,edges):
    i=Isl(); i.kind='flat'; i.mat=f.mat; i.n=f.n; i.faces=[f]; p=f.p; i.o=p.mean(0)
    best=None
    for a,b in zip(p,np.roll(p,-1,0)):
        u=b-a
        if np.linalg.norm(u)<1e-4: continue
        u=nrm(u-f.n*(u@f.n)); v=np.cross(f.n,u); q=np.stack([(p-i.o)@u,(p-i.o)@v],1); s=np.ptp(q,0)
        if best is None or s[0]*s[1]<best[0]*.999: best=(s[0]*s[1],u,v,q)
    _,i.u,i.v,q=best; i.lo=q.min(0); i.size=np.ptp(q,0); i.uv=[q-i.lo]; i.poly=q-i.lo; i.area=abs(area2(q))
    i.nb=[]
    for a,b in zip(p,np.roll(p,-1,0)):
        g=edges.get((tuple(np.round(a,3)+0.),tuple(np.round(b,3)+0.)))
        if g is None or g is f: i.nb.append((f.n,0)); continue
        i.nb.append((g.n,1 if (g.p.mean(0)-a)@f.n<-1e-4 else (-1 if (g.p.mean(0)-a)@f.n>1e-4 else 0)))
    return i
def strip(g):
    i=Isl(); i.kind='strip'; i.mat=g[0].mat; i.faces=g; uv=[f.uvc.copy() for f in g]
    f=g[0]; e1,e2=f.p[1]-f.p[0],f.p[2]-f.p[0]; d1,d2=uv[0][1]-uv[0][0],uv[0][2]-uv[0][0]
    if (d1[0]*d2[1]-d1[1]*d2[0])*(np.cross(e1,e2)@np.mean(f.cn,0))<0:
        for q in uv: q[:,0]*=-1
    lo=np.min([q.min(0) for q in uv],0); i.uv=[q-lo for q in uv]; i.size=np.max([q.max(0) for q in i.uv],0)
    i.o=np.mean([f.p.mean(0) for f in g],0); i.n=np.zeros(3); i.area=i.size.prod(); return i

def pack(L,S):
    def dens(i):
        k=i.part.density
        if i.mat in('lug','rubber'): k*=.7
        po=getattr(i.part,'pose',None); ny=i.n[1] if po is None else (po[0]@i.n)[1]
        if i.kind=='flat' and ny<-.5: k*=.4
        if i.mat=='dark': k*=.75
        return k
    def attempt(D):
        R=[]
        for i in L:
            d=D*dens(i); w,h=[max(2,int(np.ceil(x*d)))+1+2*PAD for x in i.size]; i.rot=h>w; R.append((min(w,h),max(w,h),i))
        R.sort(key=lambda r:(-r[0],-r[1])); sky=np.zeros(S,int); res=[]
        for h,w,i in R:
            if w>S: return None
            m=ndi.maximum_filter1d(sky,w,origin=-(w//2))[:S-w+1] if w>1 else sky    # max over [x,x+w)
            x=int(np.argmin(m)); y=int(sky[x:x+w].max())
            if y+h>S: return None
            sky[x:x+w]=y+h; res.append((i,x,y,w,h))
        return res
    lo,hi=2. if attempt(2.) else .2,40.
    for _ in range(14):
        mid=(lo+hi)/2; r=attempt(mid)
        if r: lo=mid; best=r
        else: hi=mid
    attempt(lo)
    for i,x,y,w,h in attempt(lo): i.x,i.y,i.w,i.h=x,y,w,h; i.d=lo*dens(i)
    print('texel density %.2f px/elmo, %.0f%% of sheet used'%(lo,100*sum(i.w*i.h for i in L)/S/S)); return lo
def topx(i,q):
    """island coords (elmos) -> pixel coords, row down. rotation by 90 keeps handedness"""
    if i.rot: return np.stack([i.x+PAD+.5+(i.size[1]-q[...,1])*i.d, i.y+i.h-PAD-.5-q[...,0]*i.d],-1)
    return np.stack([i.x+PAD+.5+q[...,0]*i.d, i.y+i.h-PAD-.5-q[...,1]*i.d],-1)

SW={}
def swat(i,q):
    """somewhere on the shared swatch"""
    w=SW[i.sw]; m=min(1.,.92*w.size.min()/max(i.size.max(),1e-6)); r=np.random.RandomState(int(abs(i.o@[7.1,3.3,9.7])*100)%99991); return topx(w,q*m+r.rand(2)*(w.size-i.size*m))
def export(root,use,S,path,meta,tex):
    k=meta.get('scale',1.)      # design units -> elmos
    nodes={}
    def mk(pc): nodes[pc.name]=dict(name=pc.name,off=tuple(float(x)*k for x in pc.off),V=[],T=[],children=[mk(c) for c in pc.children]); return nodes[pc.name]
    r=mk(root)
    for name,L,at in use:
        nd=nodes[name]
        for i in L:
            for f,q in zip(i.faces,i.uv):
                px=(topx(i,q) if not getattr(i,'sw',None) else swat(i,q))/S; px[...,1]=1-px[...,1]; b=len(nd['V'])
                po=getattr(i.part,'pose',None)
                for c_,p in enumerate(f.p):
                    p_,n_=p+at,f.n if f.cn is None else f.cn[c_]
                    if po is not None: p_,n_=po[0]@p_+po[1],po[0]@n_
                    nd['V'].append(np.concatenate([p_*k,n_,px[c_]]))
                if len(f.p)==3: t=[(0,1,2)]
                elif i.kind=='flat': t=earclip(i.poly)
                else: t=[(0,1,2),(0,2,3)]
                nd['T']+=[tuple(b+x for x in y) for y in t]
    for nd in nodes.values():
        v=np.array(nd.pop('V'),float).reshape(-1,8); t=np.array(nd.pop('T'),int).reshape(-1,3)
        if len(v):
            _,a,inv=np.unique(np.round(v,5),axis=0,return_index=True,return_inverse=True); v=v[a]; t=inv.ravel()[t]
            t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
            v[:,6]=(np.floor(v[:,6]*16384)+.96)/16384      # the game's shader reads vertex AO from the low bits of u
        nd['verts']=v; nd['tris']=t
    m=dict(radius=meta['radius'],height=meta['height'],mid=meta['mid'],tex1=tex[0],tex2=tex[1],root=r); s3o.save(path,m); return m

# ---------------------------------------------------------------- painting
_r=np.random.RandomState(5); VOL=ndi.gaussian_filter(_r.rand(64,64,64),1.0,mode='wrap'); VOL=(VOL-VOL.mean())/VOL.std()
def noise(P,scale,oct=3):
    o=0;a=1;t=0
    for k in range(oct): o=o+a*ndi.map_coordinates(VOL,np.moveaxis(P*scale*2**k+17.3*k,-1,0),order=1,mode='grid-wrap'); t+=a*a; a*=.55
    return o/t**.5
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
_font={}
def textmask(txt):
    if txt not in _font:
        f=ImageFont.truetype('/mnt/c/Windows/Fonts/bahnschrift.ttf',220)
        try: f.set_variation_by_name('Bold')
        except Exception: pass
        b=f.getbbox(txt); im=Image.new('L',(b[2]-b[0],b[3]-b[1])); ImageDraw.Draw(im).text((-b[0],-b[1]),txt,255,font=f); m=np.array(im)/255.
        for k in range(1,len(txt)*2): pass
        m[:, :]*=1; h=m.shape[0]; m[int(h*.47):int(h*.53)]=0       # stencil bridge
        _font[txt]=m
    return _font[txt]
class Ctx: pass
def lerp(a,b,t): t=t[...,None] if np.ndim(a)==3 else t; return a*(1-t)+np.asarray(b)*t
def groove(c,d,w=.22,dep=.22,dark=.5):
    """cut a line where |d| is small (d in elmos)"""
    w=max(w,.62/c.dpx); k=1-sm(w*.55,w*1.25,np.abs(d)); c.h-=dep*k; c.shade*=1-dark*k; c.g*=1-.5*k
def panels(c,s,t,ls,hs,rng,target):
    """recursive cuts into plates; returns nothing, edits c"""
    stk=[(ls[0],hs[0],ls[1],hs[1],0)]
    while stk:
        a,b,e,f,dep=stk.pop(); w,h=b-a,f-e; m=(s>=a)&(s<b)&(t>=e)&(t<f)
        if not m.any(): continue
        if max(w,h)>target*rng.uniform(.8,1.5) and dep<6:
            r=rng.choice([.33,.4,.5,.6,.67])
            if w>h: x=a+w*r; D=np.where((t>=e)&(t<f),s-x,9); stk+=[(a,x,e,f,dep+1),(x,b,e,f,dep+1)]
            else: x=e+h*r; D=np.where((s>=a)&(s<b),t-x,9); stk+=[(a,b,e,x,dep+1),(a,b,x,f,dep+1)]
            groove(c,D); continue
        j=rng.choice([0,0,0,0,-.11,-.16,.05])+rng.normal(0,.03); c.shade=np.where(m,c.shade*(1+j),c.shade); c.g=np.where(m,c.g*(1+rng.normal(0,.10)),c.g)
        q=np.minimum(np.minimum(s-a,b-s),np.minimum(t-e,f-t)); u=rng.rand()
        cx,cy=(a+b)/2,(e+f)/2
        mid=(np.abs(s-cx)<w*.32)&(np.abs(t-cy)<h*.30)
        if not mid.any() or c.din[mid].min()<.9: continue        # only detail panels that sit wholly on the plate
        if min(w,h)>3.2 and u<.55:          # corner bolts
            o=.75; dd=np.hypot(np.abs(s-cx)-(w/2-o),np.abs(t-cy)-(h/2-o)); k=1-sm(.16,.34,dd); c.h+=.12*k*m; c.shade*=1-.35*(sm(.2,.36,dd)-sm(.36,.55,dd)+0)*0-.30*(k*m)
        if min(w,h)>3.6 and .30<u<.48:      # inset access plate
            dd=np.where(m,np.maximum(np.abs(s-cx)-w*.27,np.abs(t-cy)-h*.25),9); groove(c,dd,.16,.16,.4)
        elif min(w,h)>3.4 and u>.88:        # cooling slots
            A,B,W,H=(s-cx,t-cy,w,h) if w>h else (t-cy,s-cx,h,w)
            ins=m&(np.abs(A)<W*.26)&(np.abs(B)<H*.24); k=ins*sm(-.35,.45,np.sin(A*2*np.pi/1.15)); c.h-=.2*k; c.shade*=1-.6*k
        elif min(w,h)>2.6 and .70<u<.78:    # small raised block
            dd=np.where(m,np.maximum(np.abs(s-cx)-w*.18,np.abs(t-cy)-h*.16),9); k=1-sm(-.05,.15,dd); c.h+=.3*k; groove(c,dd-.25,.14,.05,.35)
def decal(c,d,P):
    R=np.cross(d['up'],d['n']); q=P-d['c']; a,b,z=q@R,q@d['up'],q@d['n']; W,H=d['w']/2,d['h']/2
    ins=(np.abs(a)<W)&(np.abs(b)<H)&(np.abs(z)<2.2)
    if not ins.any(): return
    box=np.where(np.abs(z)<2.2,np.maximum(np.abs(a)-W,np.abs(b)-H),9); k=d['kind']
    if k=='text':
        m=textmask(d['text']); hh,ww=m.shape; v=ndi.map_coordinates(m,[(.5-b/(2*H))*hh,(a/(2*W)+.5)*ww],order=1)*ins
        v=v*(.82+.18*sm(-.6,.2,c.nz)); light=c.mat in('team','armor2','dark'); c.col=lerp(c.col,(.86,.87,.86) if light else (.10,.11,.12),v); c.a=c.a*(1-v); c.r*=1-v
    elif k=='vent':
        groove(c,box,.25,.25,.6); i2=box<-.45; s=b if H<W else a; w=np.sin(s*2*np.pi/1.25)
        c.col=np.where(i2[...,None],np.array([.10,.105,.115])+.10*np.clip(w,0,1)[...,None],c.col); c.a=np.where(i2,0,c.a); c.r=np.where(i2,0,c.r); c.h=np.where(i2,-.35+.3*w,c.h); c.bare*=~i2
    elif k=='hatch':
        rr=min(W,H)*.45; dd=np.hypot(np.maximum(np.abs(a)-W+rr,0),np.maximum(np.abs(b)-H+rr,0))-rr; dd=np.where(np.abs(z)<2.2,dd,9)
        groove(c,dd+.2,.28,.35,.65); groove(c,dd+1.0,.15,.12,.35); c.h+=.22*(dd<-.4)
        bar=np.maximum(np.abs(a)-W*.35,np.abs(b+H*.45)-.22); kk=1-sm(-.05,.12,bar); c.h+=.3*kk; c.shade*=1-.4*kk
    elif k=='hazard':
        i2=box<-.05; st=sm(-.25,.25,np.sin((a+b)/1.9*2*np.pi)); w=i2*sm(-1.9,-1.2,c.nz); cc=np.array(PAL['amber'][0])*st[...,None]+np.array([.09,.09,.1])*(1-st[...,None]); c.col=lerp(c.col,cc,w); c.a*=1-w; c.r*=1-w; groove(c,box,.16,.1,.4)
    elif k=='stripe': c.a=np.where(ins,.95,c.a); c.r=np.where(ins,.5,c.r); c.col=np.where(ins[...,None],1.,c.col); groove(c,box,.2,.2,.6)

def paint(L,S,decals,ao,seed=0,dirt_top=26,char=0):
    T1=np.zeros((S,S,4),'f4'); T1[...,:3]=.12; T2=np.zeros((S,S,4),'f4'); T2[...,3]=1; T2[...,2]=.7; NM=np.zeros((S,S,3),'f4'); NM[...,2]=1
    for i in L:
        yy,xx=np.mgrid[0:i.h,0:i.w].astype('f4')
        # pixel centre -> island coords
        if i.rot: t=i.size[1]-(xx-PAD)/i.d; s=(i.h-PAD-1-yy)/i.d
        else: s=(xx-PAD)/i.d; t=(i.h-PAD-1-yy)/i.d
        c=Ctx(); c.mat=i.mat; c.dpx=i.d; shp=s.shape
        col,g,a,r=PAL[i.mat]; c.col=np.ones(shp+(3,))*col; c.g=np.ones(shp)*g; c.a=np.ones(shp)*a; c.r=np.ones(shp)*r; c.h=np.zeros(shp); c.shade=np.ones(shp); c.bare=np.ones(shp)
        tilt=np.zeros(shp+(2,)); edge=np.zeros(shp)
        if i.kind=='flat':
            P=i.o+(s+i.lo[0])[...,None]*i.u+(t+i.lo[1])[...,None]*i.v; N=i.n
            E=[]; ed=np.roll(i.poly,-1,0)-i.poly; ed=ed[np.hypot(*ed.T)>1e-4]; en=np.roll(ed,-1,0); conc=((ed[:,0]*en[:,1]-ed[:,1]*en[:,0])/(np.hypot(*ed.T)*np.hypot(*en.T))).min()<-.03
            for p,q,(nb,cv) in zip(i.poly,np.roll(i.poly,-1,0),i.nb):
                e=q-p; ln=np.linalg.norm(e)
                if ln<1e-4: continue
                e=e/ln; dd=(t-p[1])*e[0]-(s-p[0])*e[1]
                if conc: al=np.clip((s-p[0])*e[0]+(t-p[1])*e[1],0,ln); dd=np.hypot(s-p[0]-al*e[0],t-p[1]-al*e[1])   # L-shaped plate: distance to the edge itself, not to its endless line
                E.append(dd)
                if cv:
                    w=max(min(.42,min(i.size)*.22),.9/i.d); hn=nrm(N+nb); k=(1-sm(0,1,np.clip(dd/w,0,1)))*(1 if cv>0 else .6)
                    along=(s-p[0])*e[0]+(t-p[1])*e[1]; k=k*((along>-w)&(along<ln+w))
                    tilt+=k[...,None]*(np.array([hn@i.u,hn@i.v])/max(hn@N,.35))
                    if cv>0 and nb@N<.96: edge=np.maximum(edge,1-sm(.0,1,np.clip(dd/max(.38,1.2/i.d),0,1)))
            din=np.min(E,0); c.din=din
        else:
            w=i.size[0]/len(i.faces); order=np.argsort([q[:,0].min() for q in i.uv]); k=np.clip((s/w).astype(int),0,len(order)-1); f=s/w-k; v=t/i.size[1]
            def corners(j):
                F,q=i.faces[j],i.uv[j]; x0=q[:,0].min(); 
                def at(a,b): return F.p[np.argmin(np.abs(q[:,0]-(x0+a*w))*(1 if len(q)==4 else .01)+np.abs(q[:,1]-b*i.size[1]))]
                return [at(0,0),at(1,0),at(0,1),at(1,1)]
            CC=np.array([corners(j) for j in order])[k]; f_,v_=f[...,None],v[...,None]
            P=(CC[:,:,0]*(1-f_)+CC[:,:,1]*f_)*(1-v_)+(CC[:,:,2]*(1-f_)+CC[:,:,3]*f_)*v_
            N=np.array([0,.5,0]); din=np.minimum(t,i.size[1]-t); edge=.8*(1-sm(0,.35,np.abs(din)))
        P=P+i.loc                      # piece space
        # canonical space: the left side repeats the right side's plating
        ctr=i.o+i.loc; Pc,Nc=P,np.array(N,float)
        spans=False
        if i.kind=='flat':
            pxs=np.concatenate([f.p[:,0] for f in i.faces])+i.loc[0]
            if pxs.max()<=.01: Pc=P*[-1,1,1]; Nc=Nc*[-1,1,1]; ctr=ctr*[-1,1,1]
            elif abs(pxs.max()+pxs.min())<.05: Pc=np.abs(P)*[1,0,0]+P*[0,1,1]; spans=True
        c.nz=noise(Pc,.9,3); big=noise(Pc,.16,3); fine=noise(Pc,3.1,2)
        rng=np.random.RandomState((abs(int(np.round(ctr[0]*7))*73856093^int(np.round(ctr[1]*7))*19349663^int(np.round(ctr[2]*7))*83492791)+seed)%(2**31))
        if i.mat in FLAT and i.kind=='flat':
            V_=np.array([0,0,1.]) if abs(N[1])>.75 else np.array([0,1.,0]); V_=nrm(V_-Nc*(V_@Nc)); U_=np.cross(V_,Nc)
            ps,pt=Pc@U_,Pc@V_; pts=i.faces[0].p+i.loc
            if Pc is not P and not spans: pts=pts*[-1,1,1]
            if spans: pts=np.abs(pts)*[1,0,0]+pts*[0,1,1]
            qs,qt=pts@U_,pts@V_
            mn=2*i.area/max(sum(np.linalg.norm(x-y) for x,y in zip(i.poly,np.roll(i.poly,-1,0))),1e-6)*2   # mean width
            if i.mat=='grille':
                q=np.sin(pt*2*np.pi/1.9); k=din>.9; c.h=np.where(k,.45*q,0); c.col=np.where(k[...,None],np.array([.09,.095,.10])+.13*np.clip(q,0,1)[...,None],np.array(PAL['armor2'][0])); groove(c,din-.9,.2,.2,.5)
                hot=k&(q<-.55)&(np.abs(ps-(qs.min()+qs.max())/2)<np.ptp(qs)*.22); c.col=np.where(hot[...,None],np.array(PAL['heat'][0]),c.col); c.r=np.where(hot,.9,0); c.a=np.where(hot,.2,0)
            elif i.mat=='line':       # dark trim with a thin light running through it
                q=np.abs(pt-(qt.min()+qt.max())/2); on=sm(.5,.36,q)*sm(1.0,1.2,din+(q<.6)*(np.minimum(ps-qs.min(),qs.max()-ps)>1.6)*9); groove(c,q-.75,.2,.2,.5)
                c.col=lerp(c.col,(1,1,1),on); c.a=.95*on; c.r=.5*on
            elif i.mat=='heatgrille':
                q=np.sin(pt*2*np.pi/1.7); k=din>.9; hot=k&(q<-.1); c.h=np.where(k,.4*q,0); c.col=np.where(hot[...,None],np.array(PAL['heat'][0]),np.array([.15,.155,.165])); c.r=np.where(hot,1,0); c.a=np.where(hot,.12,0); groove(c,din-.9,.2,.2,.5)
            elif mn>3.2 and i.mat!='dark':
                inn=.85 if mn>5 else .55
                if i.area>45:
                    sh,g0,h0=c.shade.copy(),c.g.copy(),c.h.copy()
                    panels(c,ps,pt,(qs.min(),qt.min()),(qs.max(),qt.max()),rng,11 if i.mat!='team' else 15)
                    o=din<inn; c.shade=np.where(o,sh,c.shade); c.g=np.where(o,g0,c.g); c.h=np.where(o,h0,c.h)
                groove(c,din-inn,.15,.15,.32)
            elif i.mat=='dark' and mn>4: groove(c,(ps%3.2)-1.6,.2,.2,.4)
        if i.mat in('glow','glowP','glowR','glowO','glowC','glowB','heat') and i.kind=='strip' and i.size[0]>14:
            k=(s/(i.size[0]/len(i.faces)*2))%1; b_=sm(.02,.12,k)-sm(.88,.98,k); c.col=c.col*(.35+.65*b_)[...,None]; c.r*=.4+.6*b_
        if i.mat=='glow' and i.kind=='strip' and i.size[1]>8:
            k=(t/1.9)%1; b_=sm(.04,.16,k)-sm(.84,.96,k); c.r*=.25+.75*b_; c.a*=.5+.5*b_; c.col=c.col*(.2+.8*b_)[...,None]
        if i.mat=='rail':
            z=P[...,2]; k=((z/2.6)%1); bar=sm(.0,.08,k)-sm(.80,.88,k); c.r*=.35+.65*bar; c.a=c.a*(.55+.45*bar)+.12*(1-bar); c.col=c.col*(.35+.65*bar)[...,None]
        if i.mat=='metal' and i.kind=='strip': c.shade*=1+.05*np.sin(t*9)
        Py=P[...,1]+i.off[1]-i.loc[1]
        if i.kind=='flat':
            for d in decals:
                if d['piece']!=i.piece: continue
                n=d['n']; nn=Nc if d['mir'] else N
                if nn@n<.9: continue
                decal(c,d,Pc if d['mir'] else P)
        # --- weathering, all in object space
        glowing=c.r>.3; paintm=(~glowing)*1.
        c.shade*=1+.030*big+.022*c.nz
        if i.mat in('armor','armor2','team','amber','metal','dark','lug'):
            wear=edge*sm(-.35,.75,c.nz+.45*big)*c.bare; chips=sm(2.35,2.6,noise(Pc,2.2,3)+.35*big)*.6*(i.mat in('armor','armor2','team'))
            w=np.clip(wear*.8+chips,0,1)*paintm; mc=(.74,.75,.76) if i.mat!='lug' else (.46,.44,.42)
            if i.mat=='armor': c.col=lerp(c.col,(.68,.70,.72),wear*.65*paintm); c.col=lerp(c.col,(.24,.25,.26),chips*.8)
            else: c.col=lerp(c.col,mc,w*.75)
            c.a*=1-w*.8*(i.mat=='team'); c.g=c.g*(1-w)+.75*w
        if char:         # burnt out: soot, rust where the paint went, some paint left
            bn=noise(Pc,.075,3)+.45*noise(Pc,.35,2); soot=np.clip(.22+.78*sm(-1.25,.45,bn),0,1)*char; ru=sm(.1,1.3,noise(Pc+31.,.13,3))*(1-.5*soot)
            met=.4+.6*(i.mat!='guts')
            if i.mat.startswith('glow') or i.mat in('rail','heat','line','heatgrille','grille'): c.col=np.mean(c.col,-1,keepdims=True)*.28+.04; c.a*=.1      # lights are dead
            if i.mat=='amber': c.col=c.col*.6
            c.col=lerp(c.col,np.array([.245,.125,.07])*(1+.35*np.clip(c.nz,-1,1))[...,None],ru*.75*met); c.col=lerp(c.col,np.array([.052,.047,.044])*(1+.25*fine)[...,None],soot*.9)
            ash=sm(.9,2.,noise(Pc+77.,.5,3))*.35; c.col=lerp(c.col,(.34,.325,.31),ash)
            c.a*=(1-soot)*(1-.8*ru); c.g*=(1-.8*soot)*(1-.7*ru); c.r*=0; glowing=glowing&False
        A=ao[i.y:i.y+i.h,i.x:i.x+i.w] if i.part.ao else np.ones(shp)*.8
        dirt=(sm(dirt_top,min(3,dirt_top*.12),Py) if dirt_top>0 else 0*Py)*(.42+.22*big)*(i.mat not in('rubber',))*paintm*(0.55 if i.mat in('dark','lug') else 1); dirt=np.clip(dirt+.18*sm(.3,1.6,big)*(1-A)*paintm,0,.75)
        c.col=lerp(c.col,(.36,.30,.23),dirt); c.a*=1-.85*dirt; c.g*=1-.8*dirt
        up=(.80+.20*max(N[1],0)+.06*min(N[1],0)) if i.kind=='flat' else .92        # tops read brighter from the game camera
        k=np.clip(c.shade*(.30+.70*np.clip(A,0,1)**.9)*up,0,1.25)
        k=np.where(glowing,1,k)
        tm=c.a*(~glowing); c.col=np.where(glowing[...,None],c.col,c.col*k[...,None]); c.a=np.where(glowing,c.a,np.clip(c.a*np.minimum(k,1),0,1))
        c.g*=.45+.55*A; c.r=np.where(glowing,c.r,c.r*k)
        # normal
        gy,gx=np.gradient(c.h); n2=np.stack([-gx*i.d,gy*i.d],-1)*.9; tl=tilt
        if i.rot: tl=np.stack([-tilt[...,1],tilt[...,0]],-1)
        n2=np.clip(n2,-1.2,1.2)+tl; n3=np.concatenate([n2,np.ones(shp+(1,))],-1); n3/=np.linalg.norm(n3,axis=-1,keepdims=True)
        R=np.s_[i.y:i.y+i.h,i.x:i.x+i.w]
        T1[R][...,:3]=c.col; T1[R][...,3]=c.a; T2[R][...,0]=c.r; T2[R][...,1]=c.g; T2[R][...,2]=np.clip(.95-1.1*c.g,.3,1); NM[R][:]=n3
    f=lambda x:(np.clip(x,0,1)*255+.5).astype('u1')
    return f(T1),f(T2),f(NM*.5+.5)
