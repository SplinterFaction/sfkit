"""Loz Cold Fusion Generator: a great hive. Three capped cells and three cooling towers round a tall green core;
a cup of six ribs on top holds the cold plasma, a heavy ring turns round the core's waist."""
from loz_power_kit import *
SC=.9
def tower(r,h,y0):
    lv=[(y0,0),(y0+h*.3,r*.2),(y0+h*.58,r*.3),(y0+h*.66,r*.3),(y0+h*.9,r*.17),(y0+h,r*.14),(y0+h,r*.28),(y0+h-2.6,r*.28)]
    def m(n,p):
        if p[1]>y0+h-2.7 and n[1]>.9: return 'glowG'
        if y0+h*.58<p[1]<y0+h*.66: return 'glowC'
        if p[1]>y0+h-3: return 'armor2' if n[1]<.9 else 'team'
        return 'team' if n[1]>.5 or p[1]>y0+h*.66 else 'armor'
    return stack(hexa(r,False),lv,m,caps=(False,True))
def build():
    base=Piece('base',(0,0,0)); D=[]
    PL=ngon(6,124,0,sx=1.12)
    base.add(plinth(PL,6,top='armor2',c=1.4,foot=2))
    base.add(stack(hexa(52,True),[(5.9,0),(10,0),(11.2,1.2)],lambda n,p:'armor' if n[1]>.5 else 'armor2',caps=(False,True)))
    for a in(0,120,240):                                                               # capped cells
        put(base,[p.xf(t=(0,0,70)) for p in capcell(30,38,23,'glowC',5.9)],a)
        put(base,block(-7,7,10,22,30,40,'armor2',1.),a)
    for a in(60,180,300):                                                              # cooling towers
        put(base,tower(28,64,5.9).xf(t=(0,0,72)),a)
        put(base,pipe([(0,16,46),(0,30,40),(0,30,29)],3.6,'metal',8,(False,False),'amber'),a)
    for k in range(6):                                                                 # outer ring: cyan heat cells and capped cells at the edge mids, fed by pipes
        mx,mz=(np.array(PL[k])+np.array(PL[(k+1)%6]))/2; a=np.degrees(np.arctan2(mx,mz)); R=np.hypot(mx,mz)*.82
        if k%2==0: put(base,[p.xf(t=(0,0,R)) for p in opencell(18,15,'glowC',4,5.9)],a)
        else: put(base,[p.xf(t=(0,0,R)) for p in capcell(17,18,12,'glowC',5.9,cap=('armor','team','glowG'))],a)
        put(base,pipe([(0,9,R-15),(0,9,36)],3,'metal',8,(False,False),'amber'),a)
    for x,z in PL:                                                                     # claws at the plinth corners
        R=np.hypot(x,z); put(base,claw(R-42,R-4,24,14,'armor','armor2'),np.degrees(np.arctan2(x,z)))
    # core: hex body, green column, crown
    base.add(stack(hexa(32,False),[(10,0),(38,0),(40,1.8),(41.5,4.5)],lambda n,p:'team' if .3<n[1]<.99 else('armor2' if abs(n[1])<.3 else 'armor'),caps=(False,True)))
    for p in core(20,30,40.5,'glowG',6,'armor2',6,.82): base.add(p)
    base.add(stack(hexa(29,False),[(68,2.2),(70,0),(73,0),(76,4.5)],lambda n,p:'team' if .3<n[1]<.99 else('dark' if n[1]<-.3 else 'armor'),'y'))
    base.add(stack(hexa(12,False),[(75.6,0),(77,0),(77.8,1)],'glowG',caps=(False,True)))
    for k in range(6):                                                                 # the cup: three big and three small ribs
        big=k%2==0; P=[(24,74),(40,84),(55,98),(62,112),(57,126)] if big else [(24,74),(36,84),(46,96),(48,107)]
        W=[9,13,14,12,4] if big else [5,6.5,6,2.8]; T=[6,6,5.5,4.6,3] if big else [4.4,4,3.4,2.4]
        put(base,mandible(P,W,T,'armor2','team' if big else 'armor','armor2',.9),k*60)
        if big: put(base,cuffs(P,W,T,(.45,),'amber',1.4,1.6),k*60)
    r=base.child('ring1',(0,58,0)); r.add(collar(30,42,-2.5,2.5,'armor2',6,.7,phase=0,top='amber'))
    for p in around(3,block(-4.5,4.5,-2,3.4,34,44.5,'armor',.8),60): r.add(p)
    for p in around(3,block(-3,3,3.3,3.9,35.5,43,'glowC',.4),60): r.add(p)
    base.child('sfxpoint1',(0,101.4,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozcoldfusionpowerplant',radius=138.,height=128.,mid=(0,44.,0),scale=SC,dirt_top=11,palette=GLOWG)
