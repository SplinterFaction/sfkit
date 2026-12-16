"""Fed heal station: an open flower nest. Four feather petals open outward round a green-lit landing ring; a slim mast
carries a slowly turning crown of three feather vanes with green lamps under a green beacon (nanopoint1)."""
from bldkit import *
SC=.42
G='glowG'
PALG=dict(FED,glowG=((.25,1.,.35),.2,.12,1))
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(4,15.4,11.5,30,45),2.6,c=.6,foot=.5))
    base.add(lathe([(2.55,12.6),(2.9,12.6),(2.9,11.4),(2.55,11.4)],[G,G,G],n=24,caps=(False,False)))
    base.add(lathe([(2.5,10.6),(3.4,9.6),(3.4,4.5),(5.2,4.)],['armor2','armor','armor2'],n=16,caps=(False,True)))
    # petals open outward, team outside
    for p in around(4,blade([(7.5,2.8),(10.8,7),(13.6,13),(15.,19.5),(15.3,24)],[3.6,5.4,5.8,4.4,1.],[1.8,1.6,1.4,1.1,.8],'armor','team','armor2',.4),45): base.add(p)
    for p in around(4,block(-1.4,1.4,2.6,3.2,8.5,14,G,.2),0): base.add(p)      # green runway lights between the petals
    # mast
    base.add(lathe([(4.8,3.6),(9,3.),(33,2.2),(47.5,2.),(48.5,2.8),(50,2.8)],['armor','team','armor','amber','armor2'],n=10,caps=(False,True)))
    for y in(17,28,39): base.add(lathe([(y,2.9),(y+1.,2.6)],[G],n=10,caps=(False,False)))
    # turning crown
    c=base.child('spinner',(0,51.5,0))
    c.add(collar(2.2,4.4,-.5,1.3,'armor2',10,.3,top='amber'))
    vane=blade([(3.8,.5),(7.6,3.6),(10.2,8.4),(10.6,13),(9.4,16)],[2.4,2.6,2.4,1.8,.5],[1.3,1.2,1,.8,.6],'armor','team','armor2',.3)
    for p in around(3,vane): c.add(p)
    for p in around(3,lathe([(-.8,0),(-.5,1.),(.6,1.),(1.,0)],[G,G,G],n=8).xf(t=(0,5.2,8.6))): c.add(p)
    # beacon on top
    base.add(lathe([(50,1.6),(53.5,1.6),(55,2.6),(59,2.6),(62,1.2),(63,0)],['metal',G,G,G,G],n=10,caps=(False,False)))
    base.child('nanopoint1',(0,64,0)); base.child('sfxpoint1',(0,57,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedhealstation',radius=64.,height=20.,mid=(0,3.,0),scale=SC,dirt_top=5,palette=PALG)
