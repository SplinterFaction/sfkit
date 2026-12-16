"""Piranha, Federation torpedo corvette: a fish built for speed. A round split head opens like a jaw over open water,
three long hull bars run aft with water between them, three pairs of swept fins, torpedo tubes slung on both flanks."""
from shipkit import *
SC=.36; WL=1.2

def horn(P,s,top='team',side='armor'):
    """one half of the jaw: stations (z, centre x, half beam, deck y, keel y), s = side"""
    st=[]
    for z,xc,w,dy,ky in P:
        c=min(.7,w*.4); k=WL+.9
        r=[(w*.5,ky),(w*.8,WL),(w*.85,k),(w,dy-c),(max(w-c,.02),dy)]
        st.append([(s*xc+a,b,z) for a,b in r]+[(s*xc-a,b,z) for a,b in r[::-1]])
    return loft(st,lambda n,p:'dark' if p[1]<WL+.02 else('amber' if p[1]<WL+.92 and abs(n[1])<.8 else(top if n[1]>.6 else side)))

def build():
    base=Piece('base',(0,0,0)); D=[]; d=decal(D)
    # spine hull, runs into the throat of the jaw
    base.add(hull([(-22.4,2.6,2.3,1.5,7.0,.6),(-16,3.5,3.1,2.,7.4,0),(0,3.7,3.2,2.,7.6,0),(6,3.,2.4,1.4,7.4,.3),(9.5,1.2,.8,.4,6.6,1.)],WL,deck='armor',side='armor'))
    # outer bars
    for s in(1,-1):
        base.add(hull([(-22.7,1.7,1.5,1.,6.4,.7),(-17,2.3,2.1,1.3,6.8,.1),(-2,2.4,2.2,1.3,7.,.1),(3.5,1.9,1.6,1.,6.9,.4)],WL,x=8.6*s,deck='armor',side='armor'))
        base.add(slabon([(8.6*s-.8,7.,-8),(8.6*s+.8,7.,-8),(8.6*s+1.,7.,-1),(8.6*s-1.,7.,-1)],.35,.25,'armor2'))
    # the jaw: two round halves split down the middle, open water between the lips
    P=[(0.,4.6,4.6,7.6,.4),(4,5.3,4.5,8.2,.2),(8,6.,4.1,8.5,.2),(12,6.4,3.5,8.4,.4),(16,6.3,2.7,7.8,.7),(19.5,5.4,1.8,6.9,1.2),(22.7,3.3,.35,5.6,2.4)]
    for s in(1,-1): base.add(horn(P,s))
    base.both(slabon([(5.4,8.45,2.5),(8.6,8.1,2.5),(9.2,8.15,9.5),(8.6,8.0,15),(6.8,8.3,15),(6.4,8.6,9.5)],.45,.3,'armor','armor2'))
    # throat: dark mouth between the lips with a sensor eye
    base.add(block(-2.,2.,2.6,6.2,8.4,11.,'dark',.5)); base.add(block(-1.2,1.2,4.,5.,10.9,11.3,'glowO',.2))
    # feather decks tie the bars to the spine, stepped, water shows between
    f=lambda a,b,c,e,y,m:base.both(plate([(3.,a),(7.,b),(7.,c),(3.,e)],y-1.2,y,m,.35))
    f(-4.5,-2.5,-7.5,-9.5,7.3,'team'); f(-15,-13,-17.5,-19.5,6.9,'armor2')
    # fins: three pairs, swept back like a fish
    for z0,L,sw in((1.5,5.2,6.),(-7.5,6.,7.),(-16.5,5.,6.)):
        fin=[(10.4,z0),(15.8,z0-sw),(15.4,z0-sw-1.6),(10.4,z0-L)]
        base.both(plate(fin,3.6,4.8,'team',.3))
    # torpedo tubes: two per flank, slung on the outer bars
    tube=lathe([(-11,1.0),(-9.5,1.0),(-9.5,.8),(3,.8),(3,1.05),(4.4,1.05),(4.4,.72),(3.6,.55)],['armor2','dark','metal','amber','dark','metal','glowO'],'z',10,(True,True))
    for s in(1,-1): base.add(tube,[(11.3*s,5.6,0),(11.3*s,3.6,-1.5)])
    for s in(1,-1):
        for z in(-8.5,.5): base.add(block(min(10.2*s,12.4*s),max(10.2*s,12.4*s),3.4,6.9,z-.6,z+.6,'armor2',.25,'x'))
    # bridge: low wedge cabin on the spine
    T=[(-3.,-15),(3.,-15),(3.4,-9),(2.2,-3.5),(-2.2,-3.5),(-3.4,-9)]
    base.add(tower(T,7.4,10.6,(.8,-.6,0),top='team',side=lambda n,p:'armor2' if n[2]<-.5 else 'armor',band=(8.6,9.6),c=.45))
    for p in mast(0,10.4,-13.2,4.2,((.6,1.6),)): base.add(p)
    base.add(block(-1.6,1.6,7.4,8.6,-21.5,-17,'heatgrille',.3))
    base.add(waterjet(0,3.6,-23.3,1.5)); base.both(waterjet(8.6,3.4,-23.6,1.15))
    base.child('flare1',(0,-2.3,0)); base.child('wake',(0,0,-21))
    for x in(8.6,-8.6): d('text','base',(x,7.,-14),(0,1,0),(0,0,1),3.2,2.4,False,text='21')
    finish(base,D,SC)
    return dict(root=base,decals=D,name='fedpiranha',radius=26.566381454467773,height=13.,mid=(0,7.4066362380981445,0),scale=SC,dirt_top=0,palette=FED)
