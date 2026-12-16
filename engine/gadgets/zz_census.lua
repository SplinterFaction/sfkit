function gadget:GetInfo() return {name="ZZ census",layer=1e6,enabled=true} end
if not gadgetHandler:IsSyncedCode() then return end
local M={} ; local big={}
function gadget:UnitFinished(u,d,t) local D=UnitDefs[d]; local k=t..' '..D.name; M[k]=(M[k] or 0)+1; if D.name:find('landfac') then local x,_,z=Spring.GetUnitPosition(u); Spring.Echo('CENSUS factory',D.name,'team',t,'frame',Spring.GetGameFrame(),'facing',Spring.GetUnitBuildFacing(u),math.floor(x),math.floor(z)) big[u]=0 end end
function gadget:UnitFromFactory(u,d,t,f) if big[f] then big[f]=big[f]+1; local n=UnitDefs[d].name; local x,_,z=Spring.GetUnitPosition(f); M['exit']=M['exit'] or 0; stuck=stuck or {}; stuck[u]={x,z,Spring.GetGameFrame(),n} end end
function gadget:GameFrame(n) if n%30==0 and stuck then for u,s in pairs(stuck) do if n>s[3]+1800 then if Spring.ValidUnitID(u) then local x,_,z=Spring.GetUnitPosition(u); if math.abs(x-s[1])<110 and math.abs(z-s[2])<110 then Spring.Echo('CENSUS STILL IN YARD',s[4],n) else M.exit=M.exit+1 end end stuck[u]=nil end end end
 if n%9000==0 and n>0 then local L={}; for k,c in pairs(M) do L[#L+1]=k..'='..c end table.sort(L); Spring.Echo('CENSUS',n,table.concat(L,', ')) end end
