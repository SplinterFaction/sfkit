"""python3 photo.py <set> <map> <spot 0..1> <step> name:kind[:target] ... : in-engine pictures into shots/<set>/<name>_<tag>.png"""
import sys,os,subprocess,glob,re,shutil
S=os.path.expanduser('~/engine/sf-test'); st,mp,spot,step=sys.argv[1:5]; N=[a.split(':') for a in sys.argv[5:]]
views='''views={
 land={a={{id="b",square=true,yaw=35,pitch=30,fill=.9},{id="h",yaw=57,pitch=12,fill=.74}},f={{id="h",yaw=48,pitch=16,fill=.6,sx=-.12}}},
 sea={a={{id="b",square=true,yaw=38,pitch=33,fill=.92},{id="h",yaw=60,pitch=14,fill=.8}},f={{id="h",yaw=50,pitch=20,fill=.66,sx=-.12}}},
 air={a={{id="b",square=true,yaw=35,pitch=42,fill=.92},{id="h",yaw=62,pitch=17,fill=.76}},f={{id="h",yaw=48,pitch=22,fill=.6}}}}'''
off='off={feddeleter=true,cloakingtower=true,largecloakingtower=true,smallshieldgenerator=true,largeshieldgenerator=true}'
open(S+'/data/games/sfhead.sdd/testphoto.lua','w').write('return {face='+os.environ.get('FACE','0')+',spot=%s,step=%s,%s,%s,units={%s}}'%(spot,step,off,views,','.join('{"%s","%s"%s}'%(a[0],a[1],',"%s"'%a[2] if len(a)>2 else '') for a in N)))
t=open(S+'/script_ai.txt').read(); t=re.sub('MapName=.*',f'MapName={mp};',t).replace('SimpleAI','Sandbox'); t=re.sub(r'(\[TEAM0\].*?RGBColor=)[^;]*',r'\g<1>1 0.36 0',t); open(S+'/script_photo.txt','w').write(t)
c=open(S+'/vis.cfg').read(); c=re.sub('XResolutionWindowed = .*','XResolutionWindowed = 1680',c); c=re.sub('YResolutionWindowed = .*','YResolutionWindowed = 946',c); c=re.sub('WindowPos([XY]) = .*',r'WindowPos\1 = 20',c); open(S+'/photo.cfg','w').write(c+'\nWindowBorderless = 1\n')
open(S+'/run_photo.sh','w').write(open(S+'/run_mam.sh').read().replace('script_mam','script_photo').replace('vis.cfg','photo.cfg').replace('timeout 900','timeout 400'))
b=set(glob.glob(S+'/data/screenshots/*')); print(subprocess.run(['bash',S+'/run_photo.sh'],capture_output=True,text=True).stdout.strip())
L=[l for l in open(S+'/data/infolog.txt',errors='replace') if 'PHOTO ' in l or 'PHOTO SHOT' in l]; sh=[l.split('PHOTO SHOT, ')[1].strip().split(', ') for l in L if 'PHOTO SHOT' in l]
new=sorted(set(glob.glob(S+'/data/screenshots/*'))-b,key=os.path.getmtime); print(len(sh),'shots',len(new),'files'); [print(l.split(']')[-1].strip()) for l in L if 'SHOT' not in l]
o=f'{S}/shots/{st}'; os.makedirs(o,exist_ok=True)
for (n,t),f in zip(sh,new): shutil.move(f,f'{o}/{n}_{t}.png')
