function widget:GetInfo() return {name="ZZ Photo",layer=200000,enabled=true,handler=false} end
local U=VFS.Include("testphoto.lua"); local Q={}; local job,wait
-- view presets: build picture (square crop), hero (wide)
local V=U.views or {}; local FRONT={f1landfac=1,f2landfac=1,fedseaplant=1,lozseaplant=1,fedairplant=1,lozairplant=1}
local function pts(u) local P={}
	for p in pairs(Spring.GetUnitPieceList(u)) do local i=Spring.GetUnitPieceInfo(u,p); if i and not i.isEmpty and i.min and i.max and i.max[1]-i.min[1]<2000 then
		local m={Spring.GetUnitPieceMatrix(u,p)}
		if m[16] then for a=1,2 do for b=1,2 do for c=1,2 do local x=(a==1 and i.min or i.max)[1]; local y=(b==1 and i.min or i.max)[2]; local z=(c==1 and i.min or i.max)[3]
			P[#P+1]={m[1]*x+m[5]*y+m[9]*z+m[13],m[2]*x+m[6]*y+m[10]*z+m[14],m[3]*x+m[7]*y+m[11]*z+m[15]} end end end end end end
	return P end
local solve
solve=function(u,v,square,lift)
	local P=pts(u); if #P==0 then return end
	local x,y,z=Spring.GetUnitViewPosition(u); local fx,fy,fz=Spring.GetUnitVectors(u); local R={}
	local f,up,rt=Spring.GetUnitVectors(u); for i,p in ipairs(P) do R[i]={x+rt[1]*-p[1]+up[1]*p[2]+f[1]*p[3],y+rt[2]*-p[1]+up[2]*p[2]+f[2]*p[3],z+rt[3]*-p[1]+up[3]*p[2]+f[3]*p[3]} end
	local head=math.atan2(f[1],f[3]); local a,e=head+math.rad(v.yaw),math.rad(v.pitch+(lift or 0))
	local D={math.sin(a)*math.cos(e),math.sin(e),math.cos(a)*math.cos(e)}            -- towards camera
	local r={math.cos(a),0,-math.sin(a)}; local w={D[2]*r[3]-D[3]*r[2],D[3]*r[1]-D[1]*r[3],D[1]*r[2]-D[2]*r[1]}
	local vf=math.rad(Spring.GetCameraFOV()); local sx,sy=Spring.GetViewGeometry(); local ty=math.tan(vf/2); local tx=square and ty or ty*sx/sy
	local T={x,y,z}; local d=600
	for it=1,40 do local l,h,b,t=1e9,-1e9,1e9,-1e9
		for _,p in ipairs(R) do local q={p[1]-T[1],p[2]-T[2],p[3]-T[3]}; local k=math.max(d-(q[1]*D[1]+q[2]*D[2]+q[3]*D[3]),10)
			local X=(q[1]*r[1]+q[2]*r[2]+q[3]*r[3])/k/tx; local Y=(q[1]*w[1]+q[2]*w[2]+q[3]*w[3])/k/ty; l=math.min(l,X); h=math.max(h,X); b=math.min(b,Y); t=math.max(t,Y) end
		local cx,cy=(l+h)/2*tx*d-(v.sx or 0)*tx*d,(b+t)/2*ty*d-(v.sy or 0)*ty*d
		for i=1,3 do T[i]=T[i]+(r[i]*cx+w[i]*cy)*.8 end
		d=d*(1+(math.max((h-l)/2,(t-b)/2)/v.fill-1)*.7) end
	local px,py,pz=T[1]+D[1]*d,T[2]+D[2]*d,T[3]+D[3]*d; local g=math.max(0,Spring.GetGroundHeight(px,pz))+34; if py<g and (lift or 0)<40 then return solve(u,v,square,(lift or 0)+3) end
	local e2={T[1]-px,T[2]-py,T[3]-pz}; local L=math.sqrt(e2[1]^2+e2[2]^2+e2[3]^2); for i=1,3 do e2[i]=e2[i]/L end
	return {name="free",mode=4,px=px,py=py,pz=pz,rx=math.asin(e2[2]),ry=math.atan2(e2[1],e2[3])+0,rz=0,vx=0,vy=0,vz=0,avx=0,avy=0,avz=0,dx=e2[1],dy=e2[2],dz=e2[3]}
end
local cs
local function Shot(k,name,u,kind,tag)
	if k=="photo_end" then Q[#Q+1]={quit=true} return end
	Spring.SendCommands("pause 1")
	for _,v in ipairs((V[kind] or V.land)[tag:sub(1,1)]) do if FRONT[name] and v.id=='h' then v={id='h',yaw=34,pitch=24,fill=.84} end Q[#Q+1]={name=name,u=u,v=v,tag=tag..v.id,square=v.square} end
end
function widget:Initialize() widgetHandler:RegisterGlobal("PhotoShot",Shot); Spring.SendCommands("setmaxspeed 3","setminspeed 2"); local a,b,c=gl.GetSun("pos"); Spring.Echo("PHOTO sun",a,b,c) end
local n=0; local hid
function widget:Update()
	if not hid and Spring.GetGameFrame()>10 then hid=true; if not Spring.IsGUIHidden() then Spring.SendCommands("hideinterface") end end
	if not job and #Q>0 and (Q[1].quit or select(3,Spring.GetGameSpeed())) then job=table.remove(Q,1); n=0; if job.quit then Spring.SendCommands("quitforce") return end; cs=Spring.ValidUnitID(job.u) and solve(job.u,job.v,job.square) or nil end
	if job and cs then if n<6 then cs=solve(job.u,job.v,job.square) or cs end Spring.SetCameraState(cs,0); n=n+1
		if n==10 then Spring.Echo("PHOTO SHOT",job.name,job.tag); Spring.SendCommands("screenshot png") end
		if n==15 then job=nil; cs=nil; if #Q==0 then Spring.SendCommands("pause 0") end end
	elseif job then Spring.Echo("PHOTO SKIP",job.name,job.tag); job=nil; if #Q==0 then Spring.SendCommands("pause 0") end end
end
