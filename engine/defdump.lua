-- writes every property of every unit, weapon and feature definition to the log (DD lines), to compare before and after a cleanup
function gadget:GetInfo() return {name="ZZ DefDump",layer=0,enabled=true} end
if not gadgetHandler:IsSyncedCode() then return end
local function val(v,d) if type(v)=="table" then if d>3 then return "{}" end local t={} for k,x in pairs(v) do if type(x)~="function" and k~="id" and k~="weaponDef" and k~="wDefId" then t[#t+1]=tostring(k).."="..val(x,d+1) end end table.sort(t) return "{"..table.concat(t,",").."}" end return tostring(v) end
function gadget:Initialize()
 for _,d in pairs(UnitDefs) do for k,v in d:pairs() do if k~="id" and k~="next" and k~="pairs" then
   if k=="buildOptions" then local b={} for _,o in ipairs(v) do b[#b+1]=UnitDefs[o].name end v=table.concat(b," ")
   elseif k=="weapons" then local b={} for _,w in ipairs(v) do b[#b+1]=WeaponDefs[w.weaponDef].name end v=table.concat(b," ") end
   if type(v)~="function" then Spring.Echo("DD U "..d.name.." "..tostring(k).." "..val(v,0):gsub("\n","~")) end end end end
 for _,d in pairs(WeaponDefs) do for k,v in d:pairs() do if k~="id" and type(v)~="function" then Spring.Echo("DD W "..d.name.." "..tostring(k).." "..val(v,0):gsub("\n","~")) end end end
 for _,d in pairs(FeatureDefs) do Spring.Echo("DD F "..d.name.." "..tostring(d.modelname).." "..tostring(d.metal).." "..tostring(d.energy).." "..tostring(d.reclaimTime)) end
end
