"""python3 maidenmake.py [piece ...] : the wreck pieces of the Celestial Maiden -> build/<piece>/ (map features)"""
import sys,types,wreck,maiden
# piece: (section, seed, settings for wreck.wreck, texture size)
big=lambda k,**o:dict(dict(kind='land',chunks=k,hmax=70,spread=1.0,shards=0,drop=0),**o)
P={'maiden_hull1':('hull',3,big(5,maxparts=6),2048),'maiden_hull2':('hull',11,big(3,hmax=95,maxparts=3,calm=2.),2048),
 'maiden_engine':('engine',5,big(3,hmax=90,calm=2.5,maxparts=7),2048),'maiden_bow':('bow',2,big(3,hmax=90,calm=2.,maxparts=5),2048),
 'maiden_bridge':('bridge',4,big(3,hmax=60,calm=2.,maxparts=6),1024),'maiden_spine':('spine',6,big(2,hmax=45,calm=2.,maxparts=5),1024),
 'maiden_tank':('tank',7,big(2,hmax=50,calm=2.,maxparts=5),1024),'maiden_array':('array',8,big(3,hmax=45,calm=2.,maxparts=6),1024),
 'maiden_scrap1':('scrap',1,big(1,hmax=14,spread=1.5,shards=14),512),'maiden_scrap2':('scrap',9,big(2,hmax=14,spread=1.7,shards=16),512),'maiden_scrap3':('scrap',21,big(3,hmax=12,spread=2.,shards=18),512)}
# refinements live in maidenx_<anything>.py: each may hold SECTIONS={name: function} and PIECES={piece: (section, seed, settings, texture size)}
import glob,importlib
SEC={k:getattr(maiden,k) for k in dir(maiden)}
for f in sorted(glob.glob('maidenx_*.py')): x=importlib.import_module(f[:-3]); SEC.update(getattr(x,'SECTIONS',{})); P.update(getattr(x,'PIECES',{}))
if __name__=='__main__':
    for n in sys.argv[1:] or P:
        sec,seed,cfg,S=P[n]; m=types.ModuleType('m_'+n); m.build=SEC[sec]; sys.modules['m_'+n]=m
        try: wreck.make('m_'+n,n,seed,S,**cfg)
        except Exception as e: import traceback; traceback.print_exc(); print('FAIL',n)
