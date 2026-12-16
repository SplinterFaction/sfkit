-- photo studio: one unit at a time on a clear spot. testphoto.lua: {spot=k, seed=, units={{name,kind,fire},...}} kind land|sea|air
function gadget:GetInfo() return {name="ZZ Photo",layer=200000,enabled=true} end
local U=VFS.Include("testphoto.lua")
if gadgetHandler:IsSyncedCode() then
local spots={land={},sea={}}; local cur,cu,ct,idx,t0,shotw=nil,nil,nil,0,0,nil
local fired=0
local function scan()
	local mx,mz=Game.mapSizeX,Game.mapSizeZ
	for x=700,mx-700,128 do for z=700,mz-700,128 do
		local lo,hi=1e9,-1e9
		for a=-200,200,50 do for b=-200,200,50 do local h=Spring.GetGroundHeight(x+a,z+b); lo=math.min(lo,h); hi=math.max(hi,h) end end
		local nf=#Spring.GetFeaturesInCylinder(x,z,230); local nu=#Spring.GetUnitsInCylinder(x,z,700)
		if nu==0 and lo>4 and hi-lo<14 and nf==0 then table.insert(spots.land,{x,z})
		elseif nu==0 and nf==0 and hi<-35 then table.insert(spots.sea,{x,z}) end
	end end
	Spring.Echo("PHOTO spots",#spots.land,#spots.sea)
	if #spots.land==0 then spots.land={{mx/2,mz/2}} end; if #spots.sea==0 then spots.sea=spots.land end
end
local function spot(k,i) local s=spots[k=='sea' and 'sea' or 'land']; local j=math.floor(((U.spot or .5)+(U.step or 0)*i)%1*#s)+1; return s[j][1],s[j][2] end
function gadget:GameFrame(n)
	if cu and Spring.ValidUnitID(cu) then Spring.SetUnitHealth(cu,1e7) end
	if n==20 then for id,d in pairs(UnitDefs) do Spring.Echo('PHOTODEF '..d.name..' '..(d.modelname or (d.model and d.model.name) or '?')..' '..(d.isBuilding and 'b' or d.canFly and 'air' or d.minWaterDepth>0 and 'sea' or 'land')..' '..#d.weapons) end scan() for a=0,1 do for i=0,4 do if GG.TechGrant then GG.TechGrant('tech'..i,a,10) end end end end
	if junk then for _,f in ipairs(junk) do if Spring.ValidFeatureID(f) then Spring.DestroyFeature(f) end end junk=nil end
	if n<40 then return end
	if cu and Spring.ValidUnitID(cu) and cur and U.off and U.off[cur[1]] then Spring.SetUnitCloak(cu,false); if n-t0==20 then Spring.GiveOrderToUnit(cu,CMD.ONOFF,{0},0) end end
	if not cur then idx=idx+1; cur=U.units[idx]; if not cur then SendToUnsynced("photo_end") return end
		local x,z=spot(cur[2],idx); t0=n; fired=0; shotw=nil; ct=nil
		local y=cur[2]=='air' and math.max(0,Spring.GetGroundHeight(x,z))+220 or Spring.GetGroundHeight(x,z)
		cu=Spring.CreateUnit(cur[1],x,y,z,U.face or 0,0); if not cu then Spring.Echo("PHOTO FAIL",cur[1]) cur=nil return end
		Spring.SetUnitNoSelect(cu,true); local d=UnitDefs[Spring.GetUnitDefID(cu)]
		if U.off and U.off[cur[1]] then Spring.GiveOrderToUnit(cu,CMD.ONOFF,{0},0) end
		Spring.GiveOrderToUnit(cu,CMD.FIRE_STATE,{0},0)
		if cur[2]=='air' then Spring.GiveOrderToUnit(cu,CMD.MOVE,{x+({0,6000,0,-6000})[(U.face or 0)+1],y,z+({6000,0,-6000,0})[(U.face or 0)+1]},0) end
		return end
	local t=n-t0
	if not Spring.ValidUnitID(cu) then Spring.Echo("PHOTO LOST",cur[1],t) cur=nil return end
	for _,r in ipairs{"m","e"} do Spring.SetTeamResource(0,r.."s",1e6); Spring.SetTeamResource(0,r,1e6) end
	local wait=cur[2]=='air' and 150 or 100
	if t==wait then SendToUnsynced("photo",cur[1],cu,cur[2],"a") end
	if t==wait+70 then
		if cur[3] and #UnitDefs[Spring.GetUnitDefID(cu)].weapons>0 then local x,y,z=Spring.GetUnitPosition(cu); local d=UnitDefs[Spring.GetUnitDefID(cu)]; local r=math.min(d.maxWeaponRange*.75,420)
			local air=true; local keys={}; for _,w in ipairs(d.weapons) do for k in pairs(w.onlyTargets or {}) do keys[k]=true end end
			for k in pairs(keys) do if k~='vtol' and k~='air' and k~='aircraft' and k~='fighter' then air=false end end; if not next(keys) then air=false end; if air then cur[3]='fedcondor' end
			local hx,_,hz=Spring.GetUnitDirection(cu); local tx,tz=x+hx*r,z+hz*r
			ct=Spring.CreateUnit(cur[3],tx,cur[3]=='fedcondor' and y+160 or Spring.GetGroundHeight(tx,tz),tz,0,1)
			if ct then Spring.SetUnitMaxHealth(ct,1e8) Spring.SetUnitHealth(ct,1e8) Spring.GiveOrderToUnit(ct,CMD.FIRE_STATE,{0},0) Spring.SetUnitNeutral(ct,false) Spring.MoveCtrl.Enable(ct) Spring.SetUnitNoDraw(ct,true) end
			Spring.GiveOrderToUnit(cu,CMD.FIRE_STATE,{2},0); if ct then Spring.GiveOrderToUnit(cu,CMD.ATTACK,{ct},0) end Spring.Echo('PHOTO target',cur[1],tostring(ct),r,#d.weapons)
		else shotw=nil; t0=-1e6 end end
	if t>wait+70 and shotw and n==shotw then SendToUnsynced("photo",cur[1],cu,cur[2],"f"..fired) shotw=nil; if fired>=3 then t0=n-1e5 end end
	if t>wait+620 or (t>1e4 and t%100>=0 and not shotw) then
		cur.n=(cur.n or 0)+1; if cur.n>14 then Spring.DestroyUnit(cu,false,true); for _,p in ipairs(Spring.GetProjectilesInRectangle(0,0,Game.mapSizeX,Game.mapSizeZ)) do Spring.DeleteProjectile(p) end; if ct and Spring.ValidUnitID(ct) then Spring.DestroyUnit(ct,false,true) end
		for _,f in ipairs(Spring.GetAllFeatures()) do if false then Spring.DestroyFeature(f) end end; cur=nil end end
end
local last=0
function gadget:FeatureCreated(f) if Spring.GetGameFrame()>40 then junk=junk or {}; junk[#junk+1]=f end end
function gadget:ProjectileCreated(p,o,wd) if cur and o and not cur.e then cur.e=true Spring.Echo('PHOTO proj',o,cu,fired,tostring(shotw)) end if o==cu and cur and not shotw and fired<3 then local n=Spring.GetGameFrame(); if fired==0 or n>last+25 then fired=fired+1; shotw=n+2; last=n end end end
function gadget:Initialize() for id in pairs(WeaponDefs) do Script.SetWatchWeapon(id,true) end end
else
function gadget:Initialize() for _,k in ipairs{"photo","photo_end"} do gadgetHandler:AddSyncAction(k,function(_,...) if Script.LuaUI("PhotoShot") then Script.LuaUI.PhotoShot(k,...) end end) end end
end
