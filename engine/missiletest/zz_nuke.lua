-- launches the commnuke weapon's missile by hand and pictures it in flight (with ../wrecktest/zz_wreck_widget.lua)
function gadget:GetInfo() return {name="ZZ Nuke",layer=200000,enabled=true} end
if not gadgetHandler:IsSyncedCode() then
	function gadget:Initialize() for _,k in ipairs{"wshot","wend"} do gadgetHandler:AddSyncAction(k,function(_,...) if Script.LuaUI("WreckShot") then Script.LuaUI.WreckShot(k,...) end end) end end
	return end
local p,t0
function gadget:GameFrame(n)
	if n==60 then local x,z=3000,3000; local y=Spring.GetGroundHeight(x,z)+60; p=Spring.SpawnProjectile(WeaponDefNames.commnuke.id,{pos={x,y,z},speed={0,1,0},["end"]={x+2500,Spring.GetGroundHeight(x+2500,z+1200),z+1200},team=0,ttl=900,tracking=false}); t0=n; Spring.Echo("NK spawned",tostring(p)) end
	if p and (n==t0+4 or n==t0+40 or n==t0+90 or n==t0+130) then local x,y,z=Spring.GetProjectilePosition(p); if x then local a,b,c=Spring.GetProjectileDirection(p); Spring.Echo(("NK at %d %d %d dir %.2f %.2f %.2f"):format(x,y,z,a,b,c)); SendToUnsynced("wshot","enuke",x,y,z,9) else Spring.Echo("NK gone",n) end end
	if n==260 then SendToUnsynced("wend") end
end
