"""python3 make.py <unit module> [sheet size]: model + textures into build/<name>/"""
import sys,os,importlib,subprocess,time
from paint import *
mod=sys.argv[1]; S=int(sys.argv[2]) if len(sys.argv)>2 else 2048; t=time.time()
u=importlib.import_module(mod).build(); nm=u['name']; PAL.update(u.get('palette',{})); os.makedirs('build/'+nm,exist_ok=True); b='build/'+nm+'/'
L,use=islands(u['root']); print(len(L),'islands'); pack(L,S)
tex=(nm+'_1.dds',nm+'_2.dds'); m=export(u['root'],use,S,b+nm+'.s3o',u,tex); print('verts %d tris %d'%s3o.stats(m))
seen=set(); bk=[]                       # bake each texture space once, on the first piece that uses it
for pn,LL,at in use:
    if LL and LL[0].part.ao and id(LL[0].part) not in seen:
        seen.add(id(LL[0].part)); pn in bk or bk.append(pn)
subprocess.run(['./blend.sh','bake_ao.py',b+nm+'.s3o',b+'ao.png',str(S),str(16*u.get('scale',1.)),','.join(bk),'0' if u.get('dirt_top',26)>0 else '-200'],check=True)
ao=np.array(Image.open(b+'ao.png').convert('L'))/255.; ao=ndi.gaussian_filter(ao,.7)
a,bb,n=paint(L,S,u['decals'],ao,dirt_top=u.get('dirt_top',26))
Image.fromarray(a).save(b+nm+'_1.png'); Image.fromarray(a[...,:3]).save(b+nm+'_1rgb.png'); Image.fromarray(a[...,3]).save(b+nm+'_1a.png'); Image.fromarray(bb).save(b+nm+'_2.png'); Image.fromarray(n).save(b+nm+'_n.png')
print('done in %.0fs'%(time.time()-t))
import dds
dds.save(a,b+nm+'_1.dds'); dds.save(bb,b+nm+'_2.dds'); dds.save(n,b+nm+'_normal.dds',True)
