function gadget:GetInfo() return { name="ZZ Air", layer=100002, enabled=true } end
if not gadgetHandler:IsSyncedCode() then return end
local U=VFS.Include("testunits.lua"); if not U.air then return end
-- {name, dx, target, dz, radius, cargo}
local X,Z=0,0; local q,e,c,shots,n0,seen={},{},{},{},{},{}
local function mk(n,x,z,f,t) local u=Spring.CreateUnit(n,x,Spring.GetGroundHeight(x,z),z,f,t); if not u then Spring.Echo("MAM FAIL",n) end return u end
function gadget:GameFrame(n)
	if n==65 then X,Z=Spring.GetGameRulesParam('mamx'),Spring.GetGameRulesParam('mamz')
		for i,v in ipairs(U) do local u=mk(v[1],X+v[2],Z-200,0,0); q[i]=u; if u then Spring.SetUnitNoSelect(u,true); Spring.SetUnitRulesParam(u,'airtest',i); local d=UnitDefs[Spring.GetUnitDefID(u)]
			Spring.Echo("MAM made",v[1],"weapons",#d.weapons,"radius",d.radius,"fly",d.canFly,"model",d.modelname or d.model.name)
			if v[6] then c[i]=mk(v[6],X+v[2],Z+120,0,0) end end end end
	if n==300 then for i,v in ipairs(U) do if c[i] then Spring.GiveOrderToUnit(q[i],CMD.LOAD_UNITS,{c[i]},0) elseif q[i] then Spring.GiveOrderToUnit(q[i],CMD.MOVE,{X+v[2],100,Z+300},0) end
		if v[3] then e[i]=mk(v[3],X+v[2],Z+(v[4] or 500),0,1); if e[i] then Spring.SetUnitMaxHealth(e[i],1e8); Spring.SetUnitHealth(e[i],1e8); Spring.GiveOrderToUnit(e[i],CMD.FIRE_STATE,{0},0); Spring.SetUnitAlwaysVisible(e[i],true)
			if UnitDefs[Spring.GetUnitDefID(e[i])].canFly then for _,p in ipairs{{150,0},{-150,0},{0,150}} do Spring.GiveOrderToUnit(e[i],CMD.PATROL,{X+v[2]+p[1],200,Z+(v[4] or 500)+p[2]},CMD.OPT_SHIFT) end end end end end end
	if n==620 or n==900 or n==1150 then for i,v in ipairs(U) do local u=q[i]; if u and Spring.ValidUnitID(u) then local x,y,z=Spring.GetUnitPosition(u)
		local cg=Spring.GetUnitIsTransporting(u); local mp=Spring.GetUnitPieceMap(u); Spring.Echo("MAM air active",v[1],tostring(Spring.GetUnitIsActive(u)),"target",e[i] and tostring(Spring.GetUnitIsActive(e[i])),"engine1 piece",mp.engine1 or mp.wing1thrust1); Spring.Echo(string.format("MAM air %s at %d height above ground %.0f cargo %s",v[1],n,y-Spring.GetGroundHeight(x,z),cg and #cg or "-"))
		if cg and cg[1] then local a,b,d=Spring.GetUnitPosition(cg[1]); local ux,uy,uz=Spring.GetUnitPosition(u); Spring.Echo(string.format("MAM air %s cargo hangs (%.0f %.0f %.0f)",v[1],a-ux,b-uy,d-uz)) end end end end
	if n==640 then for i,v in ipairs(U) do if q[i] and e[i] then Spring.GiveOrderToUnit(q[i],CMD.ATTACK,{e[i]},0) elseif q[i] then for _,p in ipairs{{0,700},{500,300},{-500,0}} do Spring.GiveOrderToUnit(q[i],CMD.PATROL,{X+v[2]+p[1],100,Z+p[2]},CMD.OPT_SHIFT) end end end end
	if n>300 then for i,v in ipairs(U) do local u=q[i]; if u and Spring.ValidUnitID(u) then Spring.SetUnitHealth(u,1e6)
		for w=1,#UnitDefs[Spring.GetUnitDefID(u)].weapons do local r=Spring.GetUnitWeaponState(u,w,"reloadState"); local k=i*20+w
			if shots[k] and r~=shots[k] then n0[k]=(n0[k] or 0)+1 end; shots[k]=r end end end end
	if n==1390 then for k,v in pairs(n0) do Spring.Echo("MAM air shots",U[math.floor(k/20)][1],"weapon",k%20,v) end end
end
function gadget:ProjectileCreated(p,o,wd) if o then local i=Spring.GetUnitRulesParam(o,'airtest'); if i and U[i] then local x,y,z=Spring.GetProjectilePosition(p); if not x then return end
	local best,bd='?',1e9; for nm,pc in pairs(Spring.GetUnitPieceMap(o)) do local a,b,c=Spring.GetUnitPiecePosDir(o,pc); local d=(a-x)^2+(b-y)^2+(c-z)^2; if d<bd then best,bd=nm,d end end
	local k=U[i][1]..' '..((WeaponDefs[wd] or {}).name or wd)..' from '..best; seen[k]=(seen[k] or 0)+1; if seen[k]==1 then Spring.Echo("MAM air muzzle",k,string.format('%.1f',math.sqrt(bd))) end end end end
function gadget:Initialize() for id in pairs(WeaponDefs) do Script.SetWatchWeapon(id,true) end end
