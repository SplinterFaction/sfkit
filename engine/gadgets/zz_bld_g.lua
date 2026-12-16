function gadget:GetInfo() return { name="ZZ Bld", layer=100004, enabled=true } end
if not gadgetHandler:IsSyncedCode() then return end
local U=VFS.Include("testunits.lua"); if not U.bld then return end
-- {name, dx, target, dz, radius}: buildings stand, move, shoot; factories build their biggest unit and let it out
local X,Z=3000,3000; local q,n0,fac,out={},{},{},{}
local function mk(n,x,z,f,t) local u=Spring.CreateUnit(n,x,Spring.GetGroundHeight(x,z),z,f,t); if not u then Spring.Echo("MAM FAIL",n) end return u end
local function D(u) return UnitDefs[Spring.GetUnitDefID(u)] end
function gadget:GameFrame(n)
	if n==35 then X,Z=Spring.GetGameRulesParam('mamx'),Spring.GetGameRulesParam('mamz'); if U.sea then Spring.LevelHeightMap(X-1400,Z-1000,X+1400,Z+1500,-90) end end
	if n==60 then for i,v in ipairs(U) do local u=mk(v[1],X+v[2],Z,0,0); q[i]=u; if u then Spring.SetUnitNoSelect(u,true); Spring.SetUnitRulesParam(u,'shiptest',i); local d=D(u); Spring.Echo("MAM made",v[1],"model",d.modelname or d.model.name,"y",select(2,Spring.GetUnitPosition(u))) end end end
	if n==85 and GG.TechGrant then for i=0,4 do GG.TechGrant('tech'..i,0,10) end end
	if n==90 then for _,r in ipairs{"m","e"} do Spring.SetTeamResource(0,r.."s",1e6); Spring.SetTeamResource(0,r,1e6) end
		for i,u in pairs(q) do local d=D(u); if d.isFactory then local b,s; for _,k in ipairs(d.buildOptions) do local w=UnitDefs[k]; local a=w.xsize*w.zsize*100+w.radius; if not s or a>s then b,s=k,a end end; fac[u]=i; Spring.GiveOrderToUnit(u,-b,{},0); Spring.Echo("MAM factory",U[i][1],"asked for",UnitDefs[b].name) end end end
	if n>90 and n%4==0 then for u in pairs(fac) do local t=Spring.GetUnitIsBuilding(u); if t then local _,_,_,_,b=Spring.GetUnitHealth(t); if n<600 then Spring.SetUnitHealth(t,{build=math.min(.6,b+.004)}) else Spring.SetTeamResource(0,'ms',1e6) Spring.SetTeamResource(0,'es',1e6) Spring.SetTeamResource(0,'m',1e6) Spring.SetTeamResource(0,'e',1e6) Spring.SetUnitHealth(t,{build=1}) end
		if n==400 then local x,y,z=Spring.GetUnitPosition(t); local a,b2,c=Spring.GetUnitPosition(u); Spring.Echo(string.format("MAM building %s at (%.0f %.0f %.0f) nozzles %d",D(t).name,x-a,y-b2,z-c,#(Spring.GetUnitNanoPieces(u) or {}))) end end end end
	if n==640 then for i,v in ipairs(U) do if q[i] and #D(q[i]).weapons>0 and v[3]~='-' then local t=mk(v[3],X+v[2],Z+v[4],0,1); if t then Spring.SetUnitMaxHealth(t,1e8); Spring.SetUnitHealth(t,1e8); Spring.GiveOrderToUnit(t,CMD.FIRE_STATE,{0},0); Spring.SetUnitAlwaysVisible(t,true)
		if D(t).canFly then for _,p in ipairs{{150,200},{-150,250},{0,-150}} do Spring.GiveOrderToUnit(t,CMD.PATROL,{X+v[2]+p[1],200,Z+p[2]},CMD.OPT_SHIFT) end end end end end end
	if n>640 then for i,u in pairs(q) do if Spring.ValidUnitID(u) then Spring.SetUnitHealth(u,1e6) end end end
	if n==1100 then for i,u in pairs(q) do if D(u).onOffable then Spring.GiveOrderToUnit(u,CMD.ONOFF,{0},0); Spring.Echo("MAM switched off",U[i][1]) end end end
	if n==1390 then for t,i in pairs(out) do if Spring.ValidUnitID(t) then local x,y,z=Spring.GetUnitPosition(t); Spring.Echo("MAM left",U[i][1],D(t).name,string.format("now at (%.0f %.0f %.0f)",x-X-U[i][2],y,z-Z)) end end; for k,c in pairs(n0) do Spring.Echo("MAM shots",k,c) end
		for i,u in pairs(q) do if Spring.ValidUnitID(u) then Spring.DestroyUnit(u,false,false) end end end
	if n==1396 then for i,v in ipairs(U) do for _,f in ipairs(Spring.GetFeaturesInCylinder(X+v[2],Z,60)) do Spring.Echo("MAM wreck",v[1],FeatureDefs[Spring.GetFeatureDefID(f)].name) end end end
end
function gadget:UnitFromFactory(t,_,_,f) if fac[f] then out[t]=fac[f]; local p=Spring.GetUnitRulesParam(f,'x'); Spring.Echo("MAM finished",D(t).name); Spring.GiveOrderToUnit(t,CMD.MOVE,{X+U[fac[f]][2],0,Z+500},0) end end
function gadget:ProjectileCreated(p,o,wd) if o then local i=Spring.GetUnitRulesParam(o,'shiptest'); if i and U[i] then local x,y,z=Spring.GetProjectilePosition(p); if not x then return end
	local best,bd='?',1e9; for nm,pc in pairs(Spring.GetUnitPieceMap(o)) do local a,b,c=Spring.GetUnitPiecePosDir(o,pc); local d=(a-x)^2+(b-y)^2+(c-z)^2; if d<bd then best,bd=nm,d end end
	local ang=''; local br=best:match('^flare') and Spring.GetUnitPieceMap(o)[best]; if br then local _,_,_,a,b,c=Spring.GetUnitPiecePosDir(o,br); local vx,vy,vz=Spring.GetProjectileVelocity(p); local l=math.sqrt(vx*vx+vy*vy+vz*vz); if l>0 then ang=string.format(' aim off %.0f deg',math.deg(math.acos(math.max(-1,math.min(1,(a*vx+b*vy+c*vz)/l))))) end end
	local k=U[i][1]..' '..((WeaponDefs[wd] or {}).name or wd)..' from '..best; n0[k]=(n0[k] or 0)+1; if n0[k]==1 or n0[k]==6 then Spring.Echo("MAM muzzle",k,string.format('%.1f',math.sqrt(bd))..ang) end end end end
function gadget:Initialize() for id in pairs(WeaponDefs) do Script.SetWatchWeapon(id,true) end end
