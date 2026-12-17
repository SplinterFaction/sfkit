"""python3 wreck.py <unit module> [seed] : blasted-apart wreck of a unit, made from its own model -> build/<name>_dead/
The hull breaks into hollow torn chunks, guns, legs and wheels come off, everything settles low and partly sunk, with gaps between.
A module may hold WRECK=dict(...) to tune its wreck; wreckcfg.py holds the same for all units, and the list of what to make.
kind: land (default), building, air (debris field), ship (few big pieces, meant for the sea floor)"""
import sys,os,importlib,subprocess
from paint import *
import paint as PT
from scipy.spatial import ConvexHull
RIGID=('wheel','spin','track')
def rparts(root,only=None):
    """[(piece name, parts in unit space, rigid)]. Rigid ones (wheels) stay whole and share texture space with their twins"""
    out=[]
    def rec(pc,off):
        off=np.add(off,pc.off); one=[]; many={}
        if only and not only(pc.name): return
        rigid=any(k in pc.name.lower() for k in RIGID)
        for part,ats in pc.items:
            for k,a in enumerate(ats):
                o=off+np.array(a,float); q=part.xf(None,o); q.ao=True; q.src=(part,o); (one if len(ats)==1 else many.setdefault((k,len(ats)),[])).append(q)
        if rigid and many:
            for v in many.values(): out.append((pc.name,v,True))
            if one: out.append((pc.name,one,True))
        else:
            for v in many.values(): one+=v
            if one: out.append((pc.name,one,rigid))
        for c in pc.children: rec(c,off)
    rec(root,(0,0,0)); return out
pts=lambda P:np.concatenate([f.p for q in P for f in q.faces])
def area3(p): return np.linalg.norm(sum(np.cross(p[i]-p[0],p[i+1]-p[0]) for i in range(1,len(p)-1)))/2
def clip(p,n,d,tag):
    """keep n.x<=d of a polygon; tag marks the edges (by their first point) that lie on the cut"""
    s=p@n-d; o=[];t=[]
    for i in range(len(p)):
        j=(i+1)%len(p); a,b=s[i]<=0,s[j]<=0
        if a: o.append(p[i]); t.append(tag[i])
        if a!=b: o.append(p[i]+(p[j]-p[i])*(s[i]/(s[i]-s[j]))); t.append(tag[i] if b else True)
    O=[];T=[]
    for i in range(len(o)):
        if np.linalg.norm(o[i]-o[(i+1)%len(o)])>.05: O.append(o[i]);T.append(t[i])
    return (np.array(O),T) if len(O)>2 else (None,None)
def inner(p,mat='guts'): f=Face(p,mat); f.sw='guts' if mat=='guts' else 'rim'; return f
def tear(f,planes,rng,thick,rag,step,again=False):
    """face cut to a cell: outer face, inner skin, torn rim"""
    p,t=f.p,[False]*len(f.p)
    for n,d in planes:
        p,t=clip(p,n,d,t)
        if p is None: return []
    sz=np.sqrt(max(1e-6,area3(p)))
    if sz<step*.35: return []
    if f.sw: return [inner(p,f.mat)]
    if not any(t): q,cut=p,t
    else:
        q=[];cut=[]; m=p.mean(0)
        for i in range(len(p)):
            a,b=p[i],p[(i+1)%len(p)]; q.append(a); cut.append(t[i]); L=np.linalg.norm(b-a)
            if t[i] and L>step*.85:
                k=int(np.clip(L/step,1,7)); w=nrm(np.cross(f.n,b-a)); w=w if w@(m-a)>0 else -w
                for j in range(1,k+1): q.append(a+(b-a)*(j+rng.uniform(-.28,.28))/(k+1)+w*min(rag,.3*sz)*rng.choice([0,.25,.6,1.])); cut.append(True)
        q=np.array(q)
    out=[Face(q,f.mat)]
    if out[0].n@f.n<.5: q,cut=p,t; out=[Face(p,f.mat)]
    if out[0].n@f.n<.5: return []
    if not thick: return out
    if not again: out.append(inner((q-f.n*thick)[::-1]))
    for i in range(len(q)):
        if cut[i]:
            a,b=q[i],q[(i+1)%len(q)]
            if np.linalg.norm(a-b)>step*.3: out.append(inner([b,a,a-f.n*thick,b-f.n*thick],'metal'))
    return out
