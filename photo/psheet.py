import sys,glob; from PIL import Image,ImageDraw
F=[f for a in sys.argv[2:] for f in sorted(glob.glob(a))]; W=3; w,h=640,360; S=Image.new('RGB',(W*w,(len(F)+W-1)//W*h)); d=ImageDraw.Draw(S)
for i,f in enumerate(F): S.paste(Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS),(i%W*w,i//W*h)); d.text((i%W*w+4,i//W*h+4),f.split('/')[-1][:-4],fill='white')
S.save(sys.argv[1]); print(len(F))
