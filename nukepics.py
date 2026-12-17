"""python3 nukepics.py: the strategic missile from three sides, and beside the four neutral missiles"""
from missilepics import md,go,Image,nm,X,OF
l=95; n='enuke'; S=Image.new('RGB',(2100,1500))
go([md(n,[0,45,-34.5])],[dict(yaw=y,pitch=p,dist=l*1.9,target=[0,45,0],res=[1050,750],out=f'out/nuke_{k}.png') for k,y,p in(('a',50,22),('b',215,28),('c',90,80))],n)
go([md(m,[-x*1.0-25,20,-o]) for m,x,o in zip(nm,X,OF)]+[md(n,[60,20,-34.5])],[dict(yaw=0,pitch=90,dist=400,target=[0,20,0],ortho=200,res=[1050,750],out='out/nuke_d.png')],'row')
for i,k in enumerate('abcd'): S.paste(Image.open(f'out/nuke_{k}.png').convert('RGB'),(i%2*1050,i//2*750))
S.save('out/nuke_sheet.png')
