"""python3 missilepics.py: the four neutral missiles in a row -> out/missiles_*.png ; each by itself at equal size -> out/missiles_sheet.png"""
import json,subprocess
from PIL import Image
L=[16,32,48,64]; nm=['neutralmissilex%d'%i for i in(1,2,3,4)]; OF=[7,14,21,29]
def md(n,at): b=f'build/{n}/{n}'; return dict(s3o=b+'.s3o',tex1=b+'_1rgb.png',tex1a=b+'_1a.png',tex2=b+'_2.png',normal=b+'_n.png',team=[.1,.35,.9],at=at)
base=dict(samples=64,exposure=.55,glow=2.,ground=[.36,.33,.29])
def go(models,shots,k): json.dump(dict(base,models=models,shots=shots),open(f'j_mis_{k}.json','w')); subprocess.run(['./rend.sh',f'j_mis_{k}.json'],stdout=subprocess.DEVNULL)
X=[-52,-32,-2,42]
def main():
    go([md(n,[-x,20,-o]) for n,x,o in zip(nm,X,OF)],[dict(yaw=0,pitch=90,dist=400,target=[0,20,0],ortho=135,res=[1500,850],out='out/missiles_top.png'),dict(yaw=38,pitch=32,dist=190,target=[-3,18,0],res=[1600,900],out='out/missiles_front.png'),dict(yaw=205,pitch=32,dist=190,target=[-3,18,0],res=[1600,900],out='out/missiles_rear.png')],'all')
    S=Image.new('RGB',(2100,2000))
    for r,(n,l,o) in enumerate(zip(nm,L,OF)):
        go([md(n,[0,l*.45,-o])],[dict(yaw=y,pitch=p,dist=l*2.1,target=[0,l*.45,0],res=[700,500],out=f'out/{n}_{k}.png') for k,y,p in(('a',50,25),('b',215,30),('c',90,80))],n)
        for c,k in enumerate('abc'): S.paste(Image.open(f'out/{n}_{k}.png').convert('RGB'),(c*700,r*500))
    S.save('out/missiles_sheet.png')
if __name__=='__main__': main()