def pick(P,k,rng,w=(1,1.5,1)):
    """k well spread points near the surface of a cloud"""
    C=P[rng.randint(0,len(P),90)]*.75+P[rng.randint(0,len(P),90)]*.25; S=[C[0]]
    while len(S)<k: d=np.min([np.linalg.norm((C-s)*w,axis=1) for s in S],0); S.append(C[np.argmax(d*rng.uniform(.75,1,90))])
    return np.array(S)
def shatter(parts,k,rng,small,thick,rag,step,S=None):
    if k<2 and S is None: return [parts]
    if S is None: S=pick(pts(parts),k,rng)
    out=[[] for _ in S]
    pl=[[(nrm(b-a),nrm(b-a)@((a+b)/2)) for j,b in enumerate(S) if j!=i and np.linalg.norm(a-b)>1e-3] for i,a in enumerate(S)]
    for q in parts:
        P=pts([q]); ext=np.ptp(P,0)
        if max(ext)<small: out[int(np.argmin(np.linalg.norm(S-P.mean(0),axis=1)))].append(q); continue
        th=thick if min(ext)>4*thick or getattr(q,'torn',0) else 0
        for i in range(len(S)):
            if any((P@n>d).all() for n,d in pl[i]): continue
            if all((P@n<=d).all() for n,d in pl[i]): out[i].append(q); continue
            F=[g for f in q.faces for g in tear(f,pl[i],rng,th,rag if th else rag*.3,step,getattr(q,'torn',0))]
            if not th:                                                         # thin or solid bar: close the break
                c=np.array([x for f in F for x in f.p]).reshape(-1,3)
                for n,d in pl[i]:
                    e=c[np.abs(c@n-d)<.02]
                    if len(e)>2:
                        u=nrm(np.cross(n,[.3,.9,.2])); v=np.cross(n,u)
                        try: h=e[ConvexHull(np.stack([e@u,e@v],1)).vertices]
                        except Exception: continue
                        F.append(inner(h if pnormal(h)@n>0 else h[::-1]))
            if F: z=Part(F); z.torn=th; out[i].append(z)
    return [o for o in out if o]
SLIM={}
def slim(F):
    """tread lug without its end faces"""
    if id(F) not in SLIM: SLIM[id(F)]=sorted(F,key=lambda f:-area3(f.p))[:3] if F[0].mat=='lug' and len(F)==5 else F
    return SLIM[id(F)]
def rrot(rng): w,x,y,z=nrm(rng.normal(size=4)); return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def settle(P,rng,calm,tilt=28):
    """an attitude in which the chunk lies low; calm = how much it keeps its old one"""
    if len(P)>400: P=P[rng.choice(len(P),400,False)]
    C=P-P.mean(0); best=None
    for k in range(240):
        R=rot('y',rng.uniform(-40,40))@rot('x',rng.uniform(-tilt,tilt))@rot('z',rng.uniform(-tilt,tilt)) if k<110 else rrot(rng)
        h=np.ptp(C@R.T[:,1]); s=h+calm*np.arccos(np.clip((np.trace(R)-1)/2,-1,1))/np.pi+rng.uniform(0,.12)*h
        if best is None or s<best[0]: best=(s,R)
    return best[1]
