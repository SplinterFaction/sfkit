"""python3 splitbld.py <game dir> name...: a fed<name>/loz<name> unit file that takes everything from the shared unit, with its own model, script and texture"""
import sys,os
R=sys.argv[1]
for n in sys.argv[2:]:
    for f,d,w in(('fed','Federation of Kala - Faction 1','Federation'),('loz','Loz Alliance - Faction 2','Loz')):
        u=f+n; p=f'{R}/Units/{d}/Buildings/{u}.lua'; os.makedirs(os.path.dirname(p),exist_ok=True)
        s=f'''-- The {w} version of {n}: own model, everything else comes from
-- the shared unit, so costs and stats are set there for both sides.
local unitDef = VFS.Include("units/Fed and Loz Shared Buildings/{n}.lua")["{n}"]

unitDef.unitname = "{u}"
unitDef.objectname = "{u}.s3o"
unitDef.script = "{u}_lus.lua"
unitDef.customparams.normaltex = "unittextures/{u}_normal.dds"
unitDef.customparams.buckettex = nil

return {{ {u} = unitDef }}
'''
        open(p,'w',newline='').write(s.replace('\n','\r\n'))
