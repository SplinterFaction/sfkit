import os,io; from PIL import Image; import picfin as P
R="/mnt/f/Forboding Angel/splinterfaction/"
C=dict(l.split() for l in '''fedak f1
fedbear f2
fedcobra f3
fedcolossus f3
fedcommander f1
fedcommander_up1 f1
fedcommander_up2 f2
fedcommander_up3 f2
fedcommander_up4 f1
fedcondor f2
fedconqueror f2
fedcrasher f1
fedcrusader f1
fedeagle f1
fedequalizer f1
fedgoliath f2
feddominator f2
fedharbinger f1
fedhawk f1
fedimmolator f2
fedjavelin f2
fedjuggernaut f2
fedmenlo f2
fedphalanx f2
fedpiranha f1
fedstinger f3
fedstorm f3
fedstriker f1
lozannihilator f1
lozcauterizer f1
lozcommander f1
lozcommander_up1 f1
lozcommander_up2 f3
lozcommander_up3 f1
lozcommander_up4 f1
lozdiamondback f1
lozemperorscorpion f1
lozenforcer f1
lozexecutioner f2
lozflashpoint f1
lozhornet f1
lozlocust f1
lozleviathan f2
lozmammoth f1
lozpulverizer f3
lozrazor f1
lozroach f1
lozscorpion f1
lozsilverback f2
lozsnake f1
loztitan f1
lozwarlord f2'''.splitlines())
PRE={'lozpulverizer':'re','lozcommander_up2':'re'}
def src(n,t):
    for d in ([PRE[n]] if n in PRE else [])+['re2','re','all']:
        f=f'shots/{d}/{n}_{t}.png'
        if os.path.exists(f) and not(d=='re2' and n=='lozdiamondback' and t=='ab'): return f
    raise SystemExit((n,t))
N=sorted({f.rsplit('_',1)[0] for d in('all','re','re2') for f in os.listdir('shots/'+d)}-{'lozflea'}); paths=[]; H=[];B=[]
for n in N:
    b=P.build(src(n,'ab')); h=P.hero(src(n,C.get(n,'a')+'h')); B.append(b);H.append(h)
    b.save(R+f'Unitpics/{n}.png',optimize=True); o=io.BytesIO(); b.convert('RGBA').save(R+f'Unitpics/dds/{n}.dds','DDS',pixel_format='DXT5'); h.save(R+f'unitpics-hero/{n}-hero.png',optimize=True)
    paths+=[f'Unitpics/{n}.png',f'Unitpics/dds/{n}.dds',f'unitpics-hero/{n}-hero.png']
open('picpaths.txt','w').write('\n'.join(paths)+'\n'); print(len(N))
s=Image.new('RGB',(14*146+2,-(-len(N)//14)*146+2)); [s.paste(b.resize((144,144),Image.LANCZOS),(i%14*146+2,i//14*146+2)) for i,b in enumerate(B)]; s.save(os.path.expanduser('~/sfkit/out/all-build-pictures.png'))
s=Image.new('RGB',(9*232+2,-(-len(N)//9)*132+2)); [s.paste(b.resize((230,130),Image.LANCZOS),(i%9*232+2,i//9*132+2)) for i,b in enumerate(H)]; s.save(os.path.expanduser('~/sfkit/out/all-hero-pictures.png'))
