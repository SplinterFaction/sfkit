"""Loz Metal Extractor: a hive drill. Octagonal body on four claws, a glowing orange drill shaft, a three-mandible drill head that spins.
The base with its four hex pads is the same at every level. Level k (tierK pieces) fills one more pad with a pump cell and adds a layer, glowing in that level's effect colour:
1 cell (orange), 2 converter coils round the shaft (purple), 3 capacitor pylons over the claws (green), 4 outer rib crown and three more mandibles (red)."""
from bldkit import *
from loz_power_kit import GLOWG
GLOW=['glowO','glowP','glowG','glowR']
SC=.6
O8=lambda r:ngon(8,r,22.5)
def cell(gl):
    """one pump cell towards +z, standing on the ground at distance 27"""
    z=27.; out=[]
    out.append(stack(hexa(8.6,False),[(0,-.6),(1.2,0),(5.2,0),(6.4,0),(9.6,0),(10.6,.9)],
        lambda n,p:'armor2' if n[1]<.5 and (p[1]<5 or p[1]>6.6) else(gl if n[1]<.5 else 'armor2'),caps=(False,True)).xf(t=(0,0,z)))
    out.append(dome(7.4,8.,6,10.5,('armor','team','team'),3,'amber',0).xf(t=(0,0,z)))
    out.append(stack(hexa(2.,False),[(17.4,0),(18.6,0),(19.,.4)],gl,caps=(False,True)).xf(t=(0,0,z)))
    out+=pipe([(0,7.5,z-7.),(0,9.5,z-11.),(0,13.,z-13.4)],1.3,'metal',8,(False,False),'amber')
    out.append(block(-1.6,1.6,1.,5.,z+7.6,z+9.6,'dark',.4))                        # foot lug at the outer corner
    return out
