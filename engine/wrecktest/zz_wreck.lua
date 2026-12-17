-- kills one of every unit and checks the wreck; then pictures of some. testwreck.lua: {units={...} or nil, shots={...}}
function gadget:GetInfo() return {name="ZZ Wreck",layer=200000,enabled=true} end
if not gadgetHandler:IsSyncedCode() then
	function gadget:Initialize() for _,k in ipairs{"wshot","wend"} do gadgetHandler:AddSyncAction(k,function(_,...) if Script.LuaUI("WreckShot") then Script.LuaUI.WreckShot(k,...) end end) end end
	return end
local C=VFS.Include("testwreck.lua"); local L={}; local i=0; local cur; local spots={land={},sea={}}
local made={}
function gadget:FeatureCreated(f) made[#made+1]={f,FeatureDefs[Spring.GetFeatureDefID(f)].name,Spring.GetGameFrame()} end
local function scan() for x=500,Game.mapSizeX-500,200 do for z=500,Game.mapSizeZ-500,200 do local lo,hi=1e9,-1e9
	for a=-180,180,60 do for b=-180,180,60 do local h=Spring.GetGroundHeight(x+a,z+b); lo=math.min(lo,h); hi=math.max(hi,h) end end
	if lo>4 and hi-lo<14 then table.insert(spots.land,{x,z}) elseif hi<-30 then table.insert(spots.sea,{x,z}) end end end Spring.Echo("WR spots",#spots.land,#spots.sea) end
local function mode(d) return d.canFly and 'air' or d.minWaterDepth>0 and 'sea' or 'land' end
function gadget:GameFrame(n)
	if n==20 then scan() for a=0,1 do for k=0,4 do if GG.TechGrant then GG.TechGrant('tech'..k,a,10) end end end
		for id,d in pairs(UnitDefs) do L[#L+1]=d.name end table.sort(L); if C.units then L=C.units end end
	if n<60 then return end
	for _,r in ipairs{"m","e"} do for t=0,1 do Spring.SetTeamResource(t,r.."s",1e6); Spring.SetTeamResource(t,r,1e6) end end
	if not cur then i=i+1; local u=L[i]; if not u then if i==#L+1 then SendToUnsynced("wend") Spring.Echo("WR END") i=1e6 end return end
		local d=UnitDefNames[u]; local k=mode(d); local S=spots[k=='sea' and #spots.sea>0 and 'sea' or 'land']; local s=S[(i*7)%#S+1]; local y=math.max(0,Spring.GetGroundHeight(s[1],s[2])); for _,q in ipairs(Spring.GetUnitsInCylinder(s[1],s[2],400)) do Spring.DestroyUnit(q,false,true) end
		made={}; local id=Spring.CreateUnit(u,s[1],y+(k=='air' and 250 or 0),s[2],0,0); if not id then Spring.Echo("WR FAIL create",u) return end
		cur={u=u,id=id,k=k,t=n,d=d,x=s[1],z=s[2]}; if k=='air' then Spring.GiveOrderToUnit(id,CMD.MOVE,{s[1]+1500,y,s[2]+300},0) end return end
	local t=n-cur.t
	if t==(cur.k=='air' and 70 or 25) then made={}; local e=0
		if C.heat then GG.heat=1 Spring.SetUnitRulesParam(cur.id,"killedByHeat",1) end
		if cur.k=='air' then Spring.AddUnitDamage(cur.id,1e7,0,-1,-1) cur.kill=n; cur.sx,cur.sy,cur.sz=Spring.GetUnitPosition(cur.id) else Spring.AddUnitDamage(cur.id,1e7) cur.kill=n end end
	if cur.k=='air' and cur.kill and not cur.f and Spring.ValidUnitID(cur.id) and (n-cur.kill<3 or n%15==0) then local x,y,z=Spring.GetUnitPosition(cur.id); local a,b,c=Spring.GetUnitDirection(cur.id); Spring.Echo(('WR fall %s %d pos %d %d %d over %d dir %.2f %.2f %.2f'):format(cur.u,n-cur.kill,x,y,z,y-Spring.GetGroundHeight(x,z),a,b,c)) end
	if cur.kill then local f; for _,m in ipairs(made) do if m[2]==(cur.d.corpse or '?'):lower() or m[2]:find('_dead') then f=m end end
		if f and not cur.f then cur.f=f; cur.ft=n; cur.d0=n-cur.kill end
		if cur.f and n==cur.ft+(cur.k=='sea' and 240 or C.shots and (C.delay or 330) or 60) then local id=cur.f[1]; local x,y,z=Spring.GetFeaturePosition(id); local m,mm,e,em=Spring.GetFeatureResources(id); local b,c1,c2=Spring.GetFeatureBlocking(id); local tm=Spring.GetFeatureTeam(id)
			Spring.Echo(("WR ok %s -> %s after %d frames, height over ground %.1f, metal %d/%d energy %d, blocking %s %s %s team %s"):format(cur.u,cur.f[2],cur.d0,y-Spring.GetGroundHeight(x,z),m,cur.d.metalCost,e,tostring(b),tostring(c1),tostring(c2),tostring(tm)))
			if C.shots then SendToUnsynced("wshot",cur.u,x,y,z,FeatureDefs[Spring.GetFeatureDefID(id)].xsize) cur.hold=n+60 else cur.hold=n end end
		if cur.hold and n>=cur.hold then if not C.keep then for _,q in ipairs(Spring.GetAllFeatures()) do local nm=FeatureDefs[Spring.GetFeatureDefID(q)].name; if nm:find('_dead') then Spring.DestroyFeature(q) end end end cur=nil return end
		if not cur.f and n>cur.kill+450 then Spring.Echo("WR NONE",cur.u,cur.d.corpse,'alive',tostring(Spring.ValidUnitID(cur.id))); if Spring.ValidUnitID(cur.id) then Spring.DestroyUnit(cur.id,false,true) end cur=nil end end
end
