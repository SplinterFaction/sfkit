function gadget:GetInfo() return { name="ZZ Ship", layer=100003, enabled=true } end
if not gadgetHandler:IsSyncedCode() then return end
local U=VFS.Include("testunits.lua"); if not U.ship then return end
-- {name, dx, target, dz, radius}: digs a sea, lets the ships float, shoot and sail while shooting back
local X,Z=3000,3000; local q,e,air,seen,n0={},{},{},{},{}
local function mk(n,x,z,f,t) local u=Spring.CreateUnit(n,x,Spring.GetGroundHeight(x,z),z,f,t); if not u then Spring.Echo("MAM FAIL",n) end return u end
function gadget:GameFrame(n)
	if n==35 then X,Z=Spring.GetGameRulesParam('mamx'),Spring.GetGameRulesParam('mamz'); Spring.LevelHeightMap(X-1400,Z-1000,X+1400,Z+1500,-90) end
	if n==60 then for i,v in ipairs(U) do local u=mk(v[1],X+v[2],Z,0,0); q[i]=u; if u then Spring.SetUnitNoSelect(u,true); Spring.SetUnitRulesParam(u,'shiptest',i); Spring.GiveOrderToUnit(u,CMD.FIRE_STATE,{0},0)
		local d=UnitDefs[Spring.GetUnitDefID(u)]; Spring.Echo("MAM made",v[1],"weapons",#d.weapons,"model",d.modelname or d.model.name) end end end
	if n==240 then for i,v in ipairs(U) do if q[i] then local _,y=Spring.GetUnitPosition(q[i]); Spring.Echo("MAM floats",v[1],string.format("%.1f",y),"waterline in def",UnitDefs[Spring.GetUnitDefID(q[i])].waterline) end end end
	if n==640 then for i,v in ipairs(U) do for k,s in ipairs{{v[3],v[2],v[4] or 420},{v[3],v[2]+160,60}} do local t=mk(s[1],X+s[2],Z+s[3],0,1); if t then e[#e+1]=t; Spring.SetUnitMaxHealth(t,1e8); Spring.SetUnitHealth(t,1e8); Spring.GiveOrderToUnit(t,CMD.FIRE_STATE,{0},0); Spring.SetUnitAlwaysVisible(t,true) end end
		local a=mk("fedcondor",X+v[2],Z+300,0,1); if a then e[#e+1]=a; Spring.SetUnitMaxHealth(a,1e8); Spring.SetUnitHealth(a,1e8); Spring.GiveOrderToUnit(a,CMD.FIRE_STATE,{0},0); Spring.SetUnitAlwaysVisible(a,true)
			for _,p in ipairs{{150,200},{-150,250},{0,-150}} do Spring.GiveOrderToUnit(a,CMD.PATROL,{X+v[2]+p[1],200,Z+p[2]},CMD.OPT_SHIFT) end end
		if q[i] then Spring.GiveOrderToUnit(q[i],CMD.FIRE_STATE,{2},0) end end end
	if n==1000 then for i,v in ipairs(U) do if q[i] then Spring.GiveOrderToUnit(q[i],CMD.MOVE,{X+v[2],0,Z-600},0) end end end
	if n>640 then for i in pairs(q) do if Spring.ValidUnitID(q[i]) then Spring.SetUnitHealth(q[i],1e6) end end end
	if n==1390 then for i,v in ipairs(U) do if q[i] then local _,_,z=Spring.GetUnitPosition(q[i]); Spring.Echo("MAM sailed",v[1],math.floor(z-Z)) end end; for k,c in pairs(n0) do Spring.Echo("MAM shots",k,c) end end
end
function gadget:ProjectileCreated(p,o,wd) if o then local i=Spring.GetUnitRulesParam(o,'shiptest'); if i and U[i] then local x,y,z=Spring.GetProjectilePosition(p); if not x then return end
	local best,bd='?',1e9; for nm,pc in pairs(Spring.GetUnitPieceMap(o)) do local a,b,c=Spring.GetUnitPiecePosDir(o,pc); local d=(a-x)^2+(b-y)^2+(c-z)^2; if d<bd then best,bd=nm,d end end
	-- angle between the barrel and the shot
	local ang=''; local num=best:match('^flare(%d+)'); local br=num and Spring.GetUnitPieceMap(o)[best]; if br then local _,_,_,a,b,c=Spring.GetUnitPiecePosDir(o,br); local vx,vy,vz=Spring.GetProjectileVelocity(p); local l=math.sqrt(vx*vx+vy*vy+vz*vz); if l>0 then local tx,ty,tz=0,0,0; local tt,_,tg=Spring.GetUnitWeaponTarget(o,(num or 1)+0); if type(tg)=='number' then tx,ty,tz=Spring.GetUnitPosition(tg); tx,ty,tz=tx-x,ty-y,tz-z elseif type(tg)=='table' then tx,ty,tz=tg[1]-x,tg[2]-y,tg[3]-z end local dv=string.format(' gun (%.2f %.2f %.2f) shot (%.2f %.2f %.2f) target (%.0f %.0f %.0f)',a,b,c,vx/l,vy/l,vz/l,tx,ty,tz); ang=dv..string.format(' aim off %.0f deg',math.deg(math.acos(math.max(-1,math.min(1,(a*vx+b*vy+c*vz)/l))))) end end
	local k=U[i][1]..' '..((WeaponDefs[wd] or {}).name or wd)..' from '..best; n0[k]=(n0[k] or 0)+1; if n0[k]==1 or n0[k]==6 then Spring.Echo("MAM muzzle",k,string.format('%.1f',math.sqrt(bd))..ang) end end end end
function gadget:Initialize() for id in pairs(WeaponDefs) do Script.SetWatchWeapon(id,true) end end
