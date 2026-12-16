"""python3 fedairfix.py <name> <root y in elmos>: after `AIRLIFT=1 make.py`, put the root piece back at its true height
(and for fedeagle restore the duplicate piece name canardlr)."""
import sys,s3o
n,y=sys.argv[1],float(sys.argv[2]); p=f'build/{n}/{n}.s3o'
m=s3o.load(p); o=m['root']['off']; m['root']['off']=(o[0],y,o[2]); s3o.save(p,m); print(n,'root y',o[1],'->',y)
d=open(p,'rb').read()
if b'canardlx\0' in d: open(p,'wb').write(d.replace(b'canardlx\0',b'canardlr\0')); print('canardlx -> canardlr')
