"""Loz Research Center: a laboratory hive on a vent. A low hex lab on three spider legs, three lab pods with purple windows,
and on top an insect scanner head with feelers and a purple eye that turns while the lab works."""
from loz_eco_kit import *
SC=.42
def pod(r,h,y=0.):
    """lab pod: hex cell, purple window band, low carapace roof"""
    return [stack(hexa(r,False),[(y,-.4),(y+1.,0),(y+h*.4,0),(y+h*.62,0),(y+h*.8,0),(y+h,r*.5)],
        lambda n,p:'dark' if n[1]<-.3 else('glowP' if y+h*.4<p[1]<y+h*.62 and abs(n[1])<.5 else('team' if n[1]>.3 else 'armor2')),caps=(False,True))]
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(hexa(45.,False),2.6,top='armor2',c=.7))
    base.add(stack(hexa(12.,False),[(2.5,0),(2.8,0)],'glowP',caps=(False,True)))                 # vent glow under the lab
    # lab body: raised hex on legs, team carapace roof, purple slit lights
    base.add(stack(hexa(21.,False),[(7.,1.4),(8.4,0),(14.,0),(15.,.8),(19.,7.),(20.,8.4)],
        lambda n,p:'dark' if n[1]<-.3 else('team' if .3<n[1]<.97 else 'armor2'),caps=(True,True)))
    for k in range(6): base.add(box(-4.,4.,10.,11.6,-.4,.4,'glowP').xf(t=(0,0,18.3)).xf(Y(k*60+30)) if False else box(-4.,4.,10.,11.6,17.9,18.5,'glowP').xf(Y(k*60+30)))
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
    s.add(blade([(-5.,2.),(0.,6.),(6.,6.4),(10.,3.4)],[5.,5.6,4.4,2.],[3.,4.,3.,2.],'team','armor2','armor',.6))   # head carapace
    s.add(lathe([(-.6,4.2),(0.,4.2),(1.2,3.4),(1.6,1.6)],['armor2','glowP','glowP'],'z',10,(False,True)).xf(rot('x',-28),(0,6.6,9.)))  # eye
    for x in(-1,1):
        s.add(blade([(2.,7.),(0.,13.),(-4.,18.),(-10.,20.4)],[.9,.8,.7,.5],.9,'armor','dark','armor2',.25).xf(rot('z',x*-14)))
        s.add(lathe([(0.,.9),(1.6,.9)],['glowP'],'z',6).xf(t=(x*-20.4*np.sin(np.radians(14))*0+0,0,0)) if False else None
    base.child('sfxpoint1',(0,40.,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozresearchcenter',radius=49.,height=48.,mid=(0,9.,0),scale=SC,dirt_top=10)
