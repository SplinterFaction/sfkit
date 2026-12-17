"""blender: which triangles of an s3o can never be seen from above? -> .npy mask per triangle, 1 = visible"""
import bpy,sys,os,math
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
import s3o,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
a=sys.argv[sys.argv.index('--')+1:]; m=s3o.load(os.path.join(here,a[0])); p=m['root']; v=p['verts'][:,:3]; t=p['tris']
B=BVHTree.FromPolygons([tuple(x) for x in v.tolist()],[tuple(x) for x in t.tolist()],epsilon=0.)
D=[Vector((math.cos(k*2.4)*math.cos(e),math.sin(e),math.sin(k*2.4)*math.cos(e))) for k,e in enumerate(np.radians([88,75,68,60,55,50,45,42,38,35,32,28,25,22,18,15,50,62,40,30]))]
out=np.zeros(len(t),'u1'); W=[(1/3,1/3,1/3),(.8,.1,.1),(.1,.8,.1),(.1,.1,.8),(.45,.45,.1),(.1,.45,.45),(.45,.1,.45)]
for i,(x,y,z) in enumerate(t):
    A,b,c=v[x],v[y],v[z]; n=np.cross(b-A,c-A); l=np.linalg.norm(n)
    if l<1e-7: continue
    n/=l; N=Vector(n.tolist())
    for w in W:
        P=A*w[0]+b*w[1]+c*w[2]
        if P[1]<-.05: continue
        o=Vector((P+n*.02).tolist())
        if any(d.dot(N)>.03 and B.ray_cast(o,d)[0] is None for d in D): out[i]=1; break
np.save(os.path.join(here,a[1]),out)
