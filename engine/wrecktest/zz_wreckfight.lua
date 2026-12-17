-- wreck behaviour in fights: credit, frames, heat, walking over, building on, shots, reclaim, sinking
function gadget:GetInfo() return {name="ZZ WreckFight",layer=200001,enabled=true} end
if not gadgetHandler:IsSyncedCode() then return end
local E=Spring.Echo; local S={}; local done={}
local function gh(x,z) return Spring.GetGroundHeight(x,z) end
local function mk(u,x,z,t,h) return Spring.CreateUnit(u,x,math.max(0,gh(x,z))+(h or 0),z,0,t) end
local function wrecks(x,z,r) local c={} for _,f in ipairs(Spring.GetFeaturesInCylinder(x,z,r)) do local n=FeatureDefs[Spring.GetFeatureDefID(f)].name; if n:find('_dead') then c[#c+1]=f end end return c end
local ctl=nil
function gadget:UnitDestroyed(u,d,t,a,ad,at) E("WF died",UnitDefs[d].name,"team",t,"by",a and UnitDefs[ad or 1].name or "nobody",at or "-", "frame",Spring.GetGameFrame()) end
function gadget:GameFrame(n)
	for _,r in ipairs{"m","e"} do for t=0,1 do Spring.SetTeamResource(t,r.."s",1e6); Spring.SetTeamResource(t,r,1e5) end end
	if n==20 then for a=0,1 do for k=0,4 do if GG.TechGrant then GG.TechGrant('tech'..k,a,10) end end end
		for x=800,Game.mapSizeX-800,200 do for z=800,Game.mapSizeZ-800,200 do local lo,hi=1e9,-1e9 for a=-420,420,60 do for b=-180,180,60 do local h=gh(x+a,z+b) lo=math.min(lo,h) hi=math.max(hi,h) end end
			if lo>4 and hi-lo<90 then local ok=true for _,q in ipairs(S) do if math.abs(q[1]-x)<900 and math.abs(q[2]-z)<500 then ok=false end end if ok then S[#S+1]={x,z} end end end end
		E("WF spots",#S) end
	if n==60 then -- 1: anti air shoots planes
		local x,z=S[1][1],S[1][2]; S.p={}; mk("fedstinger",x,z,0); mk("lozrazor",x+120,z,0); mk("fedmenlo",x-120,z,0); for i=1,4 do local p=mk(({"fedswift","lozgnat","lozhornet","fedcrow"})[i],x-600+i*100,z+300,1,200); Spring.GiveOrderToUnit(p,CMD.PATROL,{x+500,0,z-200},0) end
		-- 2: nanoframe of 40 percent
		x,z=S[2][1],S[2][2]; S.nf=Spring.CreateUnit("fedstinger",x,gh(x,z),z,0,0,true); if S.nf then Spring.SetUnitHealth(S.nf,{build=0.4,health=100}) end
		S.rc=mk("fedbear",x+250,z,0)
	end
	if n==80 then local x,z=S[2][1],S[2][2]; if S.nf then Spring.AddUnitDamage(S.nf,1e6) end Spring.DestroyUnit(S.rc,false,true) end
	if n==120 then E("WF wrecks from nanoframe and silent removal (want 0):",#wrecks(S[2][1],S[2][2],500)) for _,f in ipairs(wrecks(S[2][1],S[2][2],500)) do local x,y,z=Spring.GetFeaturePosition(f) E("WF   extra",FeatureDefs[Spring.GetFeatureDefID(f)].name,x-S[2][1],z-S[2][2]) end
		-- 3: walk over a field of wrecks, compare with no wrecks
		local x,z=S[3][1],S[3][2]; for i=-3,3 do local u=mk("fedjuggernaut",x+i*60,z,0); Spring.AddUnitDamage(u,1e7) end end
	if n==130 then local x,z=S[3][1],S[3][2]; for i=1,8 do Spring.SetUnitHealth(mk("fedthud",1,1,0),1) end end
	if n==240 then local x,z=S[3][1],S[3][2]; for _,u in ipairs(Spring.GetAllUnits()) do if Spring.GetUnitDefID(u)==UnitDefNames.fedthud.id then Spring.DestroyUnit(u,false,true) end end
		E("WF field wrecks",#wrecks(x,z,500)); S.w={mk("lozflea",x-400,z,0),mk("lozmammoth",x-400,z+90,0),mk("fedjuggernaut",x-300,z-100,0)}; for _,u in ipairs(S.w) do local ux,_,uz=Spring.GetUnitPosition(u) Spring.GiveOrderToUnit(u,CMD.MOVE,{ux+700,0,uz},0) end; S.t=n
		local q=S[4]; S.w2={mk("lozflea",q[1]-400,q[2],0),mk("lozmammoth",q[1]-400,q[2]+90,0),mk("fedjuggernaut",q[1]-300,q[2]-100,0)}; for _,u in ipairs(S.w2) do local ux,_,uz=Spring.GetUnitPosition(u) Spring.GiveOrderToUnit(u,CMD.MOVE,{ux+700,0,uz},0) end end
	if S.t and n%30==0 then for k,l in pairs{field=S.w,clear=S.w2} do for i,u in ipairs(l) do if not done[u] and Spring.ValidUnitID(u) and Spring.GetUnitCommandCount(u)==0 then done[u]=1; E("WF walk",k,UnitDefs[Spring.GetUnitDefID(u)].name,n-S.t,"frames") end end end end
	if n==300 then -- 4: shots across wrecks, wrecks between shooter and target
		local x,z=S[5][1],S[5][2]; for i=-2,2 do local u=mk("lozsilverback",x+i*50,z,0); Spring.AddUnitDamage(u,1e7) end end
	if n==330 then local x,z=S[5][1],S[5][2]; S.a=mk("lozreaper",x-150,z,0); S.b=mk("fedthud",x+150,z,1); S.wc=#wrecks(x,z,400) Spring.SetUnitMaxHealth(S.b,1e6) Spring.SetUnitHealth(S.b,1e6)
		-- 5 build on wreck, reclaim
		x,z=S[6][1],S[6][2]; local u=mk("fedmenlo",x,z,0); Spring.AddUnitDamage(u,1e7); u=mk("fedmammoth" and "lozmammoth",x+250,z,0); Spring.AddUnitDamage(u,1e7); S.e=mk("fedengineer_up3",x+100,z+100,0) end
	if n==360 then local x,z=S[6][1],S[6][2]; E("WF before build",#wrecks(x,z,60),"test",Spring.TestBuildOrder(UnitDefNames.lozrazor.id,x,gh(x,z),z,0)); local f=wrecks(x+250,z,100)[1]; S.rf=f; if f then Spring.GiveOrderToUnit(S.e,CMD.RECLAIM,{Game.maxUnits+f},0); Spring.GiveOrderToUnit(S.e,-UnitDefNames.fedstinger.id,{x,gh(x,z),z,0},{"shift"}) end end
	if S.rf and n%90==0 and n<2400 then local m,mm,_,_,l=Spring.GetFeatureResources(S.rf); if m then E("WF reclaim left",n,math.floor(m),l) elseif not S.rg then S.rg=1 E("WF reclaim gone",n) end end
	if n==600 then local h=Spring.GetUnitHealth(S.b); E("WF shots over wrecks did damage",1e6-h,"wrecks before/after",S.wc,#wrecks(S[5][1],S[5][2],400)) end
	if n==700 then -- 6 heat and landed plane, attacker credit of a falling one with script kill
		local x,z=S[7][1],S[7][2]; S.l=mk("fedcrow",x,z,0); S.h=mk("lozhornet",x+300,z,0,250); local c=mk("lozcommander",x-300,z,0); S.c=c end
	if n==800 then for _,k in ipairs{"l","h","c"} do if Spring.ValidUnitID(S[k]) then local x,y,z=Spring.GetUnitPosition(S[k]) E("WF height",k,y-gh(x,z)) Spring.AddUnitDamage(S[k],1e7) end end end
	if n==1000 then E("WF 3 wrecks here (plane on ground, hover, commander):",#wrecks(S[7][1],S[7][2],900)) for _,f in ipairs(wrecks(S[7][1],S[7][2],900)) do local _,_,_,_,l=Spring.GetFeatureResources(f) E("WF  ",FeatureDefs[Spring.GetFeatureDefID(f)].name,"reclaimable",tostring(FeatureDefs[Spring.GetFeatureDefID(f)].reclaimable)) end end
	if n==2400 then local x,z=S[6][1],S[6][2]; E("WF after build",#wrecks(x,z,60)) for _,u in ipairs(Spring.GetUnitsInCylinder(x,z,80)) do E("WF   there:",UnitDefs[Spring.GetUnitDefID(u)].name) end E("WF END") Spring.GameOver({0}) end
end
function gadget:FeatureCreated(f) local d=FeatureDefs[Spring.GetFeatureDefID(f)] end
