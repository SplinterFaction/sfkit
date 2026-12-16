"""png -> dds DXT5 with full mip chain (filtered per channel, so alpha never darkens colour)"""
import struct,io,sys
import numpy as np
from PIL import Image
def save(arr,path,normal=False):
    a=arr.astype('f4'); 
    if a.shape[2]==3: a=np.dstack([a,np.full(a.shape[:2],255,'f4')])
    out=b'';hdr=None;n=0;S=a.shape[0]
    while True:
        b=io.BytesIO(); z=a if a.shape[0]>=4 else np.tile(a,(4//a.shape[0],)*2+(1,)); Image.fromarray((z+.5).clip(0,255).astype('u1'),'RGBA').save(b,'DDS',pixel_format='DXT5'); d=b.getvalue()
        if hdr is None: hdr=bytearray(d[:128])
        out+=d[128:]; n+=1
        if a.shape[0]==1: break      # the chain must go down to 1x1 or the engine shows the unit untextured
        a=(a[::2,::2]+a[1::2,::2]+a[::2,1::2]+a[1::2,1::2])/4
        if normal:
            v=a[...,:3]/127.5-1; v/=np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-6); a[...,:3]=(v+1)*127.5
    struct.pack_into('<I',hdr,8,0x1|0x2|0x4|0x1000|0x20000|0x80000); struct.pack_into('<I',hdr,20,S*S); struct.pack_into('<I',hdr,28,n); struct.pack_into('<I',hdr,108,0x1000|0x400000|0x8)
    open(path,'wb').write(bytes(hdr)+out)
