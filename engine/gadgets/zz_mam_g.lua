function gadget:GetInfo() return { name="ZZ Mam", layer=100000, enabled=true } end
if not gadgetHandler:IsSyncedCode() then return end
local U=VFS.Include("testunits.lua")   -- {{name,x},...}
local X,Z=3000,3000; local new,old,e,shots,wd,bld={},{},{},{},{},{}
local function mk(n,dx,dz,f,t) local u=Spring.CreateUnit(n,X+dx,Spring.GetGroundHeight(X+dx,Z+dz),Z+dz,f,t); if not u then Spring.Echo("MAM FAIL",n) end return u end
function gadget:GameFrame(n)
	if n==30 then local best=1e9
		for x=1000,Game.mapSizeX-1000,96 do for z=900,Game.mapSizeZ-1000,96 do local lo,hi=1e9,-1e9
			for dx=-560,560,70 do for dz=-320,620,78 do local h=Spring.GetGroundHeight(x+dx,z+dz); lo=math.min(lo,h); hi=math.max(hi,h) end end
			if lo>5 and hi-lo<best then best=hi-lo; X,Z=x,z end end end
		Spring.SetGameRulesParam("mamx",X); Spring.SetGameRulesParam("mamz",Z)
		for _,f in ipairs(Spring.GetFeaturesInCylinder(X,Z,1200)) do Spring.DestroyFeature(f) end end
	if U.air or U.ship or U.bld then return end
	if n==60 then for i,u in ipairs(U) do local nn=UnitDefNames[u[1].."new"] and u[1].."new"; if nn then old[i]=mk(u[1],u[2],-230,0,0) end; new[i]=mk(nn or u[1],u[2],0,0,0)
			for _,q in pairs{old[i] or false,new[i] or false} do if q then Spring.GiveOrderToUnit(q,CMD.FIRE_STATE,{0},0); Spring.SetUnitNoSelect(q,true) end end
			if new[i] then local d=UnitDefs[Spring.GetUnitDefID(new[i])]; Spring.Echo("MAM made",u[1],"weapons",#d.weapons,"model",d.modelname or d.model and d.model.name) end end end
	if n==90 then for i,u in ipairs(U) do local q=new[i]; local d=q and UnitDefs[Spring.GetUnitDefID(q)]; if d and d.isBuilder then for _,r in ipairs{"metal","energy"} do Spring.SetTeamResource(0,r.."Storage" == "x" and r or (r=="metal" and "ms" or "es"),1e6); Spring.SetTeamResource(0,r,1e6) end
			local b; for _,k in ipairs(d.buildOptions) do local w=UnitDefs[k]; if w.name=="supplydepot" then b=k end end; b=b or d.buildOptions[1]; local x,z=X+u[2],Z+230; Spring.GiveOrderToUnit(q,-b,{x,Spring.GetGroundHeight(x,z),z,0},0); bld[i]=b end end end
	if n>120 and n<620 and n%4==0 then for i,q in pairs(new) do if bld[i] and Spring.ValidUnitID(q) then local t=Spring.GetUnitIsBuilding(q); if t then Spring.SetUnitHealth(t,{build=math.min(.5,select(5,Spring.GetUnitHealth(t)))}) end
			if n==400 then local a=Spring.GetUnitNanoPieces and Spring.GetUnitNanoPieces(q); Spring.Echo("MAM made",U[i][1],"building",t and UnitDefs[Spring.GetUnitDefID(t)].name or "nothing","nano points",a and #a or "?") end end end end
	if n==630 then for i,q in pairs(new) do if bld[i] then local t=Spring.GetUnitIsBuilding(q); Spring.GiveOrderToUnit(q,CMD.STOP,{},0); if t then Spring.DestroyUnit(t,false,true) end end end end
	if n==640 then for i,u in ipairs(U) do if old[i] then Spring.DestroyUnit(old[i],false,true) end
			local air=u[3]; e[i]=mk(air or "lozmammoth",u[2],(u[4] or 330),0,1); if e[i] then Spring.SetUnitMaxHealth(e[i],1e7); Spring.SetUnitHealth(e[i],1e7); Spring.GiveOrderToUnit(e[i],CMD.FIRE_STATE,{0},0); Spring.SetUnitAlwaysVisible(e[i],true); if UnitDefs[Spring.GetUnitDefID(e[i])].canFly then for _,q in ipairs{{150,0},{-150,0},{0,150},{0,-100}} do Spring.GiveOrderToUnit(e[i],CMD.PATROL,{X+u[2]+q[1],200,Z+(u[4] or 330)+q[2]},CMD.OPT_SHIFT) end end end
			if new[i] then Spring.GiveOrderToUnit(new[i],CMD.FIRE_STATE,{2},0); if e[i] then Spring.GiveOrderToUnit(new[i],CMD.ATTACK,{e[i]},0) end end end end
	if n>640 and n<1180 then for i,u in ipairs(U) do local q=new[i]; if q and Spring.ValidUnitID(q) then Spring.SetUnitHealth(q,1e6)
		for w=1,#UnitDefs[Spring.GetUnitDefID(q)].weapons do local r=Spring.GetUnitWeaponState(q,w,"reloadState"); local k=i*20+w
			if shots[k] and r~=shots[k] then local x,y,z=Spring.GetUnitWeaponVectors(q,w); local a,b,c=Spring.GetUnitPosition(q); Spring.Echo(string.format("MAM fired %s weapon %d muzzle (%.0f %.0f %.0f)",u[1],w,x-a,y-b,z-c)) end
			shots[k]=r end end end end
	if n==1180 then for i,u in ipairs(U) do if e[i] and Spring.ValidUnitID(e[i]) then Spring.DestroyUnit(e[i],false,true) end; if new[i] then Spring.GiveOrderToUnit(new[i],CMD.MOVE,{X+u[2],100,Z+450},0) end end end
	if n==1300 then for i,u in ipairs(U) do if new[i] and Spring.ValidUnitID(new[i]) then local _,_,z=Spring.GetUnitPosition(new[i]); Spring.Echo("MAM drove",u[1],math.floor(z-Z)) end end end
end