def size(parts): return sum(area3(f.p) for q in parts for f in q.faces)
def wreck(u,name,seed=1,kind='land',chunks=None,hmax=None,spread=None,drop=.2,small=None,wheels=.65,only=None,shards=14,calm=1.,maxparts=None):
    """chunks: into how many pieces the hull breaks; hmax: elmos, nothing stands higher; spread: 1 = pieces stay where they were"""
    rng=np.random.RandomState(seed); SC=u['scale']; R0=rparts(u['root'],only); allP=pts([q for _,v,_ in R0 for q in v]); lo,hi=allP.min(0),allP.max(0); mid=(lo+hi)/2; ext=(hi-lo)*SC
    E=np.sqrt(ext[0]*ext[2]); ship=kind=='ship'; bld=kind=='building'
    hmax=hmax or (999 if ship else float(np.clip(2.4+.054*E,3.2,10))); spread=spread or dict(land=1.2,building=1.08,air=1.4,ship=1.0)[kind]; H=hmax/SC
    if bld:                                                                                 # the foundation cracks but stays
        F=[]; N=[]; lim=lo[1]+max(.14*(hi-lo)[1],5/SC)
        for pn,v,rg in R0:
            f=[q for q in v if not rg and pts([q])[:,1].max()<lim and np.sort(np.ptp(pts([q]),0)[[0,2]])[0]*SC>.4*E]; w=[q for q in v if not any(q is x for x in f)]; F+=f
            if w: N.append((pn,w,rg))
        R0=N+([('foundation',F,False)] if F else [])
    g=np.clip(E/70,.45,2.2)                                                              # how coarse the breakage is
    small=(small or 6.*g)/SC; thick=.5*np.clip(g,.7,1.6)/SC; rag=2.*g/SC; step=(2.5 if not ship else 3.2)*g*1.1/SC
    sz=[size(v) for _,v,_ in R0]; tot=sum(s for s,(_,_,r) in zip(sz,R0) if not r) or 1
    K=chunks or (int(np.clip(round(2.5+ext[0]*ext[2]/(420*max(g,.8)**1.6)),4,17)) if not ship else 4)
    G=[]; big=int(np.argmax([0 if r else s for s,(_,_,r) in zip(sz,R0)]))
    if ship:                                                                                # cut across the length, all pieces of the ship together
        v=[q for _,w,_ in R0 for q in w]; Z=np.linspace(lo[2],hi[2],K+1); S=np.array([[mid[0]+rng.uniform(-.25,.25)*(hi-lo)[0],mid[1]+rng.uniform(-.3,.3)*(hi-lo)[1],(a+b)/2+rng.uniform(-.12,.12)*(b-a)] for a,b in zip(Z,Z[1:])])
        G=[('hull',c,0.) for c in shatter(v,K,rng,small*1.2,thick,rag*1.4,step,S)]
    else:
        for i,(pn,v,rigid) in enumerate(R0):
            e=np.ptp(pts(v),0)
            if rigid:
                if rng.rand()<wheels: G.append((pn,v,9.*g))
                continue
            k=K if i==big else int(round(K*sz[i]/tot*.9)); k=max(k,2 if max(e)*SC>15*g else 1); cs=shatter(v,k,rng,small if i==big else small*.8,thick,rag,step); cs.sort(key=lambda c:-size(c))
            if pn=='foundation': cs=shatter(v,int(np.clip(round(E/22),3,7)),rng,small,thick,rag,step)
            if len(cs)>5: cs=cs[:max(1,int(round(len(cs)*(1-drop))))]
            G+=[(pn,c,(16. if i==big else 4.)*g*calm*(1.7 if bld else 1.25)*(9 if pn=='foundation' else 1)) for c in cs]
    if not ship:                                                                            # too bulky to lie low: break it again instead of burying it
        for _ in range(3):
            N=[]
            for pn,c,cm in G:
                P=pts(c); h=np.ptp(((P-P.mean(0))@settle(P,rng,cm/SC*.6).T)[:,1])
                if cm!=9.*g and pn!='foundation' and h>(2.1 if bld else 3.)*H and np.sort(np.ptp(P,0))[2]*SC>9*g: N+=[(pn,x,cm) for x in shatter(c,int(np.clip(np.ceil(h/(1.9*H)),2,3)),rng,small*.7,thick,rag,step)]
                else: N.append((pn,c,cm))
            G=N
    G=[x for x in G if np.sort(np.ptp(pts(x[1]),0))[1]*SC>.9*g]; G.sort(key=lambda x:-np.prod(np.sort(np.ptp(pts(x[1]),0))[1:])); G=G[:maxparts or (64 if bld else 44)]
    grid={}; cell=1.*max(g,.6)/SC; out=[]; twins={}
    for pn,c,cm in G:
        P=pts(c); m=P.mean(0)
        if ship:
            R=rot('y',rng.uniform(-9,9))@rot('x',rng.uniform(-9,9))@rot('z',rng.choice([-1,1])*rng.uniform(8,24)); Q=(P-m)@R.T
            t=np.array([m[0]+rng.uniform(-.1,.1)*(hi-lo)[0],-Q[:,1].min()-.22*np.ptp(Q[:,1]),mid[2]+(m[2]-mid[2])*1.22])-R@m
        else:
            slab=pn=='foundation' or bld and P[:,1].max()<lo[1]+.16*(hi-lo)[1]+4/SC and np.ptp(P,0)[1]<.5*np.ptp(P,0)[[0,2]].max(); R=rot('y',rng.uniform(-9,9))@rot('x',rng.uniform(-5,5))@rot('z',rng.uniform(-5,5)) if slab else settle(P,rng,cm/SC*.6,28); Q=(P-m)@R.T; h=np.ptp(Q[:,1]); sink=max(rng.uniform(.08,.2)*h,h-H)
            try: hu=Q[ConvexHull(Q[:,[0,2]]).vertices][:,[0,2]]
            except Exception: continue
            if area2(hu)<0: hu=hu[::-1]
            xs=np.arange(hu[:,0].min(),hu[:,0].max()+cell,cell); zs=np.arange(hu[:,1].min(),hu[:,1].max()+cell,cell); gx=np.array([(x,z) for x in xs for z in zs])
            ok=np.all([(b-a)[0]*(gx[:,1]-a[1])-(b-a)[1]*(gx[:,0]-a[0])>=-1e-6 for a,b in zip(hu,np.roll(hu,-1,0))],0); gx=gx[ok] if ok.any() else np.zeros((1,2))
            w=(m-mid)[[0,2]]*(1.02 if slab else spread)+rng.normal(0,(.5 if slab else 1.5)*g/SC,2); best=None
            for r in np.arange(0,42*g,1.3*g)/SC:
                for a in rng.uniform(0,2*np.pi,1 if r==0 else 8):
                    c0=w+r*np.array([np.cos(a),np.sin(a)]); cells=np.round((gx+c0)/cell).astype(int); ov=np.mean([tuple(x) in grid for x in cells]); s=ov*30*g+(r+.10*np.linalg.norm(c0))*SC
                    if best is None or s<best[0]: best=(s,c0,cells)
                if best[0]<r*SC: break
            if slab: best=(0,w,np.round((gx+w)/cell).astype(int))
            else:
                for x in best[2]: grid[tuple(x)]=1
            t=np.array([best[1][0],-Q[:,1].min()-sink,best[1][1]])-R@m
            if bld or kind!='x': t[[0,2]]+=0
        for q in c:
            if hasattr(q,'src') and any(k in pn.lower() for k in RIGID):                      # twin wheels share texture
                z=Part(slim(q.src[0].faces),False,q.density*.8); z.tw=id(q.src[0]); z.pose=(R,t+R@q.src[1])
            else:
                y=lambda f:(f.p@R.T+t)[:,1]; z=Part([f for f in q.faces if f.grp is not None or (y(f).max()>.1/SC and (R@f.n)[1]>-.9)],True,q.density); z.pose=(R,t)
            if z.faces: out.append(z)
    if not ship:
        for k in range(shards):
            a=rng.uniform(0,2*np.pi); d=rng.uniform(.25,1.1)*spread/1.1; s=rng.uniform(.8,2.2)*g/SC; n=rng.randint(3,6); an=np.sort(rng.uniform(0,2*np.pi,n))
            if np.max(np.diff(np.append(an,an[0]+2*np.pi)))>3.: continue
            p=[(np.cos(x)*s*rng.uniform(.6,1.3),np.sin(x)*s) for x in an]; th=.35*g/SC; q=loft([[(x,0,z) for x,z in p],[(x,th,z) for x,z in p]],lambda n,c:rng.choice(['armor','armor2','team']) if abs(n[1])>.5 else 'metal',(False,True))
            q.pose=(rot('y',rng.uniform(0,360))@rot('x',rng.uniform(-22,22))@rot('z',rng.uniform(-22,22)),np.array([np.cos(a)*d*(hi-lo)[0]/2,.25*g/SC,np.sin(a)*d*(hi-lo)[2]/2])); out.append(q)
    V_=np.concatenate([f.p@z.pose[0].T+z.pose[1] for z in out for f in z.faces])*SC
    if not ship: V_=V_[V_[:,1]>-1]
    return dict(root=out,name=name,radius=float(np.linalg.norm(V_[:,[0,2]],axis=1).max()),height=float(V_[:,1].max()),mid=(0,float(V_[:,1].max())/2,0),scale=SC,palette=u.get('palette',{}),info='%-26s %3.0fx%-3.0f high %4.1f  %2d chunks'%(name,np.ptp(V_[:,0]),np.ptp(V_[:,2]),V_[:,1].max(),len(G)))
