function widget:GetInfo() return {name="ZZ Missile",layer=200000,enabled=true} end
local Q,job,n,hid={},nil,0,false
local L={neutralmissilex1=16,neutralmissilex2=32,neutralmissilex3=48,neutralmissilex4=64}
local function Shot(k,name,x,y,z,a,b,c,m) if k=="mend" then Q[#Q+1]={quit=true} return end
	Spring.SendCommands("pause 1"); local l=math.sqrt(a*a+b*b+c*c); Q[#Q+1]={name=name,m=m,p={x,y,z},d={a/l,b/l,c/l}}; if b<.9 then Q[#Q+1]={name=name,m=m,p={x,y,z},d={a/l,b/l,c/l},top=true} end end
function widget:Initialize() widgetHandler:RegisterGlobal("MissileShot",Shot); Spring.SendCommands("setmaxspeed 2","setminspeed 1") end
function widget:Update()
	if not hid and Spring.GetGameFrame()>10 then hid=true; if not Spring.IsGUIHidden() then Spring.SendCommands("hideinterface") end end
	if not job and #Q>0 then job=table.remove(Q,1); n=0; if job.quit then Spring.SendCommands("quitforce") return end end
	if not job then return end
	local D=job.top and {.02,1,.02} or {.75,.55,.45}; local r=L[job.m]*(job.top and 4.2 or 2.6); local q=math.sqrt(D[1]^2+D[2]^2+D[3]^2); for i=1,3 do D[i]=D[i]/q end
	local l=L[job.m]*.44; local T={job.p[1]+job.d[1]*l,job.p[2]+job.d[2]*l,job.p[3]+job.d[3]*l}
	Spring.SetCameraState({name="free",mode=4,px=T[1]+D[1]*r,py=T[2]+D[2]*r,pz=T[3]+D[3]*r,rx=math.asin(-D[2]),ry=math.atan2(-D[1],-D[3]),rz=0,vx=0,vy=0,vz=0,avx=0,avy=0,avz=0,dx=-D[1],dy=-D[2],dz=-D[3]},0); n=n+1
	if n==10 then Spring.Echo("MIS SHOT",job.name,job.m,job.top and "top" or "side"); Spring.SendCommands("screenshot png") end
	if n==15 then job=nil; if #Q==0 then Spring.SendCommands("pause 0") end end
end
