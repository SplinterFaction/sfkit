"""python3 splitbld.py <game dir> fed<name>|loz<name>: thin unit file that takes everything from the shared unit, with its own model, script and texture"""
import sys
R,n=sys.argv[1:3]; f,b=n[:3],n[3:]
import os
d,w=(('Federation of Kala - Faction 1','Federation'),('Loz Alliance - Faction 2','Loz'))[f=='loz']
p=f'{R}/Units/{d}/Buildings/{n}.lua'; os.makedirs(os.path.dirname(p),exist_ok=True)
s=f'''-- The {w} {b}: own model, everything else comes from the shared unit,
-- so costs and stats are set there for both sides.
local unitDef = VFS.Include("units/Fed and Loz Shared Buildings/{b}.lua")["{b}"]

unitDef.unitname = "{n}"
unitDef.objectname = "{n}.s3o"
unitDef.script = "{n}_lus.lua"
unitDef.customparams.normaltex = "unittextures/{n}_normal.dds"
unitDef.customparams.buckettex = nil

return {{ {n} = unitDef }}
'''
open(p,'w',newline='').write(s.replace('\n','\r\n'))
