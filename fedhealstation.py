"""Fed heal station: an open flower nest. Four feather petals open outward round a green-lit landing ring; a slim mast
carries a slowly turning crown of three feather vanes with green lamps under a green beacon (nanopoint1)."""
from bldkit import *
SC=.42
G='glowG'
PALG=dict(FED,glowG=((.25,1.,.35),.2,.12,1))
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(4,29.,22.,30,45),3.,c=.7,foot=.6))
    base.add(lathe([(2.95,20.6),(3.3,20.6),(3.3,19.),(2.95,19.)],[G,G,G],n=40,caps=(False,False)))
    base.add(lathe([(2.9,12.5),(4.4,11.6),(4.4,6.),(6.2,5.4)],['armor2','armor','armor2'],n=20,caps=(False,True)))
    # petals open wide, team on the faces that look up
    pet=blade([(11.5,3.2),(18,8.5),(23.5,15),(26.6,22.5),(27.2,29)],[6,9.5,10.5,7.5,1.5],[2.6,2.3,2,1.5,1],'_b','_b','armor2',.6)
    for f in pet.faces:
        if f.mat=='_b': f.mat='team' if f.n[1]+.45*f.n[2]>0 else 'armor'
    for p in around(4,pet,45): base.add(p)
    for p in around(4,block(-2.4,2.4,3,7,10.5,17,'armor2',.6),45): base.add(p)
    # welcoming walkways between the petals: green chevrons pointing in
    for k in range(4):
        R=lambda p:base.add(p.xf(Y(90*k)))
        R(plate([(-5.5,13),(5.5,13),(6.5,29.5),(-6.5,29.5)],2.9,3.4,'armor2',.25))
        for z in(17.5,23.5):
            for s in(1,-1): R(plate([(s*.5,z),(s*.5,z+1.8),(s*4.2,z+4.6),(s*4.2,z+2.8)],3.3,3.65,G,.15))
        R(lathe([(3.,1.),(4.6,1.),(5.2,.6)],['metal',G],n=8).xf(t=(5.8,0,28)))
        R(lathe([(3.,1.),(4.6,1.),(5.2,.6)],['metal',G],n=8).xf(t=(-5.8,0,28)))
    # mast
    base.add(lathe([(6,4.6),(12,3.8),(33,2.8),(47.5,2.5),(48.5,3.2),(50,3.2)],['armor','team','armor','amber','armor2'],n=10,caps=(False,True)))
    for y in(17,28,39): base.add(lathe([(y,4.2-(y-17)*.05),(y+1.2,3.9-(y-17)*.05)],[G],n=10,caps=(False,False)))
    # turning crown
    c=base.child('spinner',(0,51.5,0))
    c.add(collar(2.2,6.,-.5,1.5,'armor2',14,.3,top='amber'))
    vane=blade([(5.2,.6),(10.6,4.4),(14.2,10),(14.8,15),(13,19)],[3.2,3.6,3.3,2.4,.6],[1.3,1.2,1,.8,.6],'armor','team','armor2',.3)
    for p in around(3,vane): c.add(p)
    for p in around(3,lathe([(-.8,0),(-.5,1.),(.6,1.),(1.,0)],[G,G,G],n=8).xf(t=(0,6.4,11.6))): c.add(p)
    # beacon on top
    base.add(lathe([(50,1.6),(53.5,1.6),(55,2.6),(59,2.6),(62,1.2),(63,0)],['metal',G,G,G,G],n=10,caps=(False,False)))
    base.child('nanopoint1',(0,64,0)); base.child('sfxpoint1',(0,57,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedhealstation',radius=64.,height=20.,mid=(0,3.,0),scale=SC,dirt_top=5,palette=PALG)
