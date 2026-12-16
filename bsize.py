import s3o,os,numpy as np
from collections import OrderedDict as O
S=dict(l.split() for l in open('bldlist.txt'))
def bb(f): P=np.concatenate([p['verts'][:,:3]+np.array(q) for p,q,_ in s3o.walk(s3o.load(f)['root']) if len(p['verts'])]); return P.min(0),P.max(0)
M=dict(fission='fissionpowerplant',fusion='fusionpowerplant',coldfusion='coldfusionpowerplant',blackhole='blackholepowerplant',geothermal='geothermalpowerplant',extractor='metalextractor',smallshield='smallshieldgenerator',largeshield='largeshieldgenerator')
for k in S:
    n=M.get(k,k); a,b=bb(f'ref/b_{k}.s3o')
    for c in(n,'fed'+n,'loz'+n):
        f=f'build/{c}/{c}.s3o'
        if os.path.exists(f): l,h=bb(f); print('%-26s orig %4.0f x %4.0f x h%4.0f   new %4.0f x %4.0f x h%4.0f   width ratio %.2f'%(c,*(b-a)[[0,2,1]],*(h-l)[[0,2,1]],max((h-l)[[0,2]])/max((b-a)[[0,2]])))
