import glob,os,sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 12
from PIL import Image
f=sorted(glob.glob(os.path.expanduser('~/engine/sf-test/data/screenshots/*.png')),key=os.path.getmtime)[-N:]
im=Image.new('RGB',(2100,466*((N+2)//3)))
for i,x in enumerate(f): im.paste(Image.open(x).convert('RGB').resize((700,466),Image.LANCZOS),(i%3*700,i//3*466)); print(i,x)
im.save(os.path.expanduser('~/sfkit/out/ig_sheet.png'))
