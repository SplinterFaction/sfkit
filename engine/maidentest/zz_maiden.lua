-- lays out a Celestial Maiden crash site from the features and pictures it (with ../wrecktest/zz_wreck_widget.lua)
function gadget:GetInfo() return {name="ZZ Maiden",layer=200000,enabled=true} end
if not gadgetHandler:IsSyncedCode() then
	function gadget:Initialize() for _,k in ipairs{"wshot","wend"} do gadgetHandler:AddSyncAction(k,function(_,...) if Script.LuaUI("WreckShot") then Script.LuaUI.WreckShot(k,...) end end) end end
	return end
-- piece, x, z offset from the site centre, heading (degrees)
local SITE={{"maiden_hull1",-260,-120,20},{"maiden_hull2",220,-260,140},{"maiden_engine",330,170,250},{"maiden_bow",-420,260,60},{"maiden_bridge",-40,330,300},{"maiden_spine",60,20,35},
 {"maiden_tank",-560,-330,100},{"maiden_array",520,-40,200},{"maiden_scrap1",-60,-330,0},{"maiden_scrap2",140,230,90},{"maiden_scrap3",-250,120,180},{"maiden_scrap1",560,-300,200},{"maiden_scrap2",-480,20,270},{"maiden_scrap3",330,-60,45},{"maiden_recorder",-120,180,130}}
local sx,sz
local function scan() local best=1e9; for x=1100,Game.mapSizeX-1100,128 do for z=1100,Game.mapSizeZ-1100,128 do local lo,hi=1e9,-1e9
	for a=-700,700,140 do for b=-500,500,125 do local h=Spring.GetGroundHeight(x+a,z+b); lo=math.min(lo,h); hi=math.max(hi,h) end end
	if lo>4 and hi-lo<best then best=hi-lo; sx,sz=x,z end end end Spring.Echo("MAIDEN spot",sx,sz,best) end
function gadget:GameFrame(n)
	if n==30 then scan(); local made=0
		for _,s in ipairs(SITE) do local x,z=sx+s[2],sz+s[3]; local f=Spring.CreateFeature(s[1],x,Spring.GetGroundHeight(x,z),z,math.floor(s[4]/360*65536)); if f then made=made+1 else Spring.Echo("MAIDEN failed",s[1]) end end
		Spring.Echo("MAIDEN made",made,#SITE)
		for i,u in ipairs{"fedbear","fedstorm","lozmammoth","fedcommander"} do local x,z=sx-150+i*70,sz-20; Spring.CreateUnit(u,x,Spring.GetGroundHeight(x,z),z+60,0,0) end end
	if n==120 then local y=Spring.GetGroundHeight(sx,sz); SendToUnsynced("wshot","site",sx,y,sz,60); SendToUnsynced("wshot","site_closer",sx,y,sz,34)
		for _,s in ipairs(SITE) do if not s[1]:find("scrap") or s[2]==-60 then SendToUnsynced("wshot",s[1],sx+s[2],y,sz+s[3],s[1]=="maiden_recorder" and 7 or 20) end end
		SendToUnsynced("wend") end
end