def build():
    import os; NT=int(os.environ.get('LOZT','4')); base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    base.add(plinth(O8(22.5),3.,top='armor2',c=.7))
    # hive body: low octagon, team slopes, deck
    base.add(stack(O8(17.5),[(2.9,0),(11.,0),(12.,1.),(16.5,5.2),(17.2,6.)],lambda n,p:'team' if .3<n[1]<.95 else('armor2' if n[1]>=.95 else 'armor'),caps=(False,True)))
    for a in(45,135,225,315):                                                          # side hatches on the diagonals, glowing ore slits
        base.add(block(-4.,4.,4.,9.5,15.2,17.4,'armor2',.6).xf(Y(a))); base.add(box(-2.8,2.8,5.,8.4,17.3,17.8,'glowO').xf(Y(a)))
    # derrick: drill shaft in a cage
    for p in core(5.4,24.,16.5,'glowO',8,'armor2',4,.75): base.add(p)
    base.add(stack(O8(8.4),[(16.2,0),(18.6,0),(19.4,.8)],'armor2',caps=(False,True)))
    base.add(lathe([(39.6,5.2),(40.6,7.4),(43.4,7.4),(44.,6.6)],['armor2','armor','armor2'],n=8,phase=0,caps=(False,True),smooth=False))
    for a in(0,90,180,270):                                                            # four claw legs on the axes, braces to the shaft
        for p in claw(14.,35.5,12.,6.2,'armor','armor'): base.add(p.xf(Y(a)))
        base.add(beam((0,17.,7.),(0,38.,5.2),1.6,1.6,'dark',up=(0,0,1)).xf(Y(a+45)))
    for a in(45,135,225,315):                                                          # hex pads, there at every level
        base.add(plinth(hexa(9.8,False),1.6,top='armor',c=.4,foot=.5).xf(t=(0,0,27)).xf(Y(a))); base.add(stack(hexa(6.4,False),[(1.5,0),(2.4,0),(2.4,1.3),(1.9,1.3)],lambda n,p:'amber' if p[1]>2.3 or abs(n[1])<.5 else 'dark',caps=(False,True)).xf(t=(0,0,27)).xf(Y(a)))
    T=[]
    for k,a in enumerate((45,225,135,315)):
        if k>=NT: continue
        t=base.child('tier%d'%(k+1),(0,0,0))
        T.append(t)
        for p in cell(GLOW[k]): t.add(p.xf(Y(a)))
    # drill head: hub, amber ring, three tall mandibles
    s=base.child('spinner',(0,46.,0))
    s.add(lathe([(-1.6,5.4),(-1.6,8.6),(.6,9.6),(2.6,9.),(4.2,6.),(6.,3.2),(7.,0)],['dark','armor2','amber','team','team','armor2'],n=12,phase=0,caps=(True,False),smooth=False))
    for p in around(3,blade([(7.,1.),(13.6,3.8),(18.8,9.),(20.6,15.4),(19.,21.4),(14.6,25.)],[4.6,5.,4.4,3.4,2.2,.8],[3.,2.8,2.6,2.2,1.7,1.1],'team','armor2','armor',.5)): s.add(p)
    for p in around(3,block(-1.5,1.5,-1.2,1.6,8.6,12.2,'armor2',.4),60): s.add(p)
    s.add(stack(hexa(2.2,False),[(5.,0),(6.6,0),(7.3,.7)],'glowO',caps=(False,True)))
    if NT>1:                                                                           # converter: three coil rings round the shaft, feed pods on the axes
        t=T[1]
        for y in(21.6,27.2,32.8):
            t.add(collar(8.2,12.6,y,y+2.8,'armor2',8,.5,phase=.5,top='armor')); t.add(lathe([(y+.8,12.5),(y+.8,13.1),(y+2.,13.1),(y+2.,12.5)],['glowP']*3,n=8,phase=.5,caps=(False,False),smooth=False))
        for a in(45,135,225,315): t.add(block(-1.5,1.5,19.5,36.6,11.2,14.4,'armor2',.5).xf(Y(a)))
        for a in(0,90,180,270): t.add(block(-3.2,3.2,16.6,21.4,12.4,18.6,lambda n,p:'team' if n[1]>.7 else('glowP' if n[2]>.8 else 'armor'),.8).xf(Y(a)))
    if NT>2:                                                                           # capacitor pylons straddling the claws
        t=T[2]
        for a in(0,90,180,270):
            for s_ in(1,-1):
                t.add(stack(hexa(3.4,False),[(0,-.3),(1,0),(9,0),(9,-.5),(11.4,-.5),(11.4,0),(19.4,0),(20.6,.9)],lambda n,p:'glowG' if 8.9<p[1]<11.5 and abs(n[1])<.5 else('team' if p[1]>19.3 else 'armor2'),caps=(False,True)).xf(t=(s_*7.4,0,30.6)).xf(Y(a)))
                t.add(stack(hexa(1.5,False),[(20.4,0),(22.8,0),(23.4,.5)],'glowG',caps=(False,True)).xf(t=(s_*7.4,0,30.6)).xf(Y(a)))
            t.add(block(-5,5,14.6,17,29.4,31.8,'amber',.4).xf(Y(a)))
    if NT>3:                                                                           # rib crown from the cells to a ring under the drill head, three more mandibles
        t=T[3]; t.add(collar(22.6,26.4,40.4,43.4,'armor2',8,.6,phase=.5,top='team')); t.add(lathe([(41.2,26.3),(41.2,27.1),(42.6,27.1),(42.6,26.3)],['glowR']*3,n=8,phase=.5,caps=(False,False),smooth=False))
        for a in(45,135,225,315):
            t.add(blade([(36.4,1.5),(38.2,13),(36.4,26),(31,37),(25.6,43.4),(25.4,52),(28.4,58.5)],[3,3.6,3.4,3,2.8,2.2,.6],[3,2.8,2.6,2.4,2.2,1.7,.9],'team','dark','armor2',.5).xf(Y(a)))
            t.add(beam((0,41.6,23.),(0,41.6,7.2),1.5,1.5,'metal').xf(Y(a)))
        q=s.child('tier4b',(0,0,0))
        for p in around(3,blade([(6.6,5.4),(11.4,9.4),(14,15.6),(13,22),(9.4,27)],[2.6,3.2,2.8,2,.7],[2.2,2,1.8,1.4,.9],'armor','glowR','armor2',.4),60): q.add(p)
    base.child('sfxpoint1',(0,56.,0))
    finish(base,D,SC)
    return dict(root=base,decals=D,name='lozmetalextractor'+('' if NT==4 else '_t%d'%NT),radius=45.,height=77.,mid=(0,37.,0),scale=SC,dirt_top=14,palette=GLOWG)
