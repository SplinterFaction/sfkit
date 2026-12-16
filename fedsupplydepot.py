"""Fed Supply Depot: a nest holding up a round landing pad on three feathered struts; crates on the front lobe,
two living blocks on the rear lobes, a control mast with a turning radar."""
from fed_eco_kit import *
SC=.45
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(3,35,26,42),4,c=.8))
    # landing tower
    base.add(lathe([(3.8,8.4),(7,8.4),(8,6.6),(29,5.6),(32.6,8.6),(34,13)],['armor2','armor2','metal','armor2','armor2'],n=12,caps=(False,False)))
    base.add(lathe([(17,6.1),(19.5,6.1)],['amber'],n=12,caps=(False,False)))
    for p in pad(18.5,33.8,2.4,16): base.add(p)
    d('hazard','base',(0,36.4,-12.2),(0,1,0),(0,0,1),9,2.2,False)
    d('text','base',(0,36.4,12),(0,1,0),(0,0,-1),7,3.6,False,text='SUP')
    strut=blade([(31,3.8),(31.6,12),(28.4,22),(22.4,29.4),(16.4,33)],[6,6.6,6,4.4,3.4],[2.4,2.2,2,1.8,1.6],'team','armor2','armor',.5)
    for a in(60,180,300): base.add(strut.xf(Y(a)))
    # crates on the front lobe
    C=[]
    for x,z,h,l in((-7.5,24,6.4,'amber'),(0,25,6.4,'team'),(7.5,24,6.4,'armor2'),(-3.8,23.6,5.4,'team'),(3.8,24.4,5.4,'amber')):
        y0=4 if h>6 else 10.4
        for p in crate(x-3.3,x+3.3,y0,y0+h,z-3.6,z+3.6,l,.45): C.append(p)
    for p in C: base.add(p)
    base.add(box(-12,12,4,4.4,16.5,32.5,'armor2',('-y',)))
    d('hazard','base',(0,4.4,17.8),(0,1,0),(0,0,1),22,1.6,False)
    # two living blocks on the rear lobes: crescents with window bands, team roofs
    for s in(1,-1):
        a=np.radians(120*s); ca,sa=np.cos(a),np.sin(a)
        pl=[(np.sin(a+np.radians(t))*r,np.cos(a+np.radians(t))*r) for t,r in((-20,21),(20,21),(24,27),(16,32.5),(-16,32.5),(-24,27))]
        base.add(hab(pl,4,20,'team',(11,13.4)))
        base.add(hab([(np.sin(a+np.radians(t))*r,np.cos(a+np.radians(t))*r) for t,r in((-10,24),(10,24),(9,29),(-9,29))],20,25.5,'armor',(21.5,23.5),.6))
    # control mast on the left block with a turning radar
    mx,mz=np.sin(np.radians(-120))*26.5,np.cos(np.radians(-120))*26.5
    base.add(lathe([(25.4,2.2),(46,1.3),(48.6,1.3)],['armor2','dark'],n=8,caps=(False,True)).xf(t=(mx,0,mz)))
    base.add(lathe([(38,2.4),(39.4,2.4)],['amber'],n=8).xf(t=(mx,0,mz)))
    r=base.child('radar',(mx,48.6,mz))
    r.add(lathe([(0,1.6),(1.6,1.6),(2.2,1.)],['amber','metal'],n=8,caps=(False,True)))
    r.add(block(-6.4,6.4,2.,4.8,-.8,.8,lambda n,p:'team' if n[2]>.5 else 'armor2',.4,'x'))
    r.add(box(-.5,.5,4.8,7.8,-.4,.4,'dark')); r.add(box(-.8,.8,7.8,8.6,-.6,.6,'glowR',('-y',)))
    base.child('sfxpoint1',(0,42,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedsupplydepot',radius=27.9,height=38.,mid=(0,17.,0),scale=SC,dirt_top=10/SC,palette=FED)
