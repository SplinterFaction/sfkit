"""Fed Research Center: a laboratory over a vent. Four beaked lab wings in a cross round a domed lab with a purple
light band; on top a turning scanner arm with two dishes round a purple orb; scanner masts on the diagonals."""
from fed_eco_kit import *
SC=.45
def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(notched(4,46,36,24),4,c=.8))
    # lab wings on the axes: long blocks with a beak prow, team roofs, purple window band
    wing=[(-7.6,15),(7.6,15),(8.4,34),(0,44.4),(-8.4,34)]
    hb=tower(wing,4,15.5,(1.4,0,0),'team','armor',.9,(8.4,10.2),'glowP')
    for a in(0,90,180,270):
        base.add(hb.xf(Y(a)))
        base.add(blade([(17,15),(24,18.4),(32,18.2),(38,15.6)],[1.6,2.4,2.4,1],[1.4,1.4,1.2,.8],'armor','armor2','armor2',.4).xf(Y(a)))
    # vent and domed lab in the middle
    base.add(lathe([(3.9,19),(8,19),(9,18)],['armor2','armor2'],n=20,caps=(False,True)))
    base.add(lathe([(8.8,17.6),(11,17.6),(11,17),(13.6,17),(13.6,16.4),(22,13.4),(26.6,9.6),(29,6.4)],
                   ['armor2','glowP','glowP','glowP','armor','armor','armor2'],n=20,caps=(False,True)))
    base.add(lathe([(28.9,6.5),(30.4,5.2)],['armor2'],n=20,caps=(False,True)))
    rib=blade([(21.2,4),(21.6,10),(19.4,17),(14.6,23.4),(11.2,26.4)],[3.6,4,3.6,2.6,1.2],[1.8,1.6,1.4,1.2,.8],'team','armor2','armor',.4)
    for a in(45,135,225,315): base.add(rib.xf(Y(a)))
    # scanner masts on the diagonals
    for a in(45,135,225,315):
        for p in dish(0,15,33,4.2,40,180): base.add(p.xf(Y(a)))
        base.add(lathe([(5.8,1.3),(15,.9)],['armor2'],n=6,caps=(False,False)).xf(t=(0,0,33)).xf(Y(a)))
        base.add(lathe([(9,1.6),(10.4,1.6)],['amber'],n=6).xf(t=(0,0,33)).xf(Y(a)))
        base.add(box(-2.4,2.4,4,6,29.6,36.4,'armor2',('-y',)).xf(Y(a)))
    # turning scanner
    sc=base.child('scanner',(0,30.4,0))
    sc.add(lathe([(0,5.4),(1.6,5.4),(2.4,4.6),(2.4,3)],['amber','armor2','armor2'],n=12,caps=(False,False)))
    sc.add(block(-15,15,1,2.8,-1.6,1.6,lambda n,p:'team' if n[1]>.5 else 'armor2',.5,'x'))
    for s in(1,-1):
        for p in dish(0,2.6,0,3.4,-30,90*s): sc.add(p.xf(t=(s*14,0,0)))
    sc.add(lathe([(2.2,3),(4,3),(5.6,2.2)],['metal','metal'],n=10,caps=(False,False)))
    sc.add(lathe([(5.4,2.6),(6.4,3.6),(9.4,4),(12,3),(13.6,.01)],['glowP','glowP','glowP','glowP'],n=12,caps=(False,False)))
    base.child('sfxpoint1',(0,42,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedresearchcenter',radius=49.,height=48.,mid=(0,9.,0),scale=SC,dirt_top=7/SC,palette=FED)
