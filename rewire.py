"""python3 rewire.py <game repo> <shared name>...: builders, hotkeys, converters, effects, pictures and the mission use fed<name>/loz<name> instead of the shared unit. Prints the changed files."""
import sys,re,os,shutil,glob
R=sys.argv[1]+'/'; N=sys.argv[2:]; ch=[]
def edit(p,f):
    s=open(R+p,newline='').read(); t=f(s)
    if t!=s: open(R+p,'w',newline='').write(t); ch.append(p)
def lists(s):
    out=[]; side=None
    for l in s.splitlines(True):
        m=re.match(r'\s*Shared\.buildList(Fed|Loz|f1|f2)',l,re.I)
        if m: side='fed' if m[1].lower() in('fed','f1') else 'loz'
        elif re.match(r'\s*Shared\.',l): side=None
        for n in N:
            if side: l=l.replace(f'[[{n}]]',f'[[{side}{n}]]')
        out.append(l)
    return ''.join(out)
edit('Gamedata/unitdefs_pre.lua',lists)
def twice(s):                                                                 # "name = value," lines appear once per side
    for n in N: s=re.sub(rf'(?m)^([ \t]*){n}(\s*=[^\r\n]*(?:\r?\n))',lambda m:(m[0] if n=='geometalmaker' else '')+m[1]+'fed'+n+m[2]+m[1]+'loz'+n+m[2] if 'fed'+n not in s else m[0],s,count=0 if n=='geometalmaker' else 1)
    return s
edit('LuaUI/Configs/evo_buildHotkeysConfig.lua',twice); edit('Gamedata/configs/metal_makers.lua',twice)
if 'blackholepowerplant' in N:
    def lups(s):
        if 'fedblackholepowerplant' in s: return s
        m=re.search(r'(?ms)^\tblackholepowerplant = \{.*?^\t\},\r?\n',s); b=m[0]; return s.replace(b,b.replace('blackhole','fedblackhole',1)+'\r\n'*('\r\n' in b)+'\n'*('\r\n' not in b)+b.replace('blackhole','lozblackhole',1))
    edit('LuaUI/Configs/lupsunitfxs.lua',lups)
def mission(s):
    for n in N: s=s.replace(f'unitDef = "{n}"',f'unitDef = "loz{n}"'); s=re.sub(rf'(?m)^(\s*)"{n}",',rf'\1"fed{n}",',s)   # its AI is Loz, its player Fed
    return s
edit('missions/24dbb38d-ec05-4cc0-ba35-05cb4f8acc8b/mission.lua',mission)
for n in N:
    for a,b in(('Unitpics/%s.png',)*2,('Unitpics/dds/%s.dds',)*2,('unitpics-hero/%s-hero.png',)*2):
        if os.path.exists(R+a%n):
            for f in('fed','loz'):
                if not os.path.exists(R+b%(f+n)): shutil.copyfile(R+a%n,R+b%(f+n))
                ch.append(b%(f+n))
print('\n'.join(ch))
