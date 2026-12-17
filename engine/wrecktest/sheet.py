"""sheet.py out.png : the pictures of the last wreck run on one sheet, named from the log"""
from PIL import Image,ImageDraw; import glob,os,re,sys
D=os.path.expanduser('~/engine/sf-test/data/'); N=re.findall(r'MIS SHOT (\S+)',open(D+'infolog.txt',errors='replace').read()); F=sorted(glob.glob(D+'screenshots/screen*.png')); W,H=640,400
S=Image.new('RGB',(W*3,H*-(-len(F)//3))); print(len(N),len(F))
for i,(n,f) in enumerate(zip(N,F)):
    m=Image.open(f).convert('RGB'); a=W/H; w,h=m.size; c=min(w,h*a)*.8; m=m.crop((int((w-c)/2),int((h-c/a)/2),int((w+c)/2),int((h+c/a)/2))).resize((W,H)); ImageDraw.Draw(m).text((8,8),n,fill='yellow'); S.paste(m,(i%3*W,i//3*H))
S.save(sys.argv[1])