def assemble(parts,S0):
    base=Piece('base',(0,0,0)); k=S0
    sw={'guts':Part([Face([(0,0,0),(0,0,k),(k,0,k),(k,0,0)],'guts')],False),'rim':Part([Face([(0,0,0),(0,0,k*.4),(k*.4,0,k*.4),(k*.4,0,0)],'metal')],False)}
    for p in sw.values(): p.pose=(np.eye(3),np.zeros(3))
    for p in parts: base.add(p)
    L,use=islands(base); X=Piece('sw',(0,0,0)); [X.add(p) for p in sw.values()]; l2,_=islands(X); SW['guts'],SW['rim']=l2
    first={}; out=[]; U=[]                                     # twins point at the first one's islands
    for i in L:
        tw=getattr(i.part,'tw',None)
        if tw is None or first.setdefault(tw,i.part) is i.part: out.append(i)
    keep={id(i.part) for i in out}; by={}
    for i in out: by.setdefault(id(i.part),[]).append(i)
    for n,LL,at in use:
        if LL: U.append((n,LL,at,getattr(LL[0].part,'pose',None),getattr(LL[0].part,'tw',None)))
    return base,out+l2,U,{k:by[id(p)] for k,p in first.items()}
def export_wreck(U,tw,S,path,m,tex):
    k=m['scale']; V=[];T=[]; src=[]
    for n,LL,at,po,w in U:
        for j,i in enumerate(LL):
            g=i if w is None else tw[w][j]
            for a,(f,q) in enumerate(zip(i.faces,(g.uv if g is not i else i.uv))):
                px=(swat(i,q) if i.sw else topx(g,q))/S; px[:,1]=1-px[:,1]; b=len(V)
                for c,p in enumerate(f.p): V.append(np.concatenate([(po[0]@(p+at)+po[1])*k,po[0]@(f.n if f.cn is None else f.cn[c]),px[c]]))
                t=[(0,1,2)] if len(f.p)==3 else (earclip(i.poly) if i.kind=='flat' else [(0,1,2),(0,2,3)])
                T+=[tuple(b+x for x in y) for y in t]; src+=[(i,a)]*len(t)
    V=np.array(V); T=np.array(T); V[:,6]=(np.floor(V[:,6]*16384)+.96)/16384
    save=lambda v,t:s3o.save(path,dict(radius=m['radius'],height=m['height'],mid=m['mid'],tex1=tex[0],tex2=tex[1],root=dict(name='base',off=(0,0,0),verts=v,tris=t,children=[])))
    def weld(T):
        v=V[T.ravel()]; _,a,inv=np.unique(np.round(v,5),axis=0,return_index=True,return_inverse=True); t=inv.ravel().reshape(-1,3); t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]; return v[a],t
    return V,T,src,save,weld
