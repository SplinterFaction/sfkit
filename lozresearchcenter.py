"""Loz Research Center: a laboratory hive on a vent. A low hex lab on three spider legs, three lab pods with purple windows,
and on top an insect scanner head with feelers and a purple eye that turns while the lab works."""
from loz_eco_kit import *
SC=.42
def pod(r,h,y=0.):
    """lab pod: low hex cell with purple slit windows, a ring of roof plates round a glowing purple crystal (not a barracks roof)"""
    out=[stack(hexa(r,False),[(y,-.4),(y+1.,0),(y+h*.3,0),(y+h*.42,0),(y+h*.6,0),(y+h*.66,.7)],
        lambda n,p:'dark' if n[1]<-.3 else('glowP' if y+h*.3<p[1]<y+h*.42 and abs(n[1])<.5 else 'armor2'),caps=(False,True))]
    out.append(stack(hexa(r*.9,False),[(y+h*.66,0),(y+h*.82,r*.36)],lambda n,p:'armor' if n[1]<.97 else 'dark',caps=(False,True)))
    out.append(stack(hexa(r*.36,True),[(y+h*.8,0),(y+h*.98,0),(y+h*1.25,r*.29)],'glowP',caps=(False,False)))
    return out
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(hexa(45.,False),2.6,top='armor2',c=.7))
    base.add(stack(hexa(12.,False),[(2.5,0),(2.8,0)],'glowP',caps=(False,True)))                 # vent glow under the lab
    # lab body: raised hex on legs, team carapace roof, purple slit lights
    base.add(stack(hexa(21.,False),[(7.,1.4),(8.4,0),(14.,0),(15.,.8),(19.,7.),(20.,8.4)],
        lambda n,p:'dark' if n[1]<-.3 else('team' if .3<n[1]<.97 else 'armor2'),caps=(True,True)))
    for k in range(6): base.add(box(-4.,4.,10.,11.6,17.9,18.5,'glowP').xf(Y(k*60+30)))
    base.add(lathe([(2.6,5.),(7.4,4.)],['metal'],n=6,phase=0,caps=(False,False),smooth=False))      # vent riser
    for a in(60,180,300):
        for p in claw(16.,42.,12.,6.,'armor','armor'): base.add(p.xf(Y(a)))
    for a in(0,120,240):
        for p in pod(8.6,13.,2.5): base.add(p.xf(t=(0,0,33.)).xf(Y(a)))
        base.add(beam((0,8.,19.),(0,8.,26.),3.,2.6,'armor2').xf(Y(a)))
    base.add(lathe([(19.8,7.),(22.,7.),(23.,5.6)],['armor2','armor2'],n=8,phase=0,caps=(False,True),smooth=False))
    # scanner head: turns, insect head with two feelers and a purple eye
    s=base.child('scanner',(0,23.,0))
    s.add(collar(0,6.4,0,1.6,'armor2',8,.3,phase=0,top='amber'))
    s.add(blade([(-8.,2.),(0.,7.),(7.,7.6),(12.,4.)],[6.,7.,6.,3.],[3.5,4.6,4.,2.6],'team','armor2','armor',.7))   # head carapace
    r=7.4; dsh=lathe([(-r*.2,r*.22),(0,r*.45),(r*.35,r),(r*.45,r),(r*.15,r*.42),(r*.05,0)],['armor2','armor','armor2','glowP','glowP'],'z',12,(True,False))
    s.add(dsh.xf(rot('x',-40),(0,10.,9.)))                                             # scanner dish, purple inside, looks up and ahead
    s.add(lathe([(0,.5),(r*.7,.3),(r*.8,.7),(r*.95,0)],['dark','glowP','glowP'],'z',6,(True,False)).xf(rot('x',-40),(0,10.,9.)))   # feed horn
    for x in(-1,1):                                                                     # feelers with purple tips
        R=rot('z',x*-16)
        s.add(blade([(-4.,6.),(-6.,13.),(-10.,19.),(-16.,22.)],[1.3,1.1,.9,.6],1.3,'armor','dark','armor2',.3).xf(t=(x*3.,0,0)).xf(R))
        s.add(lathe([(-1.2,1.2),(1.2,1.2),(1.8,.5)],['glowP','glowP'],'z',6,(True,True)).xf(R,R@np.array([x*3.,22.,-16.])))
    base.child('sfxpoint1',(0,40.,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozresearchcenter',radius=49.,height=48.,mid=(0,9.,0),scale=SC,dirt_top=10)
