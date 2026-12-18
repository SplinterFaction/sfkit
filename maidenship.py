"""maidenship.py <game folder> : install the Celestial Maiden wreck pieces as map features
(models, textures, and Features/Celestial Maiden/celestialmaiden.lua with one feature per piece)"""
import sys,os,glob,shutil,s3o,numpy as np
R=sys.argv[1]; H=os.path.dirname(os.path.abspath(__file__)); T=next(t for t in('UnitTextures','Unittextures') if os.path.isdir(R+'/'+t))
# piece: (what the player reads, does it block movement)
D={'maiden_hull1':('Hull section',True),'maiden_hull2':('Hull section',True),'maiden_engine':('Engine block',True),'maiden_bow':('Prow',True),
 'maiden_bridge':('Observation deck',True),'maiden_spine':('Keel truss',True),'maiden_tank':('Reaction mass tanks',True),'maiden_array':('Antenna array',False),
 'maiden_scrap1':('Scattered wreckage',False),'maiden_scrap2':('Scattered wreckage',False),'maiden_scrap3':('Scattered wreckage',False),'maiden_recorder':('Flight recorder',False)}
rows=[]
for n,(desc,block) in D.items():
    d=f'{H}/build/{n}'
    if not os.path.exists(f'{d}/{n}.s3o'): print('missing',n); continue
    m=s3o.load(f'{d}/{n}.s3o'); V=m['root']['verts'][:,:3]; e=np.ptp(V,0); shutil.copyfile(f'{d}/{n}.s3o',f'{R}/Objects3D/{n}.s3o')
    for s in('_1','_2','_normal'):
        if os.path.exists(f'{d}/{n}{s}.dds'): shutil.copyfile(f'{d}/{n}{s}.dds',f'{R}/{T}/{n}{s}.dds')
    rows.append('\t%-16s = { "%s", %d, %d, %d, %s },\n'%(n,desc,round(e[0]),round(float(V[:,1].max())),round(e[2]),'true' if block else 'false'))
shutil.copyfile(H+'/build/wreck_2.dds',f'{R}/{T}/wreck_2.dds')
o='''-- Wreckage of the Celestial Maiden, for dressing the crash sites (written by sfkit/maidenship.py).
-- Place with Spring.CreateFeature("maiden_hull1", x, y, z, heading) or in a map's feature list; turn them freely.
-- They can't be reclaimed or destroyed. The big pieces block movement over about the middle half of their size;
-- set the last value to false for a piece that units should walk through.
-- name = { description, width, height, length (elmos), blocks movement }
local pieces = {
'''+''.join(rows)+'''}

local defs = {}
for name, p in pairs(pieces) do
	local desc, w, h, l, blocking = p[1], p[2], p[3], p[4], p[5]
	local k = blocking and 0.5 or 1          -- the torn outline is mostly gaps: block only the middle
	defs[name] = {
		name             = name,
		description      = "Wreckage of the Celestial Maiden: " .. desc,
		category         = "celestialmaiden",
		object           = name .. ".s3o",
		blocking         = blocking,
		upright          = false,
		floating         = false,
		footprintx       = math.max(1, math.floor(w * k / 16 + 0.5)),
		footprintz       = math.max(1, math.floor(l * k / 16 + 0.5)),
		height           = h,
		hitdensity       = 0,
		collisionvolumetype   = "box",
		collisionvolumescales = w * 0.7 .. " " .. math.max(h, 6) .. " " .. l * 0.7,
		collisionvolumeoffsets = "0 " .. h * 0.5 .. " 0",
		damage           = 100000,
		metal            = 0,
		energy           = 0,
		reclaimable      = false,
		autoreclaimable  = false,
		indestructible   = true,
		smoketime        = 0,
		customparams     = {
			provide_cover = "0",
			normaltex     = "unittextures/" .. name .. "_normal.dds",
		},
	}
end
return lowerkeys(defs)
'''
os.makedirs(R+'/Features/Celestial Maiden',exist_ok=True); open(R+'/Features/Celestial Maiden/celestialmaiden.lua','w',newline='').write(o.replace('\n','\r\n')); print(len(rows),'features')
