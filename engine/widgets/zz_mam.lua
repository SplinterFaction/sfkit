function widget:GetInfo() return { name="ZZ MamCam", layer=100000, enabled=true } end
-- frame = {target dx, dz, distance, pitch from horizon (deg), yaw}
local U=VFS.Include("testunits.lua"); local S={}
local lo,hi=1e9,-1e9; for _,u in ipairs(U) do lo=math.min(lo,u[2]-u[5]); hi=math.max(hi,u[2]+u[5]) end
local mx,w=(lo+hi)/2,(hi-lo); local D=math.max(w*1.0,420)
S[150]={mx,-110,D,66,0}; S[175]={mx,-110,D*2,66,0}
for i,u in ipairs(U) do S[150+50*i]={u[2],0,u[5]*4.6,38,32,u[5]*.35}; S[175+50*i]={u[2],-60,u[5]*3+190,80,0} end
S[700]={mx,110,D,58,10}; S[760]={mx,110,D,58,-12}; S[820]={mx,110,D*.8,45,25}; S[880]={mx,110,D,58,0}; S[1240]={mx,120,D*.8,32,35}
if U.walk then for k=0,math.max(5,#U-1) do local i=k%#U+1; for j=0,(#U<3 and 1 or 0) do S[1430+k*(#U<4 and 30 or 22)+j*14]={0,0,U[i][5]*5.5,k%2==0 and 14 or 40,k%2==0 and 90 or 60,U[i][5]*.6,name=U[i][1]} end end end
if U.air then for k in pairs(S) do S[k]=nil end
	S[200]={0,-200,w*.75,60,0}
	for i,u in ipairs(U) do local o=(i-1)*math.floor(24); for j,v in ipairs{{620,30,40},{760,80,0},{905,20,200},{1050,14,90},{1200,-18,30}} do S[v[1]+math.floor((i-1)*130/#U)]={0,0,u[5]*(v[2]==80 and 4.2 or 3.4),v[2],v[3],name=u[1],fly=true} end end end
if U.ship then for k in pairs(S) do S[k]=nil end
	S[230]={mx,0,math.max(w*1.1,250),55,0}
	for i,u in ipairs(U) do for j,v in ipairs{{300,30,35},{420,78,0},{700,28,-40},{860,60,20},{1080,30,150},{1230,12,80}} do S[v[1]+math.floor((i-1)*110/#U)]={0,0,u[5]*(v[2]==78 and 5 or 4.2),v[2],v[3],name=u[1],fly=true} end end end
if U.bld then for k in pairs(S) do S[k]=nil end
	S[230]={mx,0,math.max(w*1.1,250),55,0}; S[850]={mx,60,math.max(w*1.1,250),50,-15}
	for i,u in ipairs(U) do for j,v in ipairs{{300,32,35},{460,80,0},{960,28,-40}} do S[v[1]+math.floor((i-1)*130/#U)]={u[2],0,u[5]*(v[2]==80 and 4.6 or 3.8),v[2],v[3],u[5]*.5} end end end
local function cam(c)
	if c.fly then for _,u in ipairs(Spring.GetAllUnits()) do if UnitDefs[Spring.GetUnitDefID(u)].name==c.name then local x,y,z=Spring.GetUnitViewPosition(u); local p,a=math.rad(c[4]),math.rad(c[5]); local dx,dy,dz=math.sin(a)*math.cos(p),math.sin(p),math.cos(a)*math.cos(p)
		Spring.SetCameraState({name="free",mode=4,px=x+dx*c[3],py=y+dy*c[3],pz=z+dz*c[3],rx=-p,ry=math.pi+a,rz=0,vx=0,vy=0,vz=0,avx=0,avy=0,avz=0,dx=-dx,dy=-dy,dz=-dz},0) return end end return end
	if c.name then for _,u in ipairs(Spring.GetAllUnits()) do if UnitDefs[Spring.GetUnitDefID(u)].name==c.name then local x,_,z=Spring.GetUnitPosition(u); c[1]=x-(Spring.GetGameRulesParam('mamx') or 3000); c[2]=z-(Spring.GetGameRulesParam('mamz') or 3000) end end end
	local p,y=math.rad(c[4]),math.rad(c[5]); local x,z=(Spring.GetGameRulesParam('mamx') or 3000)+c[1],(Spring.GetGameRulesParam('mamz') or 3000)+c[2]; local g=Spring.GetGroundHeight(x,z)+(c[6] or 5)
	local dx,dy,dz=math.sin(y)*math.cos(p),math.sin(p),math.cos(y)*math.cos(p)
	Spring.SetCameraState({name="free",mode=4,px=x+dx*c[3],py=g+dy*c[3],pz=z+dz*c[3],rx=-p,ry=math.pi+y,rz=0,vx=0,vy=0,vz=0,avx=0,avy=0,avz=0,dx=-dx,dy=-dy,dz=-dz},0)
end
local cur
local hold
function widget:Update() if cur then cam(cur) end
	if hold then hold=hold+1; if hold==6 then Spring.SendCommands("screenshot png") elseif hold==10 then hold=nil; Spring.SendCommands("pause 0") end end end
function widget:GameFrame(n)
	if (U.air or U.ship or U.bld) and S[n] then cur=S[n]; hold=0; Spring.SendCommands("pause 1"); return end
	if n==100 then if not Spring.IsGUIHidden() then Spring.SendCommands("hideinterface") end end
	for k=n,n+((U.air or U.ship or U.bld) and 12 or 20) do if S[k] then cur=S[k] break end end
	if S[n] then local a,b,c=Spring.GetCameraDirection(); Spring.Echo("MAM shot",n,S[n][5],a,b,c); Spring.SendCommands("screenshot png") end
	if n==(U.walk and 1620 or (U.air or U.ship or U.bld) and 1400 or 1320) then Spring.SendCommands("quitforce") end
end
