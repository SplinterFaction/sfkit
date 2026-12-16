"""turret sweep clearance: rotate each turret subtree about y in 5 deg steps and compare against the top height of everything else"""
import sys; sys.path.insert(0,'/home/scarylepoo/sfkit')
import s3o,numpy as np
m=s3o.load('/home/scarylepoo/sfkit/build/lozreaper/lozreaper.s3o')
def pts(p,off):
    v=p['verts'][:,:3]; t=p['tris']
    if not len(t): return np.zeros((0,3))
    A,B,C=v[t[:,0]],v[t[:,1]],v[t[:,2]]; out=[]
    for a in np.linspace(0,1,9):
        for b in np.linspace(0,1-a,max(1,int((1-a)*8)+1)): out.append(A+(B-A)*a+(C-A)*b)
    return np.concatenate(out)+off
P={p['name']:(pts(p,np.array(q)),np.array(q)) for p,q,_ in s3o.walk(m['root'])}
sub={'laserturret1':['laserturret1','laserbarrel1'],'laserturret2':['laserturret2','laserbarrel2'],'railgunturret1':['railgunturret1','railgunbarrel1']}
for tur,names in sub.items():
    piv=P[tur][1]; mov=np.concatenate([P[n][0] for n in names])
    others=[n for n in P if n not in names and len(P[n][0])]
    worst={}
    for a in np.radians(np.arange(0,360,5)):
        c,s=np.cos(a),np.sin(a); q=mov-piv; r=np.stack([q[:,0]*c+q[:,2]*s,q[:,1],-q[:,0]*s+q[:,2]*c],1)+piv
        # for every rest point within 0.4 elmo in xz of a moving point, the moving point must be above it, or the rest point above the moving part (turret below?)
        gm=np.floor(r[:,[0,2]]/.4).astype(int)
        for o in others:
            rest=P[o][0]; g=np.floor(rest[:,[0,2]]/.4).astype(int); H={}; L={}
            for k,y in zip(map(tuple,g),rest[:,1]): H[k]=max(H.get(k,-9),y); L[k]=min(L.get(k,99),y)
            for k,y in zip(map(tuple,gm),r[:,1]):
                if k in H and L[k]+.05<y<H[k]-.05:
                    d=min(H[k]-y,y-L[k])
                    if d>worst.get(o,(0,))[0]: worst[o]=(round(d,2),round(np.degrees(a)),k,round(y,1))
    print(tur,'penetrations (depth elmo, angle, cell, y):',worst)
