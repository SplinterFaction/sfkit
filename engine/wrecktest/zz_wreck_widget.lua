function widget:GetInfo() return {name="ZZ Wreck",layer=200000,enabled=true} end
local Q,job,n,hid={},nil,0,false
local function Shot(k,name,x,y,z,s) if k=="wend" then Q[#Q+1]={quit=true} return end Spring.SendCommands("pause 1"); Q[#Q+1]={name=name,p={x,y,z},s=math.max(40,(s or 4)*8)} end
function widget:Initialize() widgetHandler:RegisterGlobal("WreckShot",Shot); Spring.SendCommands("setmaxspeed 20","setminspeed 8") end
function widget:Update()
	if VFS.FileExists("testfight.lua") and Spring.GetGameFrame()>2420 then Spring.SendCommands("quitforce") return end
	if not hid and Spring.GetGameFrame()>10 then hid=true; if not Spring.IsGUIHidden() then Spring.SendCommands("hideinterface") end end
	if not job and #Q>0 then job=table.remove(Q,1); n=0; if job.quit then Spring.SendCommands("quitforce") return end end
	if not job then return end
	local D={.35,.85,.6}; local q=math.sqrt(D[1]^2+D[2]^2+D[3]^2); local r=job.s*2.1; for i=1,3 do D[i]=D[i]/q end; local T=job.p
	Spring.SetCameraState({name="free",mode=4,px=T[1]+D[1]*r,py=T[2]+D[2]*r,pz=T[3]+D[3]*r,rx=math.asin(-D[2]),ry=math.atan2(-D[1],-D[3]),rz=0,vx=0,vy=0,vz=0,avx=0,avy=0,avz=0,dx=-D[1],dy=-D[2],dz=-D[3]},0); n=n+1
	if n==12 then Spring.Echo("MIS SHOT "..job.name); Spring.SendCommands("screenshot png") end
	if n==17 then job=nil; if #Q==0 then Spring.SendCommands("pause 0") end end
end
