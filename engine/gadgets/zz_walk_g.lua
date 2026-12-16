function gadget:GetInfo() return { name="ZZ Walk", layer=100001, enabled=true } end
if not gadgetHandler:IsSyncedCode() then return end
local U=VFS.Include("testunits.lua"); if not U.walk then return end
local q,e,st={},{},{}
function gadget:GameFrame(n)
	local X,Z=Spring.GetGameRulesParam('mamx'),Spring.GetGameRulesParam('mamz')
	if n==1305 then for _,u in ipairs(Spring.GetTeamUnits(0)) do local nm=UnitDefs[Spring.GetUnitDefID(u)].name; for i,v in ipairs(U) do if v[1]==nm then q[i]=u end end end
		for i,v in ipairs(U) do local u=q[i]; if u then local x,y,z=Spring.GetUnitPosition(u); e[i]=Spring.CreateUnit(v[3],x+60,y,z+v[4],0,1); Spring.SetUnitMaxHealth(e[i],1e7); Spring.SetUnitHealth(e[i],1e7); Spring.GiveOrderToUnit(e[i],CMD.FIRE_STATE,{0},0); Spring.SetUnitAlwaysVisible(e[i],true)
			Spring.GiveOrderToUnit(u,CMD.MOVE,{x,y,math.max(250,z-2000)},0); Spring.SetUnitTarget(u,e[i]); st[i]={slip=0,n=0,low=0,aim={},shots=0,feet={}} end end end
	if n>1305 and n<1600 then for i,u in pairs(q) do if Spring.ValidUnitID(u) and e[i] and Spring.ValidUnitID(e[i]) then local x,y,z=Spring.GetUnitPosition(u); Spring.SetUnitPosition(e[i],x+60,z+math.min(U[i][4],UnitDefs[Spring.GetUnitDefID(u)].maxWeaponRange*.6+(UnitDefs[Spring.GetUnitDefID(u)].maxWeaponRange<10 and 420 or 0))) end end end
	if n>1305 and n%15==0 then for i,u in pairs(q) do if Spring.ValidUnitID(u) and e[i] then Spring.SetUnitTarget(u,e[i]) end end end
	if n>=1430 and n<1560 then for i,u in pairs(q) do if Spring.ValidUnitID(u) and select(4,Spring.GetUnitVelocity(u))*30>UnitDefs[Spring.GetUnitDefID(u)].speed*.8 then local s=st[i]; local m=Spring.GetUnitPieceMap(u)
		for _,f in ipairs{"lfoot","rfoot","foot1","foot2","foot3","foot4","foot5","foot6"} do if m[f] then local x,y,z=Spring.GetUnitPiecePosDir(u,m[f]); local h=y-Spring.GetGroundHeight(x,z); local o=s.feet[f]
			s.hmin=math.min(s.hmin or 1e9,h); s.hmax=math.max(s.hmax or -1e9,h)
			if o and h<.35 and o[3]<.35 then s.slip=s.slip+math.sqrt((x-o[1])^2+(z-o[2])^2); s.n=s.n+1 end; s.feet[f]={x,z,h} end end
			if n>=1450 and n<1490 and i==1 then local t='' for k=1,2 do local f,h=m['foot'..k],m['hip'..k]; local x,y,z=Spring.GetUnitPiecePosition(u,f); local a,b,c=Spring.UnitScript.CallAsUnit(u,Spring.UnitScript.GetPieceRotation,h); t=t..string.format(' | %.1f %.1f %.1f rot %.3f %.3f %.3f',x,y,z,a,b,c) end; local fx,fy,fz=Spring.GetUnitDirection(u); local vx,vy,vz=Spring.GetUnitVelocity(u); local px,py,pz=Spring.GetUnitPosition(u); Spring.Echo('TRACE '..U[i][1]..' '..n..string.format(' dir %.3f %.3f vel %.2f %.2f pos %.1f %.1f',fx,fz,vx,vz,px,pz)..t) end
		for w=1,9 do local b=m["flare"..w] or m["flare"..w.."_1"]; if b then local px,py,pz,dx,dy,dz=Spring.GetUnitPiecePosDir(u,b); local ex,ey,ez=Spring.GetUnitPosition(e[i]); local a=math.deg(math.abs((math.atan2(dx,dz)-math.atan2(ex-px,ez-pz)+math.pi)%(2*math.pi)-math.pi)); if a>8 and n%3==0 then local ux,_,uz=Spring.GetUnitPosition(u); Spring.Echo(string.format('AIMTRACE %s %d err %.0f flare->target %.0f hdg %.0f dist %.0f vel %.1f',U[i][1],n,a,math.deg(math.atan2(ex-px,ez-pz)),Spring.GetUnitHeading(u)/182,math.sqrt((ex-ux)^2+(ez-uz)^2),v or 0)) end if a>(s.aim[w] or 0) then s.aim[w]=a; s.when=n end; s.tilt=math.max(s.tilt or 0,math.abs(dy)) end end
		s.k=(s.k or 0)+1; local vx,_,vz,v=Spring.GetUnitVelocity(u); s.v=v end end end
	if n==1560 then for i,s in pairs(st) do local a=""; for w,d in pairs(s.aim) do a=a..string.format(" gun%d %.1f",w,d) end
		Spring.Echo(string.format("MAM walk (worst at "..(s.when or 0)..") %s frames %d speed %.2f/frame, planted foot slips %.2f/frame, foot height %.1f..%.1f, worst aim error deg:%s",U[i][1],s.k or 0,s.v or 0,s.slip/math.max(1,s.n),s.hmin or 0,s.hmax or 0,a)) end end
end
