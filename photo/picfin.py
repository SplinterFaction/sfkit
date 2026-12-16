"""python3 picfin.py sheets|final : finish studio shots. choice.txt lines "name tag" override the hero shot (default ah), "name b:tag" the build picture"""
import sys,glob,os; import numpy as np; from PIL import Image,ImageDraw,ImageFilter
S='shots/all/'; 
def grade(i):
    a=np.asarray(i.convert('RGB')).astype('f4')/255; l=a.mean(); g=np.clip(np.log(.42)/np.log(max(l,.05)),.68,1.); a=a**g
    return Image.fromarray((a*255).clip(0,255).astype('u1'))
def build(f): i=Image.open(f); w,h=i.size; q=i.crop(((w-h)//2,0,(w+h)//2,h)); return grade(q).resize((256,256),Image.LANCZOS).filter(ImageFilter.UnsharpMask(.6,60,0))
def hero(f): return grade(Image.open(f)).resize((840,473),Image.LANCZOS).filter(ImageFilter.UnsharpMask(.6,40,0))
N=sorted({os.path.basename(f).rsplit('_',1)[0] for f in glob.glob(S+'*.png')})
if __name__=='__main__':
    if sys.argv[1]=='sheets':
        B=[n for n in N if os.path.exists(S+n+'_ab.png')]; W=14; s=Image.new('RGB',(W*140,-(-len(B)//W)*140)); d=ImageDraw.Draw(s)
        for i,n in enumerate(B): s.paste(build(S+n+'_ab.png').resize((138,138)),(i%W*140,i//W*140)); d.text((i%W*140+2,i//W*140+2),n,fill='white')
        s.save(os.path.expanduser('~/sfkit/out/pic_b.png')); print(len(N),len(B),'no build shot:',set(N)-set(B))
        per=21
        for k in range(0,len(N),per):
            s=Image.new('RGB',(4*420,per*118*2)) if 0 else Image.new('RGB',(1696,per*120)); d=ImageDraw.Draw(s)
            s=Image.new('RGB',(8*212,-(-per//2)*122)); d=ImageDraw.Draw(s)
            for i,n in enumerate(N[k:k+per]):
                for j,t in enumerate(('ah','f1h','f2h','f3h')):
                    f=S+n+'_'+t+'.png'; x=(i%2*4+j)*212; y=i//2*122
                    if os.path.exists(f): s.paste(grade(Image.open(f)).resize((210,118)),(x,y))
                d.text((i%2*848+2,i//2*122+2),n,fill='white')
            s.save(os.path.expanduser(f'~/sfkit/out/pic_h{k//per}.png'))
