"""wreckall.py [unit ...] : make the wrecks of all units (or the named ones) with wreckcfg settings, three at a time"""
import sys,subprocess,json,os
from concurrent.futures import ThreadPoolExecutor
if len(sys.argv)>2 and sys.argv[1]=='-1':
    import wreck,zlib; from wreckcfg import *
    n=sys.argv[2]; m,k,lv=UNITS[n]; c=dict(kind=k,seed=zlib.crc32(n.encode())%1000); c.update(json.load(open('wrecktune/'+n+'.json')) if os.path.exists('wrecktune/'+n+'.json') else {})
    if lv: c['only']=lambda p:not p.startswith('tier') or int(p[4])<=lv
    wreck.make(m,n+'_dead',**c)
else:
    from wreckcfg import UNITS
    def one(n):
        r=subprocess.run([sys.executable,'-W','ignore','wreckall.py','-1',n],capture_output=True,text=True); print(next((l for l in r.stdout.splitlines() if 'high' in l),'FAIL '+n+r.stderr[-400:]),flush=True)
    with ThreadPoolExecutor(4) as ex: list(ex.map(one,sys.argv[1:] or UNITS))
