"""Fed Medium Supply Depot: two landing pads fore and aft on feathered struts, living blocks between them,
a control tower with a turning radar in the middle, crates on the side lobes."""
from fed_eco_kit import *
SC=.6
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    pl=[(x*.86,z) for x,z in notched(6,60,49,22,0)]
    base.add(plinth(pl,5,c=1.,foot=1.6))
    for s in(1,-1):
        z=33*s
        base.add(lathe([(4.8,8),(8,8),(9,6.4),(22,5.6),(25.4,8),(26.4,12)],['armor2','armor2','metal','armor2','armor2'],n=12,caps=(False,False)).xf(t=(0,0,z)))
        for p in pad(22.5,26.2,2.4,18): base.add(p.xf(t=(0,0,z)))
        for a in(0,120,240):                                                         # three struts under each pad
            base.add(blade([(25,4.8),(26.4,12),(24.2,19.6),(20,24.4),(15.6,26.4)],[5,5.6,5,3.8,2.8],[2.4,2.2,2,1.8,1.4],'team','armor2','armor',.5).xf(Y(a+(0 if s>0 else 180))).xf(t=(0,0,z)))
        d('hazard','base',(0,28.8,z-11.6*s),(0,1,0),(0,0,s),11,2.4,False)
    # living blocks between the pads
    for s in(1,-1):
        base.add(hab([(s*14,-8.6),(s*40,-8.6),(s*44,-4),(s*44,4),(s*40,8.6),(s*14,8.6)],5,22,'team',(12.5,15)))
        base.add(hab([(s*18,-5.6),(s*34,-5.6),(s*36,0),(s*34,5.6),(s*18,5.6)],22,26,'armor',(23,25),.5))
        for x,z,h,l in((48,-9,6.4,'amber'),(48,-1.4,6.4,'team'),(48,6.2,6.4,'armor2'),(48,-5.2,5.6,'amber')):
            y0=5 if h>6 else 11.4
            for p in crate(s*x-3.3,s*x+3.3,y0,y0+h,z-3.5,z+3.5,l,.45): base.add(p)
    # crate yards on the diagonals
    for sx in(1,-1):
        for sz in(1,-1):
            for dx,dz,h,l in((0,0,6.4,'amber'),(7,0,6.4,'armor2'),(0,7,6.4,'team'),(3.5,3.5,5.6,'team')):
                y0=5 if h>6 else 11.4; x=sx*(31+dx); z=sz*(21+dz)
                for p in crate(x-3.2,x+3.2,y0,y0+h,z-3.2,z+3.2,l,.45): base.add(p)
    # control tower
    base.add(lathe([(4.8,11),(8,11),(9,9.4),(24,7.4),(26,9.6),(36,9.6),(38,7),(52,6.2),(52,8.4),(58,8.4),(60.4,6.4),(61.4,4)],
                   ['armor2','armor2','armor','armor2','armor','armor2','armor','armor','glow','armor2','armor2'],n=12,caps=(False,True)))
    base.add(lathe([(30,9.7),(32,9.7)],['amber'],n=12,caps=(False,False)))
    r=base.child('radar',(0,61.4,0))
    r.add(lathe([(0,2.2),(2.2,2.2),(3,1.4)],['amber','metal'],n=10,caps=(False,True)))
    r.add(block(-10,10,2.8,6.6,-1.1,1.1,lambda n,p:'team' if n[2]>.5 else 'armor2',.5,'x'))
    r.add(box(-.7,.7,6.6,10.4,-.5,.5,'dark')); r.add(box(-1.1,1.1,10.4,11.6,-.8,.8,'glowR',('-y',)))
    base.child('sfxpoint1',(0,75,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedmediumsupplydepot',radius=43.,height=61.,mid=(0,16.7,0),scale=SC,dirt_top=12/SC,palette=FED)
