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
    base.add(plinth(hexa(64,False),5.5,top='armor2',c=1.2,foot=1.6))
    base.add(stack(hexa(33,True),[(5.4,0),(9,0),(10,1)],lambda n,p:'armor' if n[1]>.5 else 'armor2',caps=(False,True)))
    for a in(0,120,240):                                                               # capped cells
        put(base,[p.xf(t=(0,0,42.5)) for p in capcell(19.5,34,18,'glowC',5.4)],a)
        put(base,block(-5,5,9,20,22,26,'armor2',.8),a)
    for a in(60,180,300):                                                              # cooling towers
        put(base,tower(18,54,5.4).xf(t=(0,0,44)),a)
        put(base,pipe([(0,14,29),(0,26,24),(0,26,19)],2.6,'metal',8,(False,False),'amber'),a)
    for k in range(6):
        put(base,claw(52,64.6,17,9,'armor','armor2'),k*60)
    # core: hex body, green column, crown
    base.add(stack(hexa(21,False),[(9.5,0),(38,0),(40,1.4),(41,3)],lambda n,p:'team' if .3<n[1]<.99 else('armor2' if abs(n[1])<.3 else 'armor'),caps=(False,True)))
    for p in core(13.5,30,40.5,'glowG',6,'armor2',6,.82): base.add(p)
    base.add(stack(hexa(19,False),[(68,1.6),(70,0),(73,0),(76,3.5)],lambda n,p:'team' if .3<n[1]<.99 else('dark' if n[1]<-.3 else 'armor'),'y'))
    base.add(stack(hexa(8,False),[(75.6,0),(77,0),(77.6,.8)],'glowG',caps=(False,True)))
    for k in range(6):                                                                 # the cup: three big and three small ribs
        big=k%2==0; P=[(15,74),(27,83),(37,97),(41.5,111),(38,124)] if big else [(15,74),(24,83),(31,95),(32,105)]
        W=[6,8.5,9.5,8,2.6] if big else [3.4,4.2,3.8,1.8]; T=[4.4,4.2,3.8,3.2,2.2] if big else [3,2.8,2.4,1.8]
        put(base,mandible(P,W,T,'armor2','team' if big else 'armor','armor2',.6),k*60)
        if big: put(base,cuffs(P,W,T,(.45,),'amber',1.,1.),k*60)
    r=base.child('ring1',(0,58,0)); r.add(collar(18.6,27,-2,2,'armor2',6,.6,phase=0,top='amber'))
    for p in around(3,block(-3,3,-1.6,2.8,21,27.5,'armor',.6),60): r.add(p)
    for p in around(3,block(-2,2,2.7,3.2,22,26.5,'glowC',.3),60): r.add(p)
    base.child('sfxpoint1',(0,101.4,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozcoldfusionpowerplant',radius=138.,height=128.,mid=(0,44.,0),scale=SC,dirt_top=11,palette=GLOWG)
