"""wreckship.py <game folder> : copy all finished wrecks into a game folder and write Gamedata/wrecks.lua (sizes + which unit uses whose wreck)"""
import sys,os,glob,shutil,s3o,numpy as np
R=sys.argv[1]; H=os.path.dirname(os.path.abspath(__file__)); T=next(t for t in('UnitTextures','Unittextures') if os.path.isdir(R+'/'+t)); size={}
for d in sorted(glob.glob(H+'/build/*_dead')):
    n=os.path.basename(d)[:-5]; m=s3o.load(f'{d}/{n}_dead.s3o'); V=m['root']['verts'][:,:3]; e=np.ptp(V,0); size[n]=(e[0],m['height'],e[2])
    shutil.copyfile(f'{d}/{n}_dead.s3o',f'{R}/Objects3D/{n}_dead.s3o')
    for s in('_1','_normal'): shutil.copyfile(f'{d}/{n}_dead{s}.dds',f'{R}/{T}/{n}_dead{s}.dds')
shutil.copyfile(H+'/build/wreck_2.dds',f'{R}/{T}/wreck_2.dds')
A=dict(fedengineer='fedengineer_up1',fedengineer_up2='fedengineer_up1',fedengineer_up3='fedengineer_up1',lozengineer='lozengineer_up1',lozengineer_up2='lozengineer_up1',lozengineer_up3='lozengineer_up1',
 fedmetalextractor='fedmetalextractor_up1',lozmetalextractor='lozmetalextractor_up1',neutralinferno='lozinferno',neutraljericho='lozjericho',neutralrazor='lozrazor',airscout='fedswift',airscoutxl='fedswift',fedmenlomk2='fedmenlo',fedbertha='fedguardian',lozintimidator='lozannihilator')
for n in 'blackholepowerplant coldfusionpowerplant condenser fissionpowerplant fusionpowerplant geometalmaker geothermalpowerplant largestorage mediumstorage smallstorage mediumsupplydepot supplydepot researchcenter'.split(): A[n]='fed'+n
A={k:v for k,v in A.items() if k not in size}; assert all(v in size for v in A.values()),A
o='-- Written by sfkit/wreckship.py. size: width, height, length of the wreck models Objects3D/<unit>_dead.s3o. alias: units that leave another unit\'s wreck\nreturn {\n\tsize = {\n'
o+=''.join('\t\t%s = { %d, %.1f, %d },\n'%(k,round(v[0]),v[1],round(v[2])) for k,v in size.items())+'\t},\n\talias = {\n'+''.join('\t\t%s = "%s",\n'%kv for kv in sorted(A.items()))+'\t},\n}\n'
open(R+'/Gamedata/wrecks.lua','w',newline='').write(o.replace('\n','\r\n')); print(len(size),'wrecks',len(A),'aliases')
