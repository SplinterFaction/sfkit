-- fires every neutral missile from a real unit and pictures it in flight. gadget + widget in one folder; put back out of the game afterwards
function gadget:GetInfo() return {name="ZZ Missile",layer=200000,enabled=true} end
if not gadgetHandler:IsSyncedCode() then
	function gadget:Initialize() for _,k in ipairs{"mshot","mend"} do gadgetHandler:AddSyncAction(k,function(_,...) if Script.LuaUI("MissileShot") then Script.LuaUI.MissileShot(k,...) end end) end end
	return
end
local U={{"fedstorm","fedthud","neutralmissilex1"},{"fedcrow","fedthud","neutralmissilex1",true},{"fedjavelin","fedcondor","neutralmissilex2"},{"fedharbinger","fedthud","neutralmissilex3",false,true},{"lozlocust","fedthud","neutralmissilex4",true}}
local i,cu,ct,t0,hits,wait=0,nil,nil,0,0,{}
local sx,sz,wx,wz
local model={}
function gadget:Initialize() for id,w in pairs(WeaponDefs) do local m=w.visuals and w.visuals.modelName or ""; m=m:lower():match("neutralmissilex%d"); if m then model[id]=m; Script.SetWatchWeapon(id,true) end end end
local function scan() local best,bw=1e9,1e9; for x=900,Game.mapSizeX-900,128 do for z=900,Game.mapSizeZ-900,128 do local lo,hi=1e9,-1e9
	for a=-300,300,100 do for b=-300,600,100 do local h=Spring.GetGroundHeight(x+a,z+b); lo=math.min(lo,h); hi=math.max(hi,h) end end
	if lo>4 and hi-lo<best then best=hi-lo; sx,sz=x,z end if hi<bw then bw=hi; wx,wz=x,z end end end
	Spring.Echo("MIS spot",sx,sz,best,"water",wx,wz,bw) end
function gadget:GameFrame(n)
	if n==20 then scan() for a=0,1 do for k=0,4 do if GG.TechGrant then GG.TechGrant('tech'..k,a,10) end end end end
	if n<40 then return end
	for _,r in ipairs{"m","e"} do Spring.SetTeamResource(0,r.."s",1e6); Spring.SetTeamResource(0,r,1e6) end
	local u=U[i]
	if not cu then i=i+1; u=U[i]; if not u then if i==#U+1 then SendToUnsynced("mend") end i=99 cu=nil return end
		t0=n; hits=0; wait={}; local x,z=sx,sz; if u[5] and bw~=0 and Spring.GetGroundHeight(wx,wz)<-20 then x,z=wx,wz end
		local g=math.max(0,Spring.GetGroundHeight(x,z)); cu=Spring.CreateUnit(u[1],x,u[4] and g+200 or g,z,0,0)
		local tz=z+(u[4] and 900 or 380); local af=u[2]=='fedcondor'; ct=Spring.CreateUnit(u[2],x,af and g+260 or Spring.GetGroundHeight(x,tz),tz,0,1)
		Spring.Echo("MIS unit",u[1],tostring(cu),tostring(ct)); if not cu or not ct then cu=nil return end
		Spring.SetUnitMaxHealth(ct,1e8) Spring.SetUnitHealth(ct,1e8) Spring.GiveOrderToUnit(ct,CMD.FIRE_STATE,{0},0) if not af then Spring.SetUnitNeutral(ct,false) end if af then Spring.MoveCtrl.Enable(ct) end
		return end
	if n==t0+60 then Spring.GiveOrderToUnit(cu,CMD.ATTACK,{ct},0) end
	for k=#wait,1,-1 do local w=wait[k]; if n>=w[2] then table.remove(wait,k); local x,y,z=Spring.GetProjectilePosition(w[1]); if x then local a,b,c=Spring.GetProjectileVelocity(w[1]); local d,e,f=Spring.GetProjectileDirection(w[1]); SendToUnsynced("mshot",u[1],x,y,z,d or a,e or b,f or c,w[3]); Spring.Echo("MIS flying",u[1],w[3],("vel %.1f %.1f %.1f dir %.2f %.2f %.2f"):format(a,b,c,d or 0,e or 0,f or 0)) else Spring.Echo("MIS gone before picture",u[1]) end end end
	if n>t0+700 or (hits>=1 and #wait==0 and n>t0+260 and (u.done or 0)>=3) then Spring.Echo("MIS done",u[1],"fired",u.n or 0,"exploded",hits); if Spring.ValidUnitID(cu) then Spring.DestroyUnit(cu,false,true) end if Spring.ValidUnitID(ct) then Spring.DestroyUnit(ct,false,true) end cu=nil end
end
function gadget:ProjectileCreated(p,o,w) local m=model[w]; local u=U[i]; if m and u then u.n=(u.n or 0)+1; if m==u[3] and (u.done or 0)<3 then u.done=(u.done or 0)+1; wait[#wait+1]={p,Spring.GetGameFrame()+({5,9,13})[u.done],m} end end end
function gadget:Explosion(w) if model[w] then hits=hits+1 end end
