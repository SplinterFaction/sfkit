"""Read and write Spring .s3o models. Tree node: dict(name, off, verts Nx8 [pos,nrm,uv], tris Mx3, children)."""
import struct
import numpy as np

def _cs(d,o): return d[o:d.index(b'\0',o)].decode('latin1') if o else ''

def load(path):
    d=open(path,'rb').read()
    _,ver,rad,h,mx,my,mz,root,col,t1,t2=struct.unpack_from('<12sI5f4I',d,0)
    def piece(o):
        no,nc,co,nv,vo,vt,pt,ni,io,cd,x,y,z=struct.unpack_from('<10I3f',d,o)
        v=np.frombuffer(d,'<f4',nv*8,vo).reshape(-1,8).copy() if nv else np.zeros((0,8),'f4')
        i=np.frombuffer(d,'<u4',ni,io).astype(int) if ni else np.zeros(0,int)
        if pt==0: t=i.reshape(-1,3)
        elif pt==2: q=i.reshape(-1,4); t=np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]])
        else: raise ValueError('strips not supported')
        return dict(name=_cs(d,no),off=(x,y,z),verts=v,tris=t,
                    children=[piece(struct.unpack_from('<I',d,co+4*k)[0]) for k in range(nc)])
    return dict(radius=rad,height=h,mid=(mx,my,mz),tex1=_cs(d,t1),tex2=_cs(d,t2),root=piece(root))

def save(path,m):
    b=bytearray(52)
    def put(x):
        while len(b)%4: b.append(0)
        o=len(b); b.extend(x); return o
    def st(s): return put(s.encode()+b'\0')
    def piece(p,parent):
        me=put(bytes(52)); n=st(p['name'])
        v=np.asarray(p['verts'],'<f4'); t=np.asarray(p['tris'],'<u4').reshape(-1)
        vo=put(v.tobytes()) if len(v) else 0
        io=put(t.tobytes()) if len(t) else 0
        ch=[piece(c,me) for c in p['children']]
        co=put(struct.pack('<%dI'%len(ch),*ch)) if ch else 0
        struct.pack_into('<10I3f',b,me,n,len(ch),co,len(v),vo,0,0,len(t),io,0,*p['off'])
        return me
    root=piece(m['root'],0)
    t1,t2=st(m['tex1']),st(m['tex2'])
    struct.pack_into('<12sI5f4I',b,0,b'Spring unit\0',0,m['radius'],m['height'],*m['mid'],root,0,t1,t2)
    open(path,'wb').write(b)

def walk(p,off=(0,0,0),depth=0):
    o=tuple(a+b for a,b in zip(off,p['off']))
    yield p,o,depth
    for c in p['children']: yield from walk(c,o,depth+1)

def stats(m):
    nv=nt=0
    for p,o,d in walk(m['root']): nv+=len(p['verts']); nt+=len(p['tris'])
    return nv,nt