def make(mod,name,seed=1,S=None,**cfg):
    M=importlib.import_module(mod); u0=M.build(); u0.setdefault('scale',1.); PAL0=dict(PAL); PAL.update(u0.get('palette',{})); u=wreck(u0,name,seed,**dict(getattr(M,'WRECK',{}),**cfg))
    b=f'build/{name}/'; os.makedirs(b,exist_ok=True); tex=(name+'_1.dds','wreck_2.dds'); S=S or (512 if u['radius']<30 else 1024)
    # 1: throw away what can never be seen
    base,L,U,tw=assemble(u['root'],12./u['scale'])
    for i in L: i.x=i.y=0; i.w=i.h=4; i.rot=False; i.d=1.
    V,T,src,save,weld=export_wreck(U,tw,S,b+'raw.s3o',u,tex); save(V,T)
    subprocess.run(['./blend.sh','hidden.py',b+'raw.s3o',b+'vis.npy'],check=True,stdout=subprocess.DEVNULL); vis=np.load(b+'vis.npy'); seen={}
    for (i,a),x in zip(src,vis): seen[(id(i),a)]=seen.get((id(i),a),0)|int(x)
    for n,LL,at,po,w in U:
        if w is None:
            p=LL[0].part; bad={id(i.faces[a]) for i in LL for a in range(len(i.faces)) if not seen.get((id(i),a))}
            # unrolled strips lose only what is hidden; the strip itself stays whole for painting
            p.faces=[f for f in p.faces if id(f) not in bad or f.grp is not None and any(id(g) not in bad for g in p.faces if g.grp==f.grp)]
            p.bad=bad
    base,L,U,tw=assemble([p for p in u['root'] if p.faces],12./u['scale']); pack(L,S); V,T,src,save,weld=export_wreck(U,tw,S,b+name+'.s3o',u,tex)
    subprocess.run(['true']); save(V,T); subprocess.run(['./blend.sh','hidden.py',b+name+'.s3o',b+'vis.npy'],check=True,stdout=subprocess.DEVNULL); v,t=weld(T[np.load(b+'vis.npy')>0]); save(v,t)
    subprocess.run(['./blend.sh','bake_ao.py',b+name+'.s3o',b+'ao.png',str(S),str(10*np.clip(u['radius']/50,.5,2)),'base','0'],check=True,stdout=subprocess.DEVNULL)
    ao=ndi.gaussian_filter(np.array(Image.open(b+'ao.png').convert('L'))/255.,.7); a,bb,n=paint(L,S,[],ao,dirt_top=0,char=.86 if cfg.get('kind')=='building' else 1.)
    bb=np.zeros_like(bb); bb[...,1]=20; bb[...,2]=205; bb[...,3]=255
    for x,y in((a,'_1'),(a[...,:3],'_1rgb'),(a[...,3],'_1a'),(bb,'_2'),(n,'_n')): Image.fromarray(x).save(b+name+y+'.png')
    import dds
    dds.save(a,b+name+'_1.dds'); n2=np.array(Image.fromarray(n[...,:3]).resize((S//2,S//2),Image.BOX)); dds.save(n2,b+name+'_normal.dds',True)
    if not os.path.exists('build/wreck_2.dds'): dds.save(np.tile(bb[:1,:1],(16,16,1)),'build/wreck_2.dds')
    PAL.clear(); PAL.update(PAL0); print(u['info'],' tris %d (before culling %d) tex %d'%(len(t),len(T),S),flush=True)
if __name__=='__main__': make(sys.argv[1],importlib.import_module(sys.argv[1]).build()['name']+'_dead',int(sys.argv[2]) if len(sys.argv)>2 else 1)
