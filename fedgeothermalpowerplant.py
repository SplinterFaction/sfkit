"""Fed Geothermal Powerplant: a nest over a vent. Three steam turbine towers in wing cowls stand round an open hot grate; an orange heat column rises from the vent, the turbine rotors turn."""
from bldkit import *
SC=.6
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(3,64,50,38,0),5.,c=1.,foot=1.6))
    base.add(lathe([(4.9,30),(7.5,30),(8.5,28.6),(8.5,24),(6.2,24)],['armor2','armor2','armor','dark'],n=36,caps=(False,False),smooth=False))
    base.add(stack(ngon(36,24.2),[(5.6,0),(6.2,0)],'heatgrille',caps=(False,True)))                      # hot grate over the vent
    for a in(0,120,240):
        R=lambda p:base.add(p.xf(Y(a)))
        R(tank(12,70,5,'armor','amber',16,'team').xf(t=(0,0,43)))                                      # turbine tower
        for g in(42,-42,0): R(blade([(16+2*(g==0),5),(17.6+2*(g==0),24),(17.6+2*(g==0),50),(16+2*(g==0),72),(13.6+2*(g==0),86)],[9,10,10,8,3] if g else [5,6,6,4,1.6],[2.6,2.4,2.2,2,1.4],'team' if g else 'armor','armor2','armor',.6).xf(Y(g),(0,0,43)))   # wing cowl hugging the back of the tower
        for s in(1,-1): R(blade([(52,5),(55,18),(54,34),(49,48)],[8,9,7,2],[2.8,2.6,2.2,1.4],'armor','armor2','armor2',.6).xf(Y(s*40)))
        for p in pipe([(0,40,33),(0,40,22),(0,30,13),(0,8,13)],3,'metal',8,(False,False),'amber'): R(p)                        # steam line into the vent
        R(block(-5,5,5,12,59,66,'armor2',1)); R(block(-3.6,3.6,7,10,65.4,66.4,'glowO',.3))
    for a in(60,180,300):                                                                                 # heat exchangers over the hot rock
        base.add(block(-8,8,4.5,10,32,46,lambda n,q:'heatgrille' if n[1]>.8 else 'armor2',1).xf(Y(a)))
        base.add(block(-9.5,9.5,4.5,8,46,49,'armor2',.8).xf(Y(a)))
    for p in core(8,76,6,'heat',12,'dark',6,.75): base.add(p)                                            # heat column from the vent
    for p in around(3,blade([(9,6),(15,26),(12.5,56),(9,82)],[3,3.6,3,2.4],2.2,'armor','dark','armor2',.5),60): base.add(p)
    base.add(lathe([(82,8.6),(85,13),(89,13),(91,10),(91,6)],['armor2','team','armor2','dark'],n=16,caps=(False,False),smooth=False)); base.add(lathe([(90.8,6),(89,0)],['glowO'],n=16,caps=(False,False)))
    for i,a in enumerate((0,120,240)):
        t=np.radians(a); r=base.child('rotor%d'%(i+1),(np.sin(t)*43,76.2,np.cos(t)*43))
        r.add(collar(2,6,-.8,.8,'armor2',12,.3,top='amber'))
        for p in around(4,blade([(5.5,.2),(11,1.4)],[2.6,1.6],1,'team','dark','armor',.3)): r.add(p)
    base.child('sfxpoint1',(0,98,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedgeothermalpowerplant',radius=75.,height=95.,mid=(0,45.,0),scale=SC,dirt_top=17,palette=FED)
