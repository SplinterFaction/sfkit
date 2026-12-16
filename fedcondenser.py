"""Fed Condenser: storage on a geothermal vent. Three condensing towers with turning fans, each wrapped by a
feathered plate, round a grated hot vent; three pressure tanks in the gaps."""
from fed_eco_kit import *
SC=.5
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(3,43,33,40),4.4,c=.8))
    # hot vent in the middle
    base.add(lathe([(4.3,13),(7.2,13),(7.8,12),(7.8,10)],['armor2','armor2','dark'],n=18,caps=(False,False)))
    base.add(lathe([(5,10),(5,.01)],['glowO'],n=18,caps=(False,False)))
    for p in around(6,box(-.7,.7,5,7.2,-10.4,10.4,'dark',('-y',)),0): base.add(p)
    C=cooler(12.4,8.6,10.2,4.2,68,14,'team')
    wrap=blade([(37.9,4.2),(37.4,16),(35,30),(33.4,40),(32.6,45)],[9.6,10.4,8.6,5,1.6],[2.4,2.2,2,1.6,1.],'team','armor2','armor',.5)
    T=tank(5.6,30,4.2,'armor','amber',12,'team')
    for k,a in enumerate((0,120,240)):
        R=lambda p:base.add(p.xf(Y(a)))
        R(C.xf(t=(0,0,22.5))); R(wrap)
        R(lathe([(4.2,13.6),(6.6,13.6),(7.4,12.8)],['armor2','armor2'],n=14,caps=(False,False)).xf(t=(0,0,22.5)))
        for p in pipe([(0,9,7.6),(0,9,12.4)],1.8,'metal',8,(False,False),'amber'): R(p)
        R(block(-3.2,3.2,58,60.4,32.2,35.4,'armor2',.5)); R(box(-2.2,2.2,60.2,61,32.8,34.8,'glowR',('-y',)))
        b=a+60; base.add(T.xf(t=(0,0,26)).xf(Y(b)))
        for p in pipe([(0,24,20.6),(0,26,15),(0,26,13),(0,22,9.4)],1.2,'metal',8,(False,False),'amber'): base.add(p.xf(Y(b)))
        f=base.child('fan%d'%(k+1),(np.sin(np.radians(a))*22.5,60,np.cos(np.radians(a))*22.5))
        f.add(lathe([(-1.6,2),(1.4,2),(2.2,1.2)],['metal','amber'],n=8,caps=(True,True)))
        for p in around(4,blade([(1.8,0),(7.,0)],[1.4,2.2],.8,'armor','dark','armor2',.3).xf(rot('z',22)),0): f.add(p)
        f.add(box(-.5,.5,-6,-1.4,-.5,.5,'dark'))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedcondenser',radius=43.,height=61.,mid=(0,16.7,0),scale=SC,dirt_top=10/SC,palette=FED)
